"""Chromiumの配布物を取得する段階に限り、確認できた一時障害を再試行する。"""

import json
import os
import platform
import re
import subprocess
import time
from ipaddress import ip_address
from pathlib import Path
from urllib.parse import urlsplit

LABEL = r"(?:Chromium(?: Headless Shell)? [0-9]+(?:\.[0-9]+){2,3} \(playwright build v[0-9]+\)|FFMPEG playwright build v[0-9]+)"
DOWNLOAD = re.compile(rf"Downloading ({LABEL}) from (\S+)")
FINISHED = re.compile(rf"({LABEL}) downloaded to (?:/[^\s]+)")
ARCHIVE = re.compile(
    r"https://(?:cdn\.playwright\.dev/(?:dbazure/download/playwright/)?builds"
    r"|playwright\.download\.prss\.microsoft\.com/dbazure/download/playwright/builds)"
    r"/(chromium|ffmpeg)/([0-9]+)/([A-Za-z0-9_-]+)\.zip"
)
HTTP = re.compile(r"Error: Download failed: server returned code (502|503|504) body '([^']*)'\. URL: (\S+)")
REASONS = {"502": "Bad Gateway", "503": "Service Unavailable", "504": "Gateway Timeout"}
# 同じ公式実行の正常対照はOS依存25秒未満、配布資材7秒未満。未分類のハングは再試行しない。
OS_TIMEOUT = 180
DOWNLOAD_TIMEOUT = 120
MAX_PARTIAL_LINES = 20
TIMED_OUT = re.compile(r"Error: Request to (\S+) timed out after [0-9]+ms")
CONNECT_TIMEOUT = re.compile(r"Error: connect ETIMEDOUT ([0-9.]+|\[[0-9a-fA-F:]+\]):443")
PROGRESS = re.compile(r"\|[ ■]+\|\s+[0-9]{1,3}% of [0-9.]+ (?:Bytes|[KMG]i?B)")
STACK = re.compile(
    r"\s{4}at (?:[A-Za-z0-9_.$<>]+ \()?"
    r"(?:node:[A-Za-z0-9_/:-]+|/[^\s()]+/playwright-core/lib/server/registry/"
    r"(?:oopDownloadBrowserMain|browserFetcher)\.js):[0-9]+:[0-9]+\)?"
)


def requested_archive(label, url):
    match = ARCHIVE.fullmatch(url)
    directory = "ffmpeg" if label.startswith("FFMPEG") else "chromium"
    revision = re.search(r"v([0-9]+)\)?$", label)
    if not match or not revision or match.groups()[:2] != (directory, revision[1]):
        return False
    artifact = "chromium-headless-shell" if label.startswith("Chromium Headless Shell") else directory
    return match[3].startswith(artifact + "-linux")


def network_error(line, url):
    if match := HTTP.fullmatch(line):
        code, body, actual = match.groups()
        return actual == url and body in ("", REASONS[code])
    if match := TIMED_OUT.fullmatch(line):
        return match[1] == url
    if match := CONNECT_TIMEOUT.fullmatch(line):
        try:
            ip_address(match[1].strip("[]"))
        except ValueError:
            return False
        return True
    return line in {"Error: read ECONNRESET", f"Error: getaddrinfo EAI_AGAIN {urlsplit(url).hostname}"}


def retryable_download(log):
    label, url, failed = "", "", False
    recap = 0
    for line in log.splitlines():
        if not line.strip() or ((failed or recap == 3) and STACK.fullmatch(line)):
            continue
        if recap:
            if recap == 1 and line == f"Error: Failed to download {label}, caused by":
                recap = 2
            elif recap == 2 and line == "Error: Download failure, code=1":
                recap = 3
            else:
                return False
        elif match := DOWNLOAD.fullmatch(line):
            if (label and not failed) or not requested_archive(*match.groups()):
                return False
            label, url = match.groups()
            failed = False
        elif label and not failed and (match := FINISHED.fullmatch(line)):
            if match[1] != label:
                return False
            label, url = "", ""
        elif label and not failed and PROGRESS.fullmatch(line):
            continue
        elif label and not failed and network_error(line, url):
            failed = True
        elif label and failed and line == "Failed to install browsers":
            recap = 1
        else:
            return False
    return recap == 3


def safe_partial_output(output):
    """時間切れ時も固定取得先の既知ログだけを残し、任意の出力やローカルパスは保存しない。"""
    if isinstance(output, bytes):
        output = output.decode("utf-8", errors="replace")
    lines = (output or "").splitlines()
    safe = []
    url = ""
    for line in lines:
        if match := DOWNLOAD.fullmatch(line):
            label, address = match.groups()
            url = address if requested_archive(label, address) else ""
            if url:
                safe.append(line)
        elif url and (PROGRESS.fullmatch(line) or network_error(line, url)):
            safe.append(line)
        elif FINISHED.fullmatch(line):
            # 完了先のパスは診断に残す必要がない。
            url = ""
    retained = safe[-MAX_PARTIAL_LINES:]
    return {"lines": retained, "omitted": len(lines) - len(retained)}


# playwright@1.56.1 の nativeDeps.chromium + nativeDeps.tools に固定。
PLAYWRIGHT_VERSION = "1.56.1"
CHROMIUM_VERSION = "141.0.7390.37"
CHROMIUM_REVISION = "1194"
BASE_PACKAGES = (
    "libasound2t64 libatk-bridge2.0-0t64 libatk1.0-0t64 libatspi2.0-0t64 libcairo2 libcups2t64 "
    "libdbus-1-3 libdrm2 libgbm1 libglib2.0-0t64 libnspr4 libnss3 libpango-1.0-0 libx11-6 libxcb1 "
    "libxcomposite1 libxdamage1 libxext6 libxfixes3 libxkbcommon0 libxrandr2 xvfb fonts-noto-color-emoji "
    "fonts-unifont libfontconfig1 libfreetype6"
).split()
FONT_PACKAGES = (
    "xfonts-scalable fonts-liberation fonts-ipafont-gothic fonts-wqy-zenhei fonts-tlwg-loma-otf fonts-freefont-ttf"
).split()
PROBE_TIMEOUT = 20
LAUNCH_TIMEOUT = 45
PROBE_ERROR = "ChromiumのOS依存の事前確認が一致しません。"


def module_root(executable):
    return Path(executable).parent.parent


def pinned_browser(executable):
    root = module_root(executable)
    if Path(executable).resolve() != (root / "playwright/cli.js").resolve():
        raise ValueError(PROBE_ERROR)
    for name in ("playwright", "playwright-core"):
        info = json.loads((root / name / "package.json").read_text())
        if info.get("name") != name or info.get("version") != PLAYWRIGHT_VERSION:
            raise ValueError(PROBE_ERROR)
    data = json.loads((root / "playwright-core/browsers.json").read_text())["browsers"]
    expected = {"chromium", "chromium-headless-shell"}
    rows = [row for row in data if row.get("name") in expected]
    if (
        len(rows) != 2
        or {row["name"] for row in rows} != expected
        or any(
            row.get("revision") != CHROMIUM_REVISION
            or row.get("browserVersion") != CHROMIUM_VERSION
            or row.get("installByDefault") is not True
            for row in rows
        )
    ):
        raise ValueError(PROBE_ERROR)


def platform_packages(release, machine):
    key = (release.get("ID"), release.get("VERSION_ID"), machine)
    if key == ("ubuntu", "24.04", "x86_64"):
        return "ubuntu24.04-x64", [*BASE_PACKAGES, "xfonts-cyrillic", *FONT_PACKAGES]
    if key == ("debian", "13", "x86_64"):
        return "debian13-x64", [*BASE_PACKAGES, *FONT_PACKAGES]
    raise ValueError(PROBE_ERROR)


def check_dependency_plan(result, packages):
    command = "apt-get update&& apt-get install -y --no-install-recommends " + " ".join(packages)
    expected = {f'{wrapper} "{command}"' for wrapper in ("sh -c", "sudo -- sh -c", "su root -c")}
    if result.returncode or result.stderr or result.stdout.strip() not in expected:
        raise ValueError(PROBE_ERROR)
    # dry-runで出力された文字列は決して実行しない。


def dependency_selectors(packages):
    # 無修飾のdpkg-queryはMulti-Archの外国archも返す。nativeとallだけを明示する。
    return [f"{name}:{arch}" for name in packages for arch in ("amd64", "all")]


def probe_error(reason):
    # 固定理由だけを残す。dpkgの任意出力、パス・環境情報は記録しない。
    return ValueError(f"{PROBE_ERROR} [{reason}]")


def missing_dependency_packages(result, packages):
    names = set(packages)
    selectors = set(dependency_selectors(packages))
    found, present, installed, absent = set(), set(), set(), set()
    if result.returncode not in (0, 1):
        raise probe_error("query-exit")
    for line in result.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) != 4:
            raise probe_error("query-columns")
        raw, arch, status, version = parts
        name = raw.partition(":")[0]
        if name not in names:
            raise probe_error("query-name")
        if arch not in {"amd64", "all"} or raw not in {name, f"{name}:{arch}"}:
            raise probe_error("query-architecture")
        selector = f"{name}:{arch}"
        if selector in found or name in present:
            raise probe_error("query-duplicate")
        if not re.fullmatch(r"[uhirp][ncHUFWti][ R]", status):
            raise probe_error("query-status")
        found.add(selector)
        present.add(name)
        if status == "ii ":
            if not re.fullmatch(r"[0-9][0-9A-Za-z.+:~_-]*", version):
                raise probe_error("query-version")
            installed.add(name)
    for line in result.stderr.splitlines():
        match = re.fullmatch(r"dpkg-query: no packages found matching ([a-z0-9][a-z0-9+.-]*:(?:amd64|all))", line)
        if not match or match[1] not in selectors or match[1] in found or match[1] in absent:
            raise probe_error("query-stderr")
        absent.add(match[1])
    if found | absent != selectors or bool(result.returncode) != bool(absent):
        raise probe_error("query-inventory")
    return sorted(names - installed)


def dependency_preflight(executable, run=subprocess.run, *, release=None, machine=None):
    pinned_browser(executable)
    name, packages = platform_packages(
        platform.freedesktop_os_release() if release is None else release,
        platform.machine() if machine is None else machine,
    )
    options = dict(capture_output=True, text=True, timeout=PROBE_TIMEOUT, env={**os.environ, "LC_ALL": "C"})
    arch = run(["dpkg", "--print-architecture"], **options)
    if arch.returncode or arch.stdout.strip() != "amd64" or arch.stderr:
        raise ValueError(PROBE_ERROR)
    check_dependency_plan(run([executable, "install-deps", "chromium", "--dry-run"], **options), packages)
    query = run(
        [
            "dpkg-query",
            "--show",
            "--showformat=${binary:Package}\t${Architecture}\t${db:Status-Abbrev}\t${Version}\n",
            "--",
            *dependency_selectors(packages),
        ],
        **options,
    )
    return {"platform": name, "required": len(packages), "missing": missing_dependency_packages(query, packages)}


# 固定された通常ChromiumとHeadless Shellの両方を実際に起動する。
# 外部サイトを開かず、合成日本語DOMを検査して、必ず閉じる。
BROWSER_SMOKE = """
const {chromium} = require(process.argv[1]);
const expected = process.argv[2], revision = process.argv[3];
(async () => {
  if (!chromium.executablePath().split(require('path').sep).includes('chromium-' + revision)) {
    throw new Error('unexpected chromium revision');
  }
  for (const options of [{headless:true},{headless:true,channel:'chromium'}]) {
    const browser = await chromium.launch(options);
    try {
      if (browser.version() !== expected) throw new Error('unexpected browser version');
      const page = await browser.newPage();
      let requests = 0;
      page.on('request', () => { requests++; });
      await page.route('**/*', route => route.abort());
      await page.setContent('<p>文継の起動確認</p>');
      if ((await page.locator('p').textContent()) !== '文継の起動確認' || requests !== 0) {
        throw new Error('browser smoke mismatch');
      }
    } finally { await browser.close(); }
    if (browser.isConnected()) throw new Error('browser did not close');
  }
  console.log('chromium-smoke-ok');
})().catch(() => { process.exitCode = 1; });
"""


def chromium_ready(executable, run=subprocess.run):
    result = run(
        [
            "node",
            "-e",
            BROWSER_SMOKE,
            str(module_root(executable) / "playwright"),
            CHROMIUM_VERSION,
            CHROMIUM_REVISION,
        ],
        capture_output=True,
        text=True,
        timeout=LAUNCH_TIMEOUT,
    )
    if result.returncode or result.stdout.strip() != "chromium-smoke-ok" or result.stderr:
        raise RuntimeError("固定Chromiumを実際に起動できませんでした。")
    return {"version": CHROMIUM_VERSION, "revision": CHROMIUM_REVISION, "default_and_channel": True}


def browser(
    command,
    run=subprocess.run,
    wait=time.sleep,
    *,
    report=None,
    dependency_check=dependency_preflight,
    launch_check=chromium_ready,
):
    """取得の失敗も実行元・段階・限定再試行の結果を記録し、成功判定を変えない。"""
    if report is not None and Path(report).exists():
        raise ValueError("ブラウザー取得の診断記録を上書きできません。")
    receipt = {
        "source": {
            "repository": os.environ.get("GITHUB_REPOSITORY"),
            "sha": os.environ.get("VERIFIED_COMMIT") or os.environ.get("GITHUB_SHA"),
            "run": os.environ.get("GITHUB_RUN_ID"),
            "attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        },
        "status": "取得失敗",
        "stage": "コマンド",
        "attempts": [],
    }

    def step(*options):
        started = time.monotonic_ns()
        limit = OS_TIMEOUT if options[0] == "install-deps" else DOWNLOAD_TIMEOUT
        row = {
            "stage": options[0],
            "timeout_seconds": limit,
            "exit": None,
            "result": "実行失敗",
            "retry": False,
            "delay_seconds": None,
        }
        receipt["attempts"].append(row)
        print(f"Chromium {options[0]} 開始（上限 {limit}秒）", flush=True)
        try:
            result = run(
                [command[0], *options], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=limit
            )
            row["exit"] = result.returncode
            print(result.stdout, end="" if result.stdout.endswith("\n") else "\n", flush=True)
            return result, row
        except subprocess.TimeoutExpired as exc:
            row["result"] = "時間切れ"
            row["partial_output"] = safe_partial_output(exc.output)
            for line in row["partial_output"]["lines"]:
                print(line, flush=True)
            # 完全なCDN失敗ログがないため、未知のタイムアウトを一時障害とみなさない。
            raise
        finally:
            row["elapsed_ms"] = (time.monotonic_ns() - started) // 1_000_000
            print(f"Chromium {options[0]} 終了（{row['elapsed_ms']} ms）", flush=True)

    try:
        if (
            len(command) != 4
            or list(command[1:]) != ["install", "chromium", "--with-deps"]
            or not Path(command[0]).is_absolute()
            or Path(command[0]).parts[-3:] != ("node_modules", ".bin", "playwright")
        ):
            raise ValueError("Chromiumの取得コマンドが一致しません。")

        receipt["stage"] = "OS依存"
        check = dependency_check(command[0])
        receipt["dependency_checks"] = [check]
        if check["missing"]:
            result, row = step("install-deps", "chromium")
            row["result"] = "OS依存失敗" if result.returncode else "成功"
            if result.returncode:
                raise RuntimeError("ChromiumのOS依存の準備に失敗しました。")
            installed = dependency_check(command[0])
            receipt["dependency_checks"].append(installed)
            if installed["missing"] or any(installed[k] != check[k] for k in ("platform", "required")):
                raise RuntimeError("ChromiumのOS依存の再確認に失敗しました。")
        receipt["stage"] = "配布資材"
        for attempt in range(3):
            result, row = step("install", "chromium")
            if result.returncode == 0:
                if "Failed to install browsers" in result.stdout.splitlines():
                    row["result"] = "終了コード不一致"
                    raise RuntimeError("Chromiumの配布物の取得結果と終了コードが一致しません。")
                row["result"] = "成功"
                receipt["stage"] = "起動確認"
                receipt["browser_launch"] = launch_check(command[0])
                receipt["status"] = "成功"
                return
            temporary = retryable_download(result.stdout)
            row["result"] = "一時障害" if temporary else "恒久または未分類"
            if attempt == 2 or not temporary:
                raise RuntimeError("Chromiumの配布物の取得に失敗しました。")
            row["retry"] = True
            row["delay_seconds"] = 2**attempt
            wait(row["delay_seconds"])
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        receipt["error"] = type(exc).__name__
        raise
    finally:
        if report is not None:
            path = Path(report)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as stream:
                json.dump(receipt, stream, ensure_ascii=False, indent=2)
                stream.write("\n")

"""Chromiumの配布物を取得する段階に限り、確認できた一時障害を再試行する。"""

import json
import os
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


def browser(command, run=subprocess.run, wait=time.sleep, *, report=None):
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
        result, row = step("install-deps", "chromium")
        row["result"] = "OS依存失敗" if result.returncode else "成功"
        if result.returncode:
            raise RuntimeError("ChromiumのOS依存の準備に失敗しました。")
        receipt["stage"] = "配布資材"
        for attempt in range(3):
            result, row = step("install", "chromium")
            if result.returncode == 0:
                if "Failed to install browsers" in result.stdout.splitlines():
                    row["result"] = "終了コード不一致"
                    raise RuntimeError("Chromiumの配布物の取得結果と終了コードが一致しません。")
                row["result"] = receipt["status"] = "成功"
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

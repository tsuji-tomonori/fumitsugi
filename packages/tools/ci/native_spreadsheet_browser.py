"""本番feature flagを変えず、隔離したnative表計算の実ブラウザー証跡を作る。"""

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from hashlib import sha256
from pathlib import Path
from urllib.request import ProxyHandler, build_opener

from packages.tools.build_frontend import DIST, inventory
from packages.tools.ci.native_guide_index import CAPTURE, DIRECTORY, MAP, hashes
from packages.tools.ci.native_guide_index import check as check_guide

REPORT = Path("build/evidence/native-spreadsheet-browser.json")
SCRIPT = Path("tests/e2e/native_tables.cjs")
GRID_SCRIPT = Path("tests/e2e/native_grid189.cjs")
GRID_CASES = [
    "grid-1280",
    "grid-390",
    "grid-320",
    "grid-permission-revoked",
    "grid-restore-old-version",
    "grid-input-bounds-1280",
    "grid-input-bounds-390",
]
CASES = [
    "select-convert",
    "cancel",
    "undo",
    "source-visual",
    "markdown-export",
    "personal-save",
    "personal-conflict-keeps-input",
    "publication-conflict-keeps-input",
    "reader-native-table",
]
SAFE_ENV = ("PATH", "NODE_PATH", "PLAYWRIGHT_BROWSERS_PATH", "HOME", "LANG", "LC_ALL", "TZ")


def fingerprint(files):
    return sha256("\n".join(f"{name} {value}" for name, value in sorted(files.items())).encode()).hexdigest()


def check_report(report, source, files, checkout=Path("."), *, guide_directory=DIRECTORY):
    """通常ブラウザーの分母を変更せず、同一ソースと配布物の能力別実測だけを認める。"""
    import re

    if (
        report["source"] != source
        or report["distribution"] != fingerprint(files)
        or report["script"] != sha256((checkout / SCRIPT).read_bytes()).hexdigest()
        or report["capability"] != "native-spreadsheet-187-189"
        or report["gridCases"] != GRID_CASES
        or report["gridObservations"]
        != {
            "touchHandles": "both-ends-CDP",
            "ime": "trusted-composition-start-and-Enter; synthetic-insertText-end",
            "inlineEditor": "1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",
            "revokedWrite": 403,
            "restore": "new-version-same-table-and-body",
        }
        or report["grid_script"] != sha256((checkout / GRID_SCRIPT).read_bytes()).hexdigest()
        or report["scope"] != "isolated-synthetic-only"
        or report["feature_flag"] != "on-for-fixture"
        or not re.fullmatch(r"Chromium [0-9]+(?:\.[0-9]+)+", report["browser"])
        or report["cases"] != CASES
        or report["http"] != {"personalSaved": 200, "personalConflict": 409, "publicationConflict": 409}
        or type(report["externalRequests"]) is not int
        or report["externalRequests"] != 0
        or type(report["pageErrors"]) is not int
        or report["pageErrors"] != 0
    ):
        raise ValueError("ネイティブ表計算の検証元・能力・ブラウザー実測が一致しません。")
    check_guide(report, source, guide_directory, checkout)


def run(source, output=REPORT):
    before = inventory(DIST)
    with tempfile.TemporaryDirectory(prefix="native-spreadsheet-browser-") as temp:
        root = Path(temp)
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        env = {name: os.environ[name] for name in SAFE_ENV if name in os.environ} | {
            "FUMITSUGI_TEST_PORT": str(port),
            "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
            "FUMITSUGI_NATIVE_GUIDE_DIR": str(root / "native-guides"),
            "AWS_EC2_METADATA_DISABLED": "true",
            "AWS_CONFIG_FILE": str(root / "no-aws-config"),
            "AWS_SHARED_CREDENTIALS_FILE": str(root / "no-aws-credentials"),
            "WIKI_DB": str(root / "fixture.sqlite"),
            "WIKI_OBJECTS": str(root / "objects"),
        }
        with (root / "server.log").open("w", encoding="utf-8") as log:
            server = subprocess.Popen([sys.executable, "-m", "tests.e2e.server"], env=env, stdout=log, stderr=log)
            try:
                opener = build_opener(ProxyHandler({}))
                for _ in range(100):
                    if server.poll() is not None:
                        raise RuntimeError("検証用のサーバーが終了しました。")
                    try:
                        with opener.open(f"http://127.0.0.1:{port}/", timeout=0.4) as response:
                            if response.status == 200:
                                break
                    except OSError:
                        time.sleep(0.1)
                else:
                    raise RuntimeError("検証用のサーバーが応答しません。")
                result = subprocess.run(
                    ["node", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=180
                )
                if result.returncode:
                    raise RuntimeError(result.stderr)
                observed = json.loads(result.stdout.splitlines()[-1])
                guide_images = hashes(root / "native-guides")
                if DIRECTORY.exists():
                    raise ValueError("既存の隔離操作案内の証跡は上書きしません。")
                shutil.copytree(root / "native-guides", DIRECTORY)
            finally:
                if server.poll() is None:
                    server.terminate()
                    try:
                        server.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        server.kill()
                        server.wait()
    if inventory(DIST) != before:
        raise ValueError("配布資材が検証中に変更されました。")
    report = observed | {
        "source": source,
        "distribution": fingerprint(before),
        "script": sha256(SCRIPT.read_bytes()).hexdigest(),
        "grid_script": sha256(GRID_SCRIPT.read_bytes()).hexdigest(),
        "scope": "isolated-synthetic-only",
        "feature_flag": "on-for-fixture",
        "guide_images": guide_images,
        "guide_map": sha256(MAP.read_bytes()).hexdigest(),
        "guide_capture": sha256(CAPTURE.read_bytes()).hexdigest(),
    }
    check_report(report, source, before)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    return report


if __name__ == "__main__":
    from packages.tools.ci.provenance import identity

    result = run(identity())
    print(
        f"ネイティブ表計算専用の隔離Chromium試験 {len(result['cases']) + len(result['gridCases'])}/{len(CASES) + len(GRID_CASES)} 成功。本番有効化なし。"
    )

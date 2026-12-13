"""同じ配布物を、互いに独立したブラウザー用の一時データで計測する。"""

import argparse
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from urllib.request import ProxyHandler, build_opener, urlopen

from packages.tools.build_frontend import DIST, inventory
from packages.tools.testing.frontend_coverage_report import (
    LIFECYCLE_PHASES,
    RULE_REVIEW_PHASES,
    USAGE_PHASES,
    combine,
    snapshots,
    verify_checkout,
)

REPORT = Path("build/evidence/browser-coverage.json")
LOCK = Path("vendor/pyodide/pyodide-lock.json")
WORKFLOWS = {
    "reader": {"single"},
    "editor-history": {"saved", "restored"},
    "markdown-intake": {"saved", "restored"},
    "lifecycle": LIFECYCLE_PHASES,
    "rule-review": RULE_REVIEW_PHASES,
    "usage": USAGE_PHASES,
}
WHEEL_NAMES = ("coverage", "sqlite3", "micropip", "packaging")
MAX_WHEEL_BYTES = 16 * 1024 * 1024
HARNESS = "packages/tools/testing/frontend_browser_coverage.cjs"
LOCAL_SERVER = build_opener(ProxyHandler({}))
RUNTIME_ENV = ("PATH", "NODE_PATH", "CHROMIUM_PATH", "PLAYWRIGHT_BROWSERS_PATH", "HOME", "LANG", "LC_ALL", "TZ")


@contextmanager
def fixture(root, port):
    """一つの導線専用のデータベースと添付置き場を使い、完了時に停止する。"""
    with socket.socket() as probe:
        probe.settimeout(0.2)
        if probe.connect_ex(("127.0.0.1", port)) == 0:
            raise RuntimeError("ブラウザー計測用のポートが既に使われています。")
    local = {key: os.environ[key] for key in RUNTIME_ENV if key in os.environ}
    env = local | {
        "AWS_EC2_METADATA_DISABLED": "true",
        "AWS_CONFIG_FILE": str(root / "no-cloud-config"),
        "AWS_SHARED_CREDENTIALS_FILE": str(root / "no-cloud-credentials"),
        "FUMITSUGI_TEST_PORT": str(port),
        "WIKI_DB": str(root / "fixture.sqlite"),
        "WIKI_OBJECTS": str(root / "objects"),
    }
    with (root / "fixture.log").open("w", encoding="utf-8") as log:
        server = subprocess.Popen([sys.executable, "-m", "tests.e2e.server"], env=env, stdout=log, stderr=log)
        try:
            for _ in range(100):
                if server.poll() is not None:
                    raise RuntimeError("ブラウザー計測のテスト用サーバーを起動できません。")
                try:
                    with LOCAL_SERVER.open(f"http://127.0.0.1:{port}/", timeout=0.4) as response:
                        if response.status == 200 and server.poll() is None:
                            break
                except OSError:
                    time.sleep(0.1)
            else:
                raise RuntimeError("ブラウザー計測のテスト用サーバーが応答しません。")
            yield env
        finally:
            if server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()


def prepare_wheels(wheels, lock, fetch=urlopen):
    """配布物に固定された名前とハッシュの計測依存だけを取得する。"""
    version = lock["info"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Pyodideの依存配布版を確定できません。")
    wheels.mkdir(parents=True, exist_ok=True)
    for dependency in WHEEL_NAMES:
        entry = lock["packages"][dependency]
        name, expected = entry["file_name"], entry["sha256"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+\.(?:whl|zip)", name) or not re.fullmatch(r"[a-f0-9]{64}", expected):
            raise ValueError("固定した計測依存の名前またはハッシュが不正です。")
        target = wheels / name
        if target.is_symlink():
            raise ValueError("計測依存にリンクを使用できません。")
        exists = target.is_file()
        if exists:
            data = target.read_bytes()
        else:
            url = f"https://cdn.jsdelivr.net/pyodide/v{version}/full/{name}"
            with fetch(url, timeout=30) as response:
                data = response.read(MAX_WHEEL_BYTES + 1)
        if not data or len(data) > MAX_WHEEL_BYTES or sha256(data).hexdigest() != expected:
            raise ValueError(f"計測依存が固定版と一致しません: {dependency}")
        if not exists:
            with target.open("xb") as stream:
                stream.write(data)


def summarize(receipts, source, files, checkout):
    """全導線・すべての局面を、配布する同一コミットの内容で照合して集計する。"""
    if set(receipts) != WORKFLOWS.keys():
        raise ValueError("ブラウザー網羅率の導線が不足または重複しています。")
    scopes = set()
    for mode, receipt in receipts.items():
        if (
            receipt.get("workflow") != mode
            or receipt.get("production_gate") != "not evaluated"
            or {phase for _, phase in snapshots(receipt)} != WORKFLOWS[mode]
            or receipt["scope"] in scopes
        ):
            raise ValueError(f"ブラウザー網羅率の導線・局面・用途が不正です: {mode}")
        scopes.add(receipt["scope"])
    result = combine(list(receipts.values()))
    fingerprint = sha256(
        "\n".join(sorted(name + " " + digest for name, digest in files.items())).encode()
    ).hexdigest()
    if (result["sha"], result["distribution"]) != (source, fingerprint) or any(
        files.get(name) != entry["sha256"] for name, entry in result["source_inventory"].items()
    ):
        raise ValueError("ブラウザー網羅率の記録が対象の配布物と一致しません。")
    verify_checkout(result, checkout=checkout)
    return result


def check_report(bundle, source, files, checkout):
    """配布証跡の入力から実行位置を再集計し、掲載用の集計と比較する。"""
    if set(bundle) != {"receipts", "report"}:
        raise ValueError("ブラウザー網羅率の記録または集計が欠けています。")
    report = summarize(bundle["receipts"], source, files, checkout)
    if report != bundle["report"]:
        raise ValueError("ブラウザー網羅率の集計が実行位置と一致しません。")
    return report


def markdown(report):
    """専用ブラウザー計測を、単体・全体の必須閾値とは別に示す。"""
    rows = [
        f"[ブラウザー実測の入力と集計]({REPORT.name})",
        "",
        "合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。",
        "",
        "| 指標 | 実行数 / 対象数 | 実測 |",
        "| --- | ---: | ---: |",
    ]
    for key, label in (("line", "C0（行）"), ("branch", "C1（分岐）")):
        count, total = (report["totals"][key][name] for name in ("covered", "total"))
        rows.append(f"| {label} | {count} / {total} | {count * 100 / total:.2f}％ |")
    return rows


@contextmanager
def scenario_environment(server, scenario, port, mode):
    """利用集計は通常版と計測版に別の合成データを使い、監査範囲を混ぜない。"""
    if mode != "usage":
        with server(scenario, port) as env:
            yield env
        return
    baseline = scenario / "baseline"
    measured = scenario / "measured"
    baseline.mkdir()
    measured.mkdir()
    baseline_port = port + 1 if port < 65535 else port - 1
    with server(baseline, baseline_port), server(measured, port) as env:
        yield env | {"FUMITSUGI_USAGE_BASELINE_PORT": str(baseline_port)}


def measure(wheels, destination, port, *, download=False, server=fixture):
    """各導線の正常版と計測版を比較し、全局面がそろった結果だけを保存する。"""
    if destination.exists():
        raise ValueError("計測結果には新しい保存先を指定してください。")
    if download:
        prepare_wheels(wheels, json.loads((DIST / LOCK).read_text(encoding="utf-8")))
    if not wheels.is_dir():
        raise ValueError("計測資材のディレクトリを指定してください。")
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    files = inventory(DIST)
    with tempfile.TemporaryDirectory(prefix="fumitsugi-browser-coverage-") as temp:
        root = Path(temp)
        receipts = {}
        for mode in WORKFLOWS:
            scenario = root / mode
            scenario.mkdir()
            output = scenario / "receipt.json"
            with scenario_environment(server, scenario, port, mode) as env:
                subprocess.run(["node", HARNESS, str(wheels), str(output), mode], env=env, check=True, timeout=180)
            receipts[mode] = json.loads(output.read_text(encoding="utf-8"))
        report = summarize(receipts, source, files, Path.cwd())
    with destination.open("x", encoding="utf-8") as stream:
        json.dump({"receipts": receipts, "report": report}, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("wheels", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--port", type=int, default=8044)
    parser.add_argument("--download-wheels", action="store_true")
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error("ポートは1024～65535で指定してください。")
    report = measure(args.wheels, args.output, args.port, download=args.download_wheels)
    print("\n".join(markdown(report)))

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
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from urllib.request import ProxyHandler, build_opener, urlopen

from packages.tools.build_frontend import DIST, inventory
from packages.tools.testing.frontend_coverage_report import (
    EXTENDED_PHASES,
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
    **EXTENDED_PHASES,
}
WHEEL_NAMES = ("coverage", "sqlite3", "micropip", "packaging")
MAX_WHEEL_BYTES = 16 * 1024 * 1024
HARNESS = "packages/tools/testing/frontend_browser_coverage.cjs"
LOCAL_SERVER = build_opener(ProxyHandler({}))
RUNTIME_ENV = ("PATH", "NODE_PATH", "CHROMIUM_PATH", "PLAYWRIGHT_BROWSERS_PATH", "HOME", "LANG", "LC_ALL", "TZ")


@contextmanager
def fixture(root, port, *, approval_graph=False):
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
    if approval_graph:
        env["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] = "1"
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
    inputs = {}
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
        inputs[dependency] = {"file": name, "sha256": expected, "cache_hit": exists}
    return inputs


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
    if set(bundle) != {"receipts", "report", "timing"}:
        raise ValueError("ブラウザー網羅率の記録または集計が欠けています。")
    report = summarize(bundle["receipts"], source, files, checkout)
    if report != bundle["report"]:
        raise ValueError("ブラウザー網羅率の集計が実行位置と一致しません。")
    check_timing(bundle["timing"], report)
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
    if mode != "usage" and mode not in EXTENDED_PHASES:
        with server(scenario, port) as env:
            yield env
        return
    baseline = scenario / "baseline"
    measured = scenario / "measured"
    baseline.mkdir()
    measured.mkdir()
    baseline_port = port + 1 if port < 65535 else port - 1
    options = {"approval_graph": True} if mode == "approval-graph" else {}
    key = "FUMITSUGI_USAGE_BASELINE_PORT" if mode == "usage" else "FUMITSUGI_BASELINE_PORT"
    with server(baseline, baseline_port, **options), server(measured, port, **options) as env:
        yield env | {key: str(baseline_port)}


def scenario_plan(port, workers):
    if type(workers) is not int or workers not in (1, 2):
        raise ValueError("ブラウザー専用計測の並列数は1または2です。")
    if type(port) is not int or not 1024 <= port <= 65535 - (2 * len(WORKFLOWS) - 1):
        raise ValueError("各導線と利用集計の予備ポートを確保できません。")
    return {name: port + index * 2 for index, name in enumerate(WORKFLOWS)}


def run_scenarios(port, workers, runner):
    plan = scenario_plan(port, workers)
    started = time.monotonic_ns()

    def elapsed():
        return (time.monotonic_ns() - started) // 1_000_000

    def run(mode):
        first = elapsed()
        value = runner(mode, plan[mode])
        return mode, value, {"port": plan[mode], "start_ms": first, "end_ms": elapsed()}

    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(run, plan))
    return {name: value for name, value, _ in rows}, {
        "workers": workers,
        "wall_ms": elapsed(),
        "stages": {name: record for name, _, record in rows},
    }


def check_timing(timing, report):
    if (
        set(timing) != {"sha", "distribution", "workers", "wall_ms", "stages", "wheels"}
        or timing["sha"] != report["sha"]
        or timing["distribution"] != report["distribution"]
        or type(timing["workers"]) is not int
        or timing["workers"] not in (1, 2)
        or type(timing["wall_ms"]) is not int
        or timing["wall_ms"] < 1
        or set(timing["stages"]) != WORKFLOWS.keys()
        or set(timing["wheels"]) != set(WHEEL_NAMES)
    ):
        raise ValueError("並列計測の版・実行時間・導線・依存が不一致です。")
    plan = scenario_plan(timing["stages"][next(iter(WORKFLOWS))]["port"], timing["workers"])
    events = []
    for mode, row in timing["stages"].items():
        if (
            set(row) != {"port", "start_ms", "end_ms"}
            or row["port"] != plan[mode]
            or type(row["start_ms"]) is not int
            or type(row["end_ms"]) is not int
            or not 0 <= row["start_ms"] < row["end_ms"] <= timing["wall_ms"]
        ):
            raise ValueError("並列計測のポートまたは実行区間が不正です。")
        events.extend([(row["start_ms"], 1), (row["end_ms"], -1)])
    active = peak = 0
    for _, change in sorted(events):
        active += change
        peak = max(peak, active)
    if active or peak != timing["workers"]:
        raise ValueError("計測した並列数が指定値と一致しません。")
    for row in timing["wheels"].values():
        if (
            set(row) != {"file", "sha256", "cache_hit"}
            or not re.fullmatch(r"[A-Za-z0-9_.-]+\.(?:whl|zip)", row["file"])
            or not re.fullmatch(r"[a-f0-9]{64}", row["sha256"])
            or type(row["cache_hit"]) is not bool
        ):
            raise ValueError("固定依存の取得・キャッシュ記録が不正です。")
    return peak


def measure(wheels, destination, port, *, workers=1, download=False, server=fixture):
    """各導線の正常版と計測版を比較し、全局面がそろった結果だけを保存する。"""
    scenario_plan(port, workers)
    if destination.exists():
        raise ValueError("計測結果には新しい保存先を指定してください。")
    if not download and not wheels.is_dir():
        raise ValueError("計測資材のディレクトリを指定してください。")

    def offline(*args, **kwargs):
        raise ValueError("固定した計測依存がキャッシュにありません。")

    fixed_wheels = prepare_wheels(
        wheels, json.loads((DIST / LOCK).read_text(encoding="utf-8")), fetch=urlopen if download else offline
    )
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    files = inventory(DIST)
    with tempfile.TemporaryDirectory(prefix="fumitsugi-browser-coverage-") as temp:
        root = Path(temp)

        def runner(mode, assigned_port):
            scenario = root / mode
            scenario.mkdir()
            output = scenario / "receipt.json"
            with scenario_environment(server, scenario, assigned_port, mode) as env:
                subprocess.run(["node", HARNESS, str(wheels), str(output), mode], env=env, check=True, timeout=180)
            return json.loads(output.read_text(encoding="utf-8"))

        receipts, timing = run_scenarios(port, workers, runner)
        report = summarize(receipts, source, files, Path.cwd())
        timing.update(sha=source, distribution=report["distribution"], wheels=fixed_wheels)
        check_timing(timing, report)
    with destination.open("x", encoding="utf-8") as stream:
        json.dump({"receipts": receipts, "report": report, "timing": timing}, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("wheels", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--port", type=int, default=8044)
    parser.add_argument("--download-wheels", action="store_true")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    report = measure(args.wheels, args.output, args.port, workers=args.workers, download=args.download_wheels)
    timing = json.loads(args.output.read_text())["timing"]
    print("\n".join(markdown(report)))
    print(f"\n並列数 {timing['workers']}：全導線 {timing['wall_ms']} ms（各導線、固定依存の取得記録はJSONに保存）")

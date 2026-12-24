"""配布前のブラウザー試験を漏れなく動かし、完了した工程を記録する。"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
from time import monotonic

RUN_RECEIPT = Path("build/evidence/browser-run.json")
COMMANDS = {
    "lifecycle": ("tests/e2e/lifecycle.cjs", "--local"),
    "intake": ("tests/e2e/markdown-intake.cjs",),
    "portal": ("tests/e2e/portal.cjs",),
    "demo": ("tests/e2e/demo_review.cjs",),
    "guides": ("tests/e2e/guide_check.cjs",),
}
PORTS = {"lifecycle": "8043", "intake": "8043", "portal": "8042", "demo": "8043", "guides": "8042"}


def check_receipt(receipt, source):
    """別の実行、試験の欠落・二重計上・失敗を配布証跡に混ぜない。"""
    if receipt["source"] != source or type(receipt["workers"]) is not int or receipt["workers"] not in (1, 2):
        raise ValueError("ブラウザー試験の実行元か分割数が不一致です。")
    rows = receipt["stages"]
    if Counter(row["id"] for row in rows) != Counter(COMMANDS.keys()):
        raise ValueError("ブラウザー試験の工程に欠落または重複があります。")
    if any(row["result"] != "成功" or type(row["elapsed_ms"]) is not int or row["elapsed_ms"] < 0 for row in rows):
        raise ValueError("完了していないブラウザー試験があります。")


def execute(stage, *, trace=None, guide_ranges=None):
    """既存の合成データ用ブラウザー試験を実行し、成功した時だけ所要時間を返す。"""
    env = os.environ | {
        "FUMITSUGI_TEST_PORT": PORTS[stage],
        "FUMITSUGI_BROWSER_PYTHON": sys.executable,
    }
    env.pop("UI_COMPARISON_DIR", None)
    if stage == "intake":
        env["UI_COMPARISON_DIR"] = "build/evidence/demo-intake"
    if trace is not None:
        env = trace.environment(stage, env)
    if guide_ranges is not None:
        env = guide_ranges.environment(stage, env)
    started = monotonic()
    subprocess.run(["node", *COMMANDS[stage]], env=env, check=True)
    elapsed = round((monotonic() - started) * 1000)
    if guide_ranges is not None:
        guide_ranges.complete(stage)
    return elapsed


def run(source, workers, report=RUN_RECEIPT, runner=execute):
    """独立したDBを使う工程だけを並行化し、デモ比較は両方の画像が揃ってから実行する。"""
    if type(workers) is not int or workers not in (1, 2):
        raise ValueError("ブラウザー試験の分割数は1または2です。")
    report.unlink(missing_ok=True)

    def chain(*stages):
        return [{"id": stage, "result": "成功", "elapsed_ms": runner(stage)} for stage in stages]

    if workers == 1:
        rows = chain("lifecycle", "intake", "portal")
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            other = pool.submit(chain, "lifecycle", "intake")
            rows = chain("portal") + other.result()
    rows += chain("demo", "guides")
    receipt = {"source": source, "workers": workers, "stages": rows}
    check_receipt(receipt, source)
    by_id = {row["id"]: row for row in rows}
    receipt["stages"] = [by_id[stage] for stage in COMMANDS]
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser()
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--guide-ranges", action="store_true")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    source = identity()
    if args.guide_ranges:
        from packages.tools.ci.guide_stage_ranges import REPORT as GUIDE_REPORT
        from packages.tools.ci.guide_stage_ranges import GuideStageRanges

        GUIDE_REPORT.unlink(missing_ok=True)
    if args.trace:
        from packages.tools.ci.browser_trace import REPORT, BrowserTrace

        REPORT.unlink(missing_ok=True)
        with tempfile.TemporaryDirectory(prefix="fumitsugi-browser-trace-") as directory:
            trace = BrowserTrace(Path(directory), source, PORTS)
            if args.guide_ranges:
                ranges_dir = Path(directory) / "guide-ranges"
                ranges_dir.mkdir()
                guide_ranges = GuideStageRanges(ranges_dir, source, int(os.environ["GITHUB_RUN_ATTEMPT"]))
            else:
                guide_ranges = None
            run(source, args.workers, runner=partial(execute, trace=trace, guide_ranges=guide_ranges))
            trace.write()
            if guide_ranges is not None:
                guide_ranges.write()
    elif args.guide_ranges:
        with tempfile.TemporaryDirectory(prefix="fumitsugi-guide-ranges-") as directory:
            guide_ranges = GuideStageRanges(Path(directory), source, int(os.environ["GITHUB_RUN_ATTEMPT"]))
            run(source, args.workers, runner=partial(execute, guide_ranges=guide_ranges))
            guide_ranges.write()
    else:
        run(source, args.workers)

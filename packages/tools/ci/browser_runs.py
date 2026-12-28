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


CAPTURE_STAGES = tuple(stage for stage in COMMANDS if stage != "guides")
GUIDE_STAGES = ("guides",)


def check_receipt(receipt, source, stages=tuple(COMMANDS)):
    """別の実行、試験の欠落・二重計上・失敗を配布証跡に混ぜない。"""
    if receipt["source"] != source or type(receipt["workers"]) is not int or receipt["workers"] not in (1, 2):
        raise ValueError("ブラウザー試験の実行元か分割数が不一致です。")
    rows = receipt["stages"]
    if Counter(row["id"] for row in rows) != Counter(stages):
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
    if stage == "portal" and "FUMITSUGI_PORTAL_WORKERS" in env:
        from packages.tools.ci.portal_shards import capture

        if trace is None or guide_ranges is None:
            raise ValueError("分割撮影にはPythonとNodeの同時計測が必要です。")
        elapsed, guide_ranges.stages[stage] = capture(
            env, guide_ranges.expected, int(env["FUMITSUGI_PORTAL_WORKERS"])
        )
        return elapsed
    started = monotonic()
    subprocess.run(["node", *COMMANDS[stage]], env=env, check=True)
    elapsed = round((monotonic() - started) * 1000)
    if guide_ranges is not None:
        guide_ranges.complete(stage)
    return elapsed


def run(source, workers, report=RUN_RECEIPT, runner=execute, *, stages=tuple(COMMANDS)):
    """独立したDBを使う工程だけを並行化し、デモ比較は両方の画像が揃ってから実行する。"""
    if type(workers) is not int or workers not in (1, 2):
        raise ValueError("ブラウザー試験の分割数は1または2です。")
    if stages not in (tuple(COMMANDS), CAPTURE_STAGES, GUIDE_STAGES):
        raise ValueError("ブラウザー試験の分割工程が不正です。")
    report.unlink(missing_ok=True)

    def chain(*stages):
        rows = []
        for stage in stages:
            print(f"Browser stage {stage} start", flush=True)
            observation = runner(stage)
            record = observation if isinstance(observation, dict) else {"elapsed_ms": observation}
            elapsed = record["elapsed_ms"]
            print(f"Browser stage {stage} complete ({elapsed} ms)", flush=True)
            rows.append({"id": stage, "result": "成功", **record})
        return rows

    if stages == GUIDE_STAGES:
        rows = []
    elif workers == 1:
        rows = chain("lifecycle", "intake", "portal")
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            other = pool.submit(chain, "lifecycle", "intake")
            rows = chain("portal") + other.result()
    rows += chain(*(stage for stage in ("demo", "guides") if stage in stages))
    receipt = {"source": source, "workers": workers, "stages": rows}
    check_receipt(receipt, source, stages)
    by_id = {row["id"]: row for row in rows}
    receipt["stages"] = [by_id[stage] for stage in stages]
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser()
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--guide-ranges", action="store_true")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=1)
    parser.add_argument("--part", choices=("all", "capture", "guides"), default="all")
    parser.add_argument("--report-directory", type=Path, default=RUN_RECEIPT.parent)
    args = parser.parse_args()
    stages = {"all": tuple(COMMANDS), "capture": CAPTURE_STAGES, "guides": GUIDE_STAGES}[args.part]
    report = args.report_directory / RUN_RECEIPT.name
    source = identity()
    if args.guide_ranges:
        from packages.tools.ci.guide_stage_ranges import REPORT as GUIDE_REPORT
        from packages.tools.ci.guide_stage_ranges import GuideStageRanges

        guide_report = args.report_directory / GUIDE_REPORT.name
        guide_report.unlink(missing_ok=True)
        part = None if args.part == "all" else args.part
    if args.trace:
        from packages.tools.ci.browser_trace import REPORT, BrowserTrace

        trace_report = args.report_directory / REPORT.name
        trace_report.unlink(missing_ok=True)
        with tempfile.TemporaryDirectory(prefix="fumitsugi-browser-trace-") as directory:
            trace = BrowserTrace(Path(directory), source, {stage: PORTS[stage] for stage in stages})
            if args.guide_ranges:
                ranges_dir = Path(directory) / "guide-ranges"
                ranges_dir.mkdir()
                guide_ranges = GuideStageRanges(ranges_dir, source, int(os.environ["GITHUB_RUN_ATTEMPT"]))
            else:
                guide_ranges = None
            run(
                source,
                args.workers,
                report,
                runner=partial(execute, trace=trace, guide_ranges=guide_ranges),
                stages=stages,
            )
            trace.write(trace_report)
            if guide_ranges is not None:
                guide_ranges.write(guide_report, report, part=part)
    elif args.guide_ranges:
        with tempfile.TemporaryDirectory(prefix="fumitsugi-guide-ranges-") as directory:
            guide_ranges = GuideStageRanges(Path(directory), source, int(os.environ["GITHUB_RUN_ATTEMPT"]))
            run(source, args.workers, report, runner=partial(execute, guide_ranges=guide_ranges), stages=stages)
            guide_ranges.write(guide_report, report, part=part)
    else:
        run(source, args.workers, report, stages=stages)

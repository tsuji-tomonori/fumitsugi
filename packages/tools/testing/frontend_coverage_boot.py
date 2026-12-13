"""Browser-only collection in a disposable route override. No measurement changes to the app."""

import hashlib
import json
import os
import sys
from pathlib import Path

from js import window
from pyodide.ffi import create_proxy


def normalize_points(recorder, root, report):
    """Wasmの旧coverageが報告する余分なイベントを、実行可能な位置に限定する。"""
    for name, row in report["files"].items():
        # 7.4.4で固定した解析器を使う。JSONのexecutedだけでは分母外の呼出・文書文字列を含む。
        analysis = recorder._analyze(str(root / name))
        statements = set(analysis.statements)
        covered = statements & set(row["executed_lines"])
        excluded = set(analysis.excluded)
        exits = analysis.branch_stats()
        possible = {
            (start, end) for start, end in analysis.arc_possibilities() if start in exits and end not in excluded
        }
        taken = possible & {tuple(pair) for pair in row["executed_branches"]}
        left = possible - taken
        if (
            len(statements) != row["summary"]["num_statements"]
            or len(covered) != row["summary"]["covered_lines"]
            or statements - covered != set(row["missing_lines"])
            or len(possible) != row["summary"]["num_branches"]
            or len(taken) != row["summary"]["covered_branches"]
            or left != {tuple(pair) for pair in row["missing_branches"]}
        ):
            raise RuntimeError(f"coverage positions did not match summary: {name}")
        row["executed_lines"] = sorted(covered)
        row["executed_branches"] = sorted(taken)
    return report


def measure():
    os.environ["COVERAGE_CORE"] = "pytrace"
    from coverage import Coverage, __version__

    names = json.loads(Path("_coverage_sources.json").read_text())
    root = Path.cwd().resolve()
    sources = [str(root / name) for name in names]
    if any(not Path(source).is_file() for source in sources):
        raise RuntimeError("the source inventory was not delivered to the browser")
    recorder = Coverage(branch=True, include=sources, data_file=None, config_file=False)

    def response():
        recorder.stop()
        try:
            data = recorder.get_data()
            measured = sorted(name for name in data.measured_files() if data.arcs(name))
            if not measured or not data.has_arcs():
                raise RuntimeError("missing browser measurement or arcs")
            if not set(measured) <= set(sources):
                raise RuntimeError("trace escaped source inventory")
            data.touch_files(sources)
            filename = "_poc_browser_coverage.json"
            recorder.json_report(outfile=filename)
            return json.dumps(
                {
                    "coverage": normalize_points(recorder, root, json.loads(Path(filename).read_text())),
                    "source_hashes": {
                        name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in names
                    },
                    "measured_before_touch": [Path(name).relative_to(root).as_posix() for name in measured],
                    "runtime": sys.version.split()[0],
                    "platform": sys.platform,
                    "coverage_version": __version__,
                    "trace_core": os.environ["COVERAGE_CORE"],
                }
            )
        finally:
            recorder.start()

    window.fumiCoverageReport = create_proxy(response)
    entry = root / "app.py"
    recorder.start()
    exec(
        compile(entry.read_text(encoding="utf-8"), str(entry), "exec"),
        {"__file__": str(entry), "__name__": "__main__"},
    )


measure()

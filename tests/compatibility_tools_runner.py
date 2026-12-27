"""前版と新版の互換検査を各一回実行し、その実CLIと子処理の位置明細を封印する。"""

import argparse
import json
import os
import runpy
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

FILES = (
    "packages/tools/testing/native_spreadsheet_compatibility.py",
    "packages/tools/testing/approval_graph_compatibility.py",
)
RECEIPTS = ("native-spreadsheet-compatibility.json", "approval-graph-compatibility.json")
OUTPUT = "compatibility-tools-coverage.json"


def collect(base):
    root = Path.cwd().resolve()
    sys.path.insert(0, str(root))
    import coverage

    from packages.tools.ci.provenance import identity

    paths = [str(root / name) for name in FILES]
    work = root / "build/compatibility-tool-positions"
    work.mkdir(parents=True, exist_ok=False)
    data = work / ".coverage"
    config = work / "coverage.ini"
    config.write_text("[run]\nbranch = True\n")
    calls = []
    original = subprocess.run

    def launch(args, **kwargs):
        if len(args) > 4 and args[0] == sys.executable and args[1] in paths and "--step" in args:
            child = str(data) + "." + str(len(calls))
            calls.append((args[1], args[args.index("--step") + 1]))
            args = [
                sys.executable,
                "-m",
                "coverage",
                "run",
                "--rcfile=" + str(config),
                "--data-file=" + child,
                "--branch",
                "--include=" + args[1],
                *args[1:],
            ]
        return original(args, **kwargs)

    recorder = coverage.Coverage(branch=True, include=paths, data_file=str(data), config_file=False)
    previous = sys.argv[:]
    recorder.start()
    try:
        with patch.object(subprocess, "run", launch):
            sys.argv = [paths[0], "--joint-base", base]
            runpy.run_path(paths[0], run_name="__main__")
            sys.argv = [paths[1], "--base", base]
            runpy.run_path(paths[1], run_name="__main__")
    finally:
        sys.argv = previous
        recorder.stop()
        recorder.save()
    from packages.tools.testing.native_spreadsheet_compatibility import JOINT_STEPS

    assert calls == [
        *(
            (paths[0], name)
            for name in (
                "legacy",
                "off",
                "on",
                "old-client",
                "pending",
                "rollback-off",
                "restore-on",
                "legacy-hazard",
                "legacy-reader",
                *JOINT_STEPS,
            )
        ),
        *((paths[1], name) for name in ("seed", "old", "floor")),
    ], calls
    recorder.combine(data_paths=[str(work)], strict=True, keep=True)
    raw = work / "coverage.json"
    recorder.json_report(morfs=paths, outfile=str(raw))
    report = json.loads(raw.read_text())
    report["files"] = {
        Path(name).resolve().relative_to(root).as_posix(): row for name, row in report["files"].items()
    }
    result = {
        "source": identity(),
        "attempt": int(os.environ.get("GITHUB_RUN_ATTEMPT", "1")),
        "source_hashes": {name: sha256((root / name).read_bytes()).hexdigest() for name in FILES},
        "runner_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "existing_receipts": {name: sha256((root / "build" / name).read_bytes()).hexdigest() for name in RECEIPTS},
        "base": subprocess.check_output(["git", "rev-parse", base], text=True).strip(),
        "coverage": report,
    }
    from packages.tools.testing.coverage_gate import verify_compatibility_tools

    verify_compatibility_tools(root, root / "build", result, result["source"], result["attempt"], result["base"])
    (root / "build" / OUTPUT).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    for name, row in report["files"].items():
        print(name, row["summary"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    if args.verify is None:
        collect(args.base)
    else:
        sys.path.insert(0, str(Path.cwd()))
        from packages.tools.ci.provenance import identity
        from packages.tools.testing.coverage_gate import verify_compatibility_tools

        source = identity()
        base = subprocess.check_output(["git", "rev-parse", args.base], text=True).strip()
        report = json.loads((args.verify / OUTPUT).read_text())
        verify_compatibility_tools(Path.cwd(), args.verify, report, source, args.check_attempt, base)
        print("旧版・新版の互換検査器と原本、同一source/試行の位置を照合済み")

"""既存アーキテクチャ検査とロック済み実Moto経路を同じ実ソースの位置で結合する。"""

import argparse
import json
import os
import sys
from hashlib import sha256
from pathlib import Path

SOURCE = "packages/tools/testing/synthetic_lifecycle.py"
RUNNER = "tests/synthetic_tools_runner.py"
RECORD = "synthetic-lifecycle-coverage.json"


def prepare(directory, source=SOURCE):
    import coverage

    directory.mkdir(parents=True, exist_ok=False)
    bootstrap = directory / "bootstrap"
    bootstrap.mkdir()
    (bootstrap / "coverage").symlink_to(Path(coverage.__file__).resolve().parent, target_is_directory=True)
    (bootstrap / "sitecustomize.py").write_text("import coverage\ncoverage.process_startup()\n")
    (directory / "coverage.ini").write_text(f"[run]\nbranch = True\nparallel = True\ninclude =\n    */{source}\n")


def combine_positions(directory, architecture, source):
    import coverage

    root = Path.cwd().resolve()
    target = str(root / source)
    recorder = coverage.Coverage(
        branch=True, include=[target], data_file=str(directory / "combined"), config_file=False
    )
    output = recorder.get_data()

    def load(paths):
        used = False
        for name in paths:
            data = coverage.CoverageData(basename=str(name))
            data.read()
            if any(str(Path(p).resolve()) == target and data.lines(p) for p in data.measured_files()):
                if not data.has_arcs():
                    raise ValueError("模擬検査器の分岐位置が不足しています。")
                used = True
                output.update(data, map_path=lambda p: str(Path(p).resolve()))
        return used

    if not load([architecture]) or not load(sorted(directory.glob(".coverage.*"))):
        raise ValueError("アーキテクチャと実Motoの両方の実測が必要です。")
    recorder.save()
    raw = directory / "combined.json"
    recorder.json_report(morfs=[target], outfile=str(raw))
    coverage_report = json.loads(raw.read_text())
    coverage_report["files"] = {
        Path(name).resolve().relative_to(root).as_posix(): row for name, row in coverage_report["files"].items()
    }
    return coverage_report


def collect(directory, architecture, evidence):
    from packages.tools.ci.provenance import identity
    from packages.tools.testing.coverage_gate import verify_synthetic_tools

    root = Path.cwd().resolve()
    coverage_report = combine_positions(directory, architecture, SOURCE)
    inputs = (SOURCE, SOURCE + ".lock", RUNNER)
    receipts = ("synthetic-lifecycle-template.json", "synthetic-lifecycle.json")
    result = {
        "source": identity(),
        "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
        "sources": {name: sha256((root / name).read_bytes()).hexdigest() for name in inputs},
        "receipts": {name: sha256((evidence / name).read_bytes()).hexdigest() for name in receipts},
        "coverage": coverage_report,
    }
    counts = verify_synthetic_tools(root, evidence, result, result["source"], result["attempt"])
    (evidence / RECORD).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print("合成検査器の独立位置・既存実Moto/受領・構成検査:", counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", type=Path)
    parser.add_argument("--collect", type=Path)
    parser.add_argument("--architecture", type=Path)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    sys.path.insert(0, str(Path.cwd()))
    if args.prepare is not None:
        prepare(args.prepare)
    elif args.collect is not None:
        collect(args.collect, args.architecture, args.evidence)
    elif args.verify is not None:
        from packages.tools.ci.provenance import identity
        from packages.tools.testing.coverage_gate import verify_synthetic_tools

        report = json.loads((args.verify / RECORD).read_text())
        verify_synthetic_tools(Path.cwd(), args.verify, report, identity(), args.check_attempt)
        print("同じ合成構成・実Moto記録と独立測定を照合済み")
    else:
        parser.error("prepare, collect or verify is required")

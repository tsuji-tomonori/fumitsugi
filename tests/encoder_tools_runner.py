"""配布版の既存3検査を一度ずつ実行し、検査器自身の独立実行位置を同時に保存する。"""

import json
import runpy
import subprocess
import sys
from copy import deepcopy
from hashlib import sha256
from pathlib import Path


def isolated(location, data_file, probe, args):
    """-I -Sのまま計測ライブラリだけを追加し、モデル依存は配布物内から取得する。"""
    sys.path.insert(0, location)
    import coverage

    sys.path.remove(location)
    assert Path(coverage.__file__).resolve().is_relative_to(Path(location).resolve())
    recorder = coverage.Coverage(branch=True, include=[probe], data_file=data_file, config_file=False)
    sys.argv = [probe, *args]
    recorder.start()
    try:
        runpy.run_path(probe, run_name="__main__")
    finally:
        recorder.stop()
        recorder.save()


def validate_existing(root, dist, positions, journey, unit, coverage):
    """正常の実モデル記録を使い、記録器の拒否局面だけを追加実行する。"""
    from types import SimpleNamespace
    from unittest.mock import patch

    probe = json.loads(unit.PROBE.read_text())
    receipt = json.loads(unit.REPORT.read_text())
    source = receipt["source"]

    def reject(function, fragment):
        try:
            function()
        except (ValueError, RuntimeError) as error:
            if fragment not in str(error):
                raise
        else:
            raise AssertionError("不正な計測記録を受け入れました: " + fragment)

    broken = deepcopy(probe)
    broken["journey"]["source"] = {}
    reject(lambda: journey.validate_report(root, broken, source), "実行元")
    broken = deepcopy(probe)
    broken["journey"]["wrong_rate"] = 1
    reject(lambda: journey.validate_report(root, broken, source), "順位")
    captured = positions / "captured-baseline.json"
    real_result = probe["journey"]["current"]
    with patch.object(journey, "replay", return_value=real_result) as boundary:
        sys.argv = ["encoder_journey", "--capture-baseline", str(captured)]
        journey.main()
        boundary.assert_called_once_with(dist, legacy=False)
    assert json.loads(captured.read_text()) == real_result
    with patch.object(journey.subprocess, "Popen", side_effect=RuntimeError("fixture launch stopped")) as launch:
        reject(lambda: journey.replay(dist), "fixture launch stopped")
        assert launch.call_args.args[0][-3:] == [
            str(root / "packages/tools/testing/encoder_probe.py"),
            "--serve",
            str(dist),
        ]

    empty = positions / "no-lock"
    empty.mkdir()
    reject(lambda: unit.check_report(empty, receipt, probe, source), "固定ロック")
    reject(lambda: unit.check_report(root, receipt | {"source": {}}, probe, source), "配布元")
    reject(lambda: unit.check_report(root, receipt | {"cases": {}}, probe, source), "未実行")
    broken = deepcopy(receipt)
    broken["coverage"]["meta"]["branch_coverage"] = False
    reject(lambda: unit.check_report(root, broken, probe, source), "分岐測定")
    broken = deepcopy(receipt)
    broken["coverage"]["files"]["foreign.py"] = broken["coverage"]["files"]["handler.py"]
    reject(lambda: unit.check_report(root, broken, probe, source), "配布元以外")
    broken = deepcopy(receipt)
    row = broken["coverage"]["files"]["handler.py"]
    row["executed_lines"].append(row["executed_lines"][0])
    reject(lambda: unit.check_report(root, broken, probe, source), "実行箇所")
    broken = deepcopy(receipt)
    row = broken["coverage"]["files"]["handler.py"]
    row["missing_lines"] += row["executed_lines"]
    row["executed_lines"] = []
    row["summary"]["covered_lines"] = 0
    reject(lambda: unit.check_report(root, broken, probe, source), "満たしません")
    with patch.object(unit.unittest, "TextTestRunner") as test_runner:
        test_runner.return_value.run.return_value = SimpleNamespace(testsRun=0)
        reject(lambda: unit.run_cases(None, None), "未実行")
    # Default isolated recorder's failure path: do not rerun inference or publish
    # a substitute receipt. Reject a module outside the distribution before any test.
    from unittest.mock import Mock

    fake = Mock()
    with (
        patch.object(coverage, "Coverage", return_value=fake),
        patch.dict(sys.modules, {"handler": SimpleNamespace(__file__=str(root / "not-from-distribution.py"))}),
    ):
        reject(lambda: runpy.run_module(unit.__name__, run_name="__main__"), "配布物以外")
    fake.start.assert_called_once()
    fake.stop.assert_called_once()
    assert json.loads(unit.REPORT.read_text()) == receipt and json.loads(unit.PROBE.read_text()) == probe


def main():
    root = Path.cwd().resolve()
    sys.path.insert(0, str(root))
    import coverage

    from packages.tools.ci.provenance import identity

    files = [
        root / "packages/tools/testing" / (name + ".py")
        for name in ("encoder_probe", "encoder_journey", "encoder_unit")
    ]
    probe_path = files[0]
    dist = root / "build/encoder"
    positions = root / "build/encoder-tool-positions"
    positions.mkdir(exist_ok=False)
    locator = str(Path(coverage.__file__).resolve().parent.parent)
    launcher = str(Path(__file__).resolve())
    data_file = positions / ".coverage"
    subprocess.run(
        [sys.executable, "-I", "-S", launcher, "--isolated", locator, str(data_file) + ".probe", str(probe_path)],
        check=True,
    )
    recorder = coverage.Coverage(
        branch=True,
        include=[*map(str, files), str(dist / "handler.py")],
        data_file=str(data_file),
        config_file=False,
    )
    original_argv = sys.argv[:]
    command = [
        sys.executable,
        "-I",
        "-S",
        launcher,
        "--isolated",
        locator,
        str(data_file) + ".serve",
        str(probe_path),
        "--serve",
        str(dist),
    ]
    recorder.start()
    try:
        from packages.tools.testing import encoder_journey, encoder_unit

        sys.argv = [str(files[1])]
        encoder_journey.main(probe_command=command)
        encoder_unit.main(recorder=recorder)
        validate_existing(root, dist, positions, encoder_journey, encoder_unit, coverage)
    finally:
        sys.argv = original_argv
        recorder.stop()
        recorder.save()
    recorder.combine(data_paths=[str(positions)], strict=True, keep=True)
    raw = positions / "coverage.json"
    recorder.json_report(morfs=list(map(str, files)), outfile=str(raw))
    report = json.loads(raw.read_text())
    report["files"] = {
        Path(name).resolve().relative_to(root).as_posix(): row for name, row in report["files"].items()
    }
    evidence = root / "build/evidence"
    result = {
        "source": identity(),
        "runner_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_hashes": {
            path.relative_to(root).as_posix(): sha256(path.read_bytes()).hexdigest() for path in files
        },
        "existing_receipts": {
            name: sha256((evidence / name).read_bytes()).hexdigest()
            for name in ("encoder.json", "encoder-unit-coverage.json")
        },
        "coverage": report,
    }
    from packages.tools.testing.coverage_gate import verify_encoder_tools

    verify_encoder_tools(root, evidence, result, result["source"])
    (evidence / "encoder-tools-coverage.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    for path, row in report["files"].items():
        print(path, row["summary"])


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--isolated":
        isolated(*sys.argv[2:5], sys.argv[5:])
    else:
        main()

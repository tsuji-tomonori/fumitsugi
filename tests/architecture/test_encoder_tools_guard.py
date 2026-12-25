"""実エンコーダー検査器の追加専用証跡を、合成の既知位置で独立検査する。"""

from copy import deepcopy
from hashlib import sha256

from coverage.parser import PythonParser

from packages.tools.testing.coverage_gate import ENCODER_TOOLS, ENCODER_TOOLS_RUNNER, verify_encoder_tools


def synthetic_encoder_tools_report(root, source):
    """架空の全実行位置。実計測ではなく、配布証跡の拒否検査専用。"""
    files = {}
    hashes = {}
    for name in ENCODER_TOOLS:
        path = root / name
        hashes[name] = sha256(path.read_bytes()).hexdigest()
        parser = PythonParser(text=path.read_text(), filename=name)
        parser.parse_source()
        lines = sorted(parser.statements)
        starts = {line for line, count in parser.exit_counts().items() if count > 1}
        arcs = sorted([list(arc) for arc in parser.arcs() if arc[0] in starts])
        files[name] = {
            "summary": {
                "covered_lines": len(lines),
                "num_statements": len(lines),
                "covered_branches": len(arcs),
                "num_branches": len(arcs),
            },
            "executed_lines": lines,
            "missing_lines": [],
            "excluded_lines": sorted(parser.excluded),
            "executed_branches": arcs,
            "missing_branches": [],
        }
    return {
        "source": source,
        "source_hashes": hashes,
        "runner_sha256": sha256((root / ENCODER_TOOLS_RUNNER).read_bytes()).hexdigest(),
        "existing_receipts": {
            name: sha256((root / "build/evidence" / name).read_bytes()).hexdigest()
            for name in ("encoder.json", "encoder-unit-coverage.json")
        },
        "coverage": {"meta": {"branch_coverage": True}, "files": files},
    }


def test_encoder_tools_receipt_guard(tmp_path, expected_error):
    """専用source3本の分母・SHA・実モデル原本と別実行・欠測・水増しを拒否する。"""
    source = {"sha": "a" * 40, "run": "1"}
    for name in (*ENCODER_TOOLS, ENCODER_TOOLS_RUNNER):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("def check(n):\n    if n:\n        return 1\n    return 2\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    evidence = tmp_path / "build/evidence"
    evidence.mkdir(parents=True)
    for name in ("encoder.json", "encoder-unit-coverage.json"):
        (evidence / name).write_text("synthetic original " + name)
    report = synthetic_encoder_tools_report(tmp_path, source)
    result = verify_encoder_tools(tmp_path, evidence, report, source)
    assert all(row == {"line": (4, 4), "branch": (2, 2)} for row in result.values())
    for key, value in (
        ("source", source | {"run": "2"}),
        ("source_hashes", {}),
        ("runner_sha256", "b" * 64),
        ("existing_receipts", {}),
    ):
        with expected_error(ValueError, match="配布元"):
            verify_encoder_tools(tmp_path, evidence, report | {key: value}, source)
    for edit, message in (
        (lambda row: row["coverage"]["meta"].update(branch_coverage=False), "分岐測定"),
        (lambda row: row["coverage"]["files"].pop(ENCODER_TOOLS[0]), "欠落"),
        (
            lambda row: row["coverage"]["files"].update(foreign=row["coverage"]["files"][ENCODER_TOOLS[0]]),
            "対象外",
        ),
    ):
        wrong = deepcopy(report)
        edit(wrong)
        with expected_error(ValueError, match=message):
            verify_encoder_tools(tmp_path, evidence, wrong, source)
    wrong = deepcopy(report)
    wrong["coverage"]["files"][ENCODER_TOOLS[0]]["executed_lines"][0] = 100
    with expected_error(ValueError, match="実ソース分母"):
        verify_encoder_tools(tmp_path, evidence, wrong, source)
    wrong = deepcopy(report)
    row = wrong["coverage"]["files"][ENCODER_TOOLS[0]]
    row["missing_branches"].append(row["executed_branches"].pop())
    row["summary"]["covered_branches"] -= 1
    with expected_error(ValueError, match="下回っています"):
        verify_encoder_tools(tmp_path, evidence, wrong, source)
    changed = evidence / "encoder.json"
    changed.write_text("changed")
    with expected_error(ValueError, match="既存実測記録"):
        verify_encoder_tools(tmp_path, evidence, report, source)
    changed.unlink()
    with expected_error(ValueError, match="不足"):
        verify_encoder_tools(tmp_path, evidence, report, source)

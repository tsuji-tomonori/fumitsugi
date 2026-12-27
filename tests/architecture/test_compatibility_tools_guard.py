"""互換検査器の封印、分母・実行元・互換業務の独立した拒否条件。"""

import json
from copy import deepcopy
from hashlib import sha256

from coverage.parser import PythonParser

from packages.infra.approval_graph_floor import NATIVE_READER_FORMAT
from packages.tools.testing.coverage_gate import (
    COMPATIBILITY_RECEIPTS,
    COMPATIBILITY_TOOLS,
    COMPATIBILITY_TOOLS_RUNNER,
    verify_compatibility_tools,
)
from packages.tools.testing.native_spreadsheet_compatibility import JOINT_STEPS, LEGACY, LEGACY_READER


def synthetic_compatibility_report(root, source, base):
    """架空の全実行位置。実計測ではなく、配布証跡の拒否検査専用。"""
    files = {}
    hashes = {}
    for name in COMPATIBILITY_TOOLS:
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
        "attempt": 1,
        "base": base,
        "source_hashes": hashes,
        "runner_sha256": sha256((root / COMPATIBILITY_TOOLS_RUNNER).read_bytes()).hexdigest(),
        "existing_receipts": {
            name: sha256((root / "build/evidence" / name).read_bytes()).hexdigest()
            for name in COMPATIBILITY_RECEIPTS
        },
        "coverage": {"meta": {"branch_coverage": True}, "files": files},
    }


def test_compatibility_tools_receipt_guard(tmp_path, expected_error, monkeypatch):
    """合成の既知位置・原本で同一実行の判定を独立確認する。実旧新版の試験は別。"""
    source, base = {"sha": "a" * 40, "run": "1"}, "b" * 40
    reader = "c" * 64
    monkeypatch.setattr("packages.infra.approval_graph_floor.reader_contract", lambda _: reader)
    monkeypatch.setattr(
        "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract", lambda *_: reader
    )
    for name in (*COMPATIBILITY_TOOLS, COMPATIBILITY_TOOLS_RUNNER):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("def check(n):\n    if n:\n        return 1\n    return 2\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    evidence = tmp_path / "build/evidence"
    evidence.mkdir(parents=True)
    native = {
        "candidate": source["sha"],
        "legacy": LEGACY,
        "legacy_reader": LEGACY_READER,
        "reader_contract": reader,
        "native_reader_format": NATIVE_READER_FORMAT,
        "production_activation": False,
        "scope": "synthetic-only",
        "legacy_reader_http_statuses": [409, 409, 409],
        "cases": ["legacy", "off", "on", "old-client", "pending", "rollback-off", "restore-on"],
        "verified_immutable_versions": 3,
        "joint": {
            "previous": base,
            "candidate": source["sha"],
            "replay_previous": base,
            "replay_kind": "cross-source",
            "previous_reader_contract": reader,
            "reader_contract": reader,
            "scope": "synthetic-only",
            "production_activation": False,
            "status": "verified",
            "cases": list(JOINT_STEPS),
            "immutable_versions": 2,
            "audited_reads": 3,
            "rejected_operations": 7,
        },
    }
    graph = {
        "current": source["sha"],
        "previous": base,
        "old": {
            "graph_aware": True,
            "workspace": 200,
            "legacy_vote": 422,
            "delete_references": 1,
            "rejected_operations_unchanged": True,
            "read_audit": 2,
            "audit_index": True,
        },
        "floor": {
            "feature": "OFF",
            "pending_routes": "preserved",
            "delete": "refused",
            "legacy_vote": "refused",
            "settings": "refused",
            "publication": "joined",
            "access": "joined",
            "storage": "verified",
            "read_audit": 2,
            "audit_index": True,
        },
    }

    def build(native_value=native, graph_value=graph):
        for name, value in zip(COMPATIBILITY_RECEIPTS, (native_value, graph_value), strict=True):
            (evidence / name).write_text(json.dumps(value))
        return synthetic_compatibility_report(tmp_path, source, base)

    report = build()

    def check(value):
        return verify_compatibility_tools(tmp_path, evidence, value, source, 1, base)

    assert all(row == {"line": (4, 4), "branch": (2, 2)} for row in check(report).values())
    for key, value in (
        ("source", source | {"run": "2"}),
        ("attempt", 2),
        ("base", "c" * 40),
        ("source_hashes", {}),
        ("runner_sha256", "f" * 64),
        ("existing_receipts", {}),
    ):
        with expected_error(ValueError, match="一致しません"):
            check(report | {key: value})
    for edit, message in (
        (lambda row: row["coverage"]["meta"].update(branch_coverage=False), "分岐測定"),
        (lambda row: row["coverage"]["files"].pop(COMPATIBILITY_TOOLS[0]), "欠落"),
        (
            lambda row: row["coverage"]["files"][COMPATIBILITY_TOOLS[0]]["executed_lines"].__setitem__(0, 100),
            "実ソース分母",
        ),
    ):
        wrong = deepcopy(report)
        edit(wrong)
        with expected_error(ValueError, match=message):
            check(wrong)
    wrong = deepcopy(report)
    row = wrong["coverage"]["files"][COMPATIBILITY_TOOLS[0]]
    row["missing_branches"].append(row["executed_branches"].pop())
    row["summary"]["covered_branches"] -= 1
    with expected_error(ValueError, match="下回っています"):
        check(wrong)
    for bad in (
        {"legacy_reader_http_statuses": [409, 200, 409]},
        {"production_activation": True},
        {"reader_contract": "incorrect"},
        {"verified_immutable_versions": 2},
    ):
        with expected_error(ValueError, match="表計算互換"):
            check(build(native | bad))
    for bad in (
        None,
        native["joint"] | {"previous": "d" * 40},
        native["joint"] | {"candidate": base},
        native["joint"] | {"replay_previous": source["sha"]},
        native["joint"] | {"replay_kind": "self-replay"},
        native["joint"] | {"status": "reader-contract-mismatch"},
        native["joint"] | {"cases": ["joint-seed"]},
        native["joint"] | {"immutable_versions": 1},
        native["joint"] | {"audited_reads": 2},
        native["joint"] | {"rejected_operations": 6},
        native["joint"] | {"production_activation": True},
        native["joint"] | {"production_activation": 0},
        native["joint"] | {"previous_reader_contract": "d" * 64},
    ):
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": bad}))
    with monkeypatch.context() as isolated:
        isolated.setattr(
            "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract", lambda *_: "d" * 64
        )
        mismatch = native["joint"] | {
            "previous_reader_contract": "d" * 64,
            "replay_previous": source["sha"],
            "replay_kind": "self-replay",
            "status": "reader-contract-mismatch",
        }
        assert check(build(native | {"joint": mismatch}))
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": mismatch | {"replay_previous": base}}))
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": mismatch | {"replay_kind": "cross-source", "status": "verified"}}))
        with expected_error(ValueError, match="共同床"):
            check(build(native))
    for bad in ({"feature": "ON"}, {"publication": "pending"}):
        with expected_error(ValueError, match="並列承認互換"):
            check(build(graph_value=graph | {"floor": graph["floor"] | bad}))
    with expected_error(ValueError, match="監査原本"):
        check(build(graph_value=graph | {"floor": graph["floor"] | {"read_audit": 1}}))
    report = build()
    path = evidence / COMPATIBILITY_RECEIPTS[0]
    path.write_text("changed")
    with expected_error(ValueError, match="実測原本"):
        check(report)
    path.unlink()
    with expected_error(ValueError, match="不足"):
        check(report)

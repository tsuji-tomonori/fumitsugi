"""合成環境での実測と合成構成の封印を独立の既知位置から検査する。"""

import json
from copy import deepcopy
from hashlib import sha256

from packages.tools.testing.coverage_gate import SYNTHETIC_TOOL, SYNTHETIC_TOOL_RUNNER, verify_synthetic_tools


def test_synthetic_tool_coverage_guard(tmp_path, monkeypatch, expected_error):
    """架空の位置明細は検査器の単体期待値。実Motoの実測合格を表さない。"""
    source = {"sha": "a" * 40, "run": "1"}
    originals = (SYNTHETIC_TOOL, SYNTHETIC_TOOL + ".lock", SYNTHETIC_TOOL_RUNNER)
    for name in originals:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("def check(n):\n    if n:\n        return 1\n    return 2\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    results = tmp_path / "evidence"
    results.mkdir()
    receipts = ("synthetic-lifecycle.json", "synthetic-lifecycle-template.json")
    for name in receipts:
        (results / name).write_text(json.dumps({"fixture": name}))
    invoked = []

    def independent_verify(report, template, identity, attempt):
        invoked.append((report, json.loads(template.read_text()), identity, attempt))
        if report != {"fixture": receipts[0]} or identity != source or attempt != 1:
            raise ValueError("合成実測の意味が一致しません")

    monkeypatch.setattr("packages.tools.testing.synthetic_lifecycle.verify", independent_verify)
    record = {
        "source": source,
        "attempt": 1,
        "sources": {name: sha256((tmp_path / name).read_bytes()).hexdigest() for name in originals},
        "receipts": {name: sha256((results / name).read_bytes()).hexdigest() for name in receipts},
        "coverage": {
            "meta": {"branch_coverage": True},
            "files": {
                SYNTHETIC_TOOL: {
                    "summary": {"covered_lines": 4, "num_statements": 4, "covered_branches": 2, "num_branches": 2},
                    "executed_lines": [1, 2, 3, 4],
                    "missing_lines": [],
                    "excluded_lines": [],
                    "executed_branches": [[2, 3], [2, 4]],
                    "missing_branches": [],
                }
            },
        },
    }

    def verify(value):
        return verify_synthetic_tools(tmp_path, results, value, source, 1)

    assert verify(record) == {SYNTHETIC_TOOL: {"line": (4, 4), "branch": (2, 2)}}
    assert invoked == [({"fixture": receipts[0]}, {"fixture": receipts[1]}, source, 1)]
    for key, bad in (("source", source | {"run": "2"}), ("attempt", 2), ("sources", {}), ("receipts", {})):
        with expected_error(ValueError, match="一致しません"):
            verify(record | {key: bad})
    missing = deepcopy(record)
    missing["coverage"]["files"] = {}
    with expected_error(ValueError, match="欠落"):
        verify(missing)
    wrong = deepcopy(record)
    wrong["coverage"]["files"][SYNTHETIC_TOOL]["executed_lines"][0] = 100
    with expected_error(ValueError, match="分母"):
        verify(wrong)
    wrong = deepcopy(record)
    row = wrong["coverage"]["files"][SYNTHETIC_TOOL]
    row["missing_branches"].append(row["executed_branches"].pop())
    row["summary"]["covered_branches"] -= 1
    with expected_error(ValueError, match="下回っています"):
        verify(wrong)
    (results / receipts[0]).write_text('{"production":true}')
    with expected_error(ValueError, match="原本"):
        verify(record)
    # ハッシュを再記録しても、独立した既存の合成経路検査を通さない。
    changed = record | {"receipts": {name: sha256((results / name).read_bytes()).hexdigest() for name in receipts}}
    with expected_error(ValueError, match="意味が一致"):
        verify(changed)
    (results / receipts[0]).unlink()
    with expected_error(ValueError, match="不足"):
        verify(record)

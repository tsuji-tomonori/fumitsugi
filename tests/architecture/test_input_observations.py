"""画面入力の台帳を、実際に通った操作と検査に対応させる。"""

import json
import os
import subprocess
from copy import deepcopy

from packages.tools.ci import input_observations as inputs


def test_input_observations(tmp_path, expected_error):
    """入力台帳を通常・隔離の実行範囲と合格した全ケースに結び未接続・未到達・別版を拒否する。"""
    root = tmp_path
    ordinary = "tests/e2e/flows/inputs.cjs"
    native = inputs.NATIVE_SCRIPT
    case = "tests/test_inputs.py"
    marker = "assert.equal('項目','項目')"
    never = "assert.fail('未実行')"
    for name in (ordinary, native):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"""const assert=require("node:assert/strict");
const title='入力😀';
{marker};
function missed(){{ {never}; }}
""")
    (root / case).write_text('def test_inputs():\n    assert selected() == "入力"\n')
    inventory = {
        "entries": [
            {
                "screens": "入力と訂正",
                "sites": ["field"],
                "remaining": ["実機のIME"],
                "evidence": [
                    ordinary + "#" + marker,
                    native + "#" + marker,
                    case + "#selected()",
                    case + "#test_inputs",
                ],
            }
        ]
        * 2
    }

    def write(name, data):
        file = root / name
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(json.dumps(data, ensure_ascii=False))

    write(inputs.INVENTORY, inventory)
    directory = root / "measurements"
    for name in (ordinary, native):
        subprocess.run(["node", name], cwd=root, env=os.environ | {"NODE_V8_COVERAGE": str(directory)}, check=True)
    values = inputs.collected(directory, root, [ordinary])
    receipt = inputs.capture_native(directory, root)
    assert set(receipt["ranges"]) == {native}
    source = {"sha": "f" * 40}
    isolated = {"source": source, "scope": "isolated-synthetic-only", "input_attempt": 1, "input_ranges": receipt}
    hashed = inputs.digest((root / ordinary).read_bytes())
    page = {
        "source": source,
        "attempt": 1,
        "mode": "正式全工程",
        "files": {"portal": {ordinary: hashed}},
        "stage_samples": {"portal": values},
    }
    target = case + "::test_inputs"
    condition = {
        "status": "合格",
        "test": "test_inputs",
        "cases": [{"node": target + f"[{k}]", "result": "合格", "item": f"{k}.md"} for k in range(2)],
    }
    accepted = {"source": source, "attempt": 1, "conditions": {"QA-001": condition}}
    for name, item in [
        ("native-spreadsheet-browser", isolated),
        ("guide-node-ranges", page),
        ("condition-results", accepted),
    ]:
        write(name + ".json", item)
    inputs.write(root, root)
    data = inputs.load(root / "input-observations.json")
    observed = data["observations"]
    assert data["groups"] == inventory["entries"] and data["source"] == source
    assert len(observed) == 4 and observed[case + "#selected()"]["cases"] == ["0.md", "1.md"]
    assert observed[ordinary + "#" + marker]["status"] == inputs.ALL
    assert observed[native + "#" + marker]["stage"] == "native"
    assert "実機のIME" in (root / "input-observations.md").read_text()
    with expected_error(ValueError, match="実行元"):
        inputs.report(root, accepted, page, isolated | {"source": {"sha": "0" * 40}})
    with expected_error(ValueError, match="実行元"):
        inputs.report(root, accepted, page | {"attempt": 2}, isolated)
    with expected_error(ValueError, match="実行元"):
        inputs.report(root, accepted, page, isolated | {"input_attempt": 2})
    with expected_error(ValueError, match="実行元"):
        inputs.report(root, accepted, page, isolated | {"input_attempt": True})
    with expected_error(ValueError, match="計測元"):
        inputs.report(root, accepted, page | {"files": {"portal": {ordinary: "0" * 64}}}, isolated)
    for patch in ({"files": {}}, {"command": ["node", "other.cjs"]}, {"coverage_files": 0}):
        with expected_error(ValueError, match="計測元|記録元"):
            inputs.native_evidence(receipt | patch, root)
    with expected_error(ValueError, match="未接続"):
        inputs.report(root, accepted, page | {"stage_samples": {}}, isolated)
    corrupted = deepcopy(accepted)
    corrupted["conditions"]["QA-001"]["cases"][1]["result"] = "未実行"
    with expected_error(ValueError, match="受入結果"):
        inputs.report(root, corrupted, page, isolated)
    with expected_error(ValueError, match="未登録"):
        inputs.report(root, accepted | {"conditions": {}}, page, isolated)
    for refs, reason in (
        ([native + "#" + marker, case + "#unknown"], "観測根拠"),
        ([native + "#" + never], "実行していません"),
        ([native + "#" + marker, ordinary + "#" + never], "実行していません"),
        ([native + "#" + marker, ordinary + "#" + marker, case + "#test_unknown"], "観測根拠"),
    ):
        inventory["entries"][0]["evidence"] = refs
        write(inputs.INVENTORY, inventory)
        with expected_error(ValueError, match=reason):
            inputs.report(root, accepted, page, isolated)
    inventory["entries"].append({"screens": "未接続", "evidence": [case + "#selected()"]})
    inventory["entries"][0]["evidence"] = [native + "#" + marker]
    write(inputs.INVENTORY, inventory)
    with expected_error(ValueError, match="ブラウザー観測点"):
        inputs.report(root, accepted, page, isolated)


def test_input_inventory_reachable():
    """全ての通常入力検査が本来のブラウザー工程から一意に到達可能で表計算と混在しない。"""
    from pathlib import Path

    from packages.tools.ci.guide_stage_ranges import plan

    expected = plan(Path("."))
    native = inputs.native_sources(Path("."))
    catalog = inputs.load(inputs.INVENTORY)
    ordinary = {
        r.split("#", 1)[0] for item in catalog["entries"] for r in item["evidence"] if ".cjs#" in r
    } - native.keys()
    for name in ordinary:
        assert sum(name in files for files in expected["files"].values()) == 1, name
    assert "tests/e2e/flows/approval_preview_input115.cjs" in expected["files"]["portal"]
    assert inputs.NATIVE_SCRIPT in native and "tests/e2e/native_grid189.cjs" in native
    for field, script, markers in (
        ("grid-table-name", "native_review199", ("named-table-current-controls", "named-table-archive-readonly")),
        (
            "grid-merge-mode",
            "native_merge191",
            (
                "merge191-mode-change-invalidates",
                "merge191-merge-row-column-modes",
                "merge191-row-column-draft",
                "merge191-row-column-reopen",
            ),
        ),
        ("grid-pivot-named", "native_pivot197", ("pivot-source-reselect-no-write",)),
        ("grid-pivot-source-range", "native_sheets202", ("pivot-foreign-source-reselect-no-write",)),
    ):
        (entry,) = (row for row in catalog["entries"] if field in row["inputs"])
        assert {f"tests/e2e/{script}.cjs#[{marker}]" for marker in markers} <= set(entry["evidence"])

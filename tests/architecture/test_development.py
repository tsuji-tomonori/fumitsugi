"""適用する開発規則を検査の原本と双方向に照合する。"""

import json
from collections import Counter
from copy import deepcopy
from pathlib import Path

import yaml

from packages.tools.ci import development as dev
from packages.tools.ci.design_check import compare
from packages.tools.ci.registry import catalog
from packages.tools.testing.evidence import item_name


def test_development_registry(tmp_path, monkeypatch, expected_error):
    """開発者は比較元の全規則と採否を確認し、適用規則の削除や理由・担当の置換を検出できる。"""
    rows, refs = dev.declarations()
    rules = dev.validate(rows, refs)
    assert set(rules) == {f"DEV-{number:03}" for number in range(1, 63)}
    assert [row["id"] for row in refs] == [f"TS-{i:03}" for i in range(1, 171)]
    assert len({r["path"] for r in refs}) == len({r["blob"] for r in refs}) == 170
    assert {r["status"] for r in refs} == {"採用済", "適用候補", "非対象"}
    for replacement, reason in (
        (dict(id=rows[1]["id"]), "重複"),
        (dict(name=rows[1]["name"]), "重複"),
        (dict(threshold=" "), "根拠"),
        (dict(conditions=[]), "参照"),
        (dict(conditions=["QA-999"]), "参照"),
        (dict(conditions=["QA-040"]), "確認済み"),
        (dict(targets=[]), "確認済み"),
        (dict(exception=""), "根拠"),
    ):
        with expected_error(ValueError, match=reason):
            dev.validate([dict(rows[0], **replacement), *rows[1:]], refs)
    with expected_error(ValueError, match="欠番"):
        dev.validate([r for r in rows if r["id"] != "DEV-014"], refs)
    with expected_error(ValueError, match="既存"):
        dev.validate([dict(r, conditions=["QA-040"]) if r["id"] == "DEV-001" else r for r in rows], refs)
    for replacement in (dict(reason=""), dict(link="DEV-999"), dict(status="除外")):
        with expected_error(ValueError, match="判定根拠"):
            dev.validate(rows, [dict(refs[0], **replacement), *refs[1:]])
    with expected_error(ValueError, match="原本"):
        dev.validate(rows, refs[:-1])
    with expected_error(ValueError, match="原本"):
        dev.validate(rows, [dict(refs[0], status="非対象", link=""), *refs[1:]])
    monkeypatch.chdir(tmp_path)
    with expected_error(ValueError, match="未登録"):
        dev.declarations()
    for filename in [*dev.POLICIES, dev.COMPARISON]:
        Path(filename).parent.mkdir(parents=True, exist_ok=True)
        Path(filename).write_text("rule = []\n")
    with expected_error(ValueError, match="規則のない"):
        dev.declarations()


def test_development_scope(expected_error, monkeypatch):
    """検査担当者は必須工程・追跡ファイルをたどり、実行の迂回や理由のない抑止を拒否できる。"""
    rules = dev.validate(*dev.declarations())
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    steps = dev.assigned(rules, jobs)
    assert Counter(key for keys in steps.values() for key in keys) == Counter(rules.keys())
    rule = rules["DEV-001"]
    index = next(i for i, s in enumerate(jobs[rule["job"]]["steps"]) if s.get("name") == rule["step"])
    broken = deepcopy(jobs)
    broken[rule["job"]]["steps"].pop(index)
    with expected_error(ValueError, match="必須工程"):
        dev.assigned(rules, broken)
    broken = deepcopy(jobs)
    broken["test"]["needs"] = []
    with expected_error(ValueError, match="必須工程"):
        dev.assigned(rules, broken)
    for change in (
        {"if": "false"},
        {"continue-on-error": True},
        {"run": "# " + rule["command"]},
        {"run": rule["command"] + " || true"},
    ):
        broken = deepcopy(jobs)
        broken[rule["job"]]["steps"][index].update(change)
        with expected_error(ValueError, match="コマンド"):
            dev.assigned(rules, broken)
    paths = ["tests/test_demo.py"]
    with expected_error(ValueError, match="対象のない"):
        dev.targets(rules, paths)
    with expected_error(ValueError, match="適用規則"):
        dev.targets({}, paths)
    dev.suppression_checks("pytest.mark.skipif(False, reason='#152 移行中の確認')", paths[0])
    dev.suppression_checks("pytest.skip('#152 移行に伴う準備')", paths[0])
    dev.suppression_checks("x = 1  # noqa: F841  # 依存元の環境で実行", paths[0])
    for source in (
        "pytest.skip()",
        "from pytest import skip as later\nlater('未実装')",
        "pytest.mark.skipif(True,reason='#152')",
        "pytest.xfail(reason=why)",
        "pytest.importorskip('x')",
        "# noqa",
    ):
        with expected_error(ValueError, match="理由"):
            dev.suppression_checks(source, paths[0])
    monkeypatch.setattr(dev.subprocess, "check_output", lambda *a: b"pyproject.toml\0")
    with expected_error(ValueError, match="配置"):
        dev.inventory()


def test_development_evidence(tmp_path, monkeypatch, expected_error):
    """検査担当者は規則と全開発検査・到達位置を相互にたどり、欠測や再生成との差異を検出できる。"""
    paths, tests = dev.inventory()
    monkeypatch.setattr(dev, "inventory", lambda: (paths, tests))
    expected = {name: cid for goal in catalog().values() for cid, name in goal["conditions"].items() if name}
    graph = dict(source={"sha": "abcd", "run": 12}, attempt=2, forward={}, observations={})
    for test in tests:
        cid = expected[test.split("::")[-1]]
        node = test + "[正常例]"
        graph["forward"][cid] = {"test": [test], "case": [node]}
        graph["observations"][node] = {"item": "items/" + item_name(node), "checked": {"assertions": [24]}}
    a, b = tmp_path / "a", tmp_path / "b"
    dev.write(a, graph)
    dev.write(b, graph)
    compare(a, b)
    data = json.loads((a / "development-rules.json").read_text())
    assert set(paths) == data["files"].keys()
    assert "DEV-050" in data["files"]["packages/tools/ci/portal_shards.py"]
    assert {r["test"] for r in data["checks"].values()} >= {
        t for t in tests if t.startswith("tests/architecture/")
    }
    assert {k for row in data["checks"].values() for k in row["rules"]} == data["rules"].keys()
    assert data["checks"]["QA-558"]["cases"][0]["checks"] == {"assertions": [24]}
    details = (a / "development-rules.md").read_text()
    assert "TS-170" in details and "[QA-558](development-done.md#qa-558)" in details
    assert "| danger | revoke |" in details and "編集専用の操作　native_grid_ui.py" in details
    done = (b / "development-done.md").read_text()
    assert "[DEV-011](development-rules.md#dev-011)" in done and "試行 2" in done
    (a / "development-done.md").write_text("以前の出力")
    with expected_error(ValueError, match="差"):
        compare(a, b)
    rules = data["rules"]
    with expected_error(ValueError, match="開発検査"):
        dev.inspect_checks({}, tests, graph)
    with expected_error(ValueError, match="実在"):
        dev.inspect_checks(rules, {}, graph)
    for change in ({"test": ["別検査"]}, {"case": []}):
        invalid = deepcopy(graph)
        invalid["forward"]["QA-558"].update(change)
        with expected_error(ValueError, match="未実行"):
            dev.inspect_checks(rules, tests, invalid)
    for change in ({"checked": {"assertions": []}}, {"item": "other"}):
        invalid = deepcopy(graph)
        invalid["observations"][graph["forward"]["QA-558"]["case"][0]].update(change)
        with expected_error(ValueError, match="未観測"):
            dev.inspect_checks(rules, tests, invalid)

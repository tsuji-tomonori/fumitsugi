"""受入結果とは独立の有限分母と検査式の検証。"""

import json
from copy import deepcopy
from dataclasses import replace
from itertools import product

from packages.tools.ci import decision_examples as examples
from packages.tools.ci import decision_report as report
from packages.tools.ci import decision_space as space


def test_decision_space(expected_error):
    """設計者は承認・取消・所属・版の有限領域で許可と拒否の証人、矛盾、未分類、空虚な規則を区別できる。"""
    model = space.check()
    totals = {"publish": 90, "grant": 180, "revoke": 60, "read": 540, "revise": 30, "retire": 18, "sheet": 12}
    assert {name: table["denominator"] for name, table in model["tables"].items()} == totals
    for name, table in model["tables"].items():
        assert len(table["witnesses"]) == len(space.RULES[name])
        assert set(row["status"] == 200 for row in table["decisions"]) == {True, False}
        axes = space.BOUNDS[name]
        assert [tuple(row["input"].values()) for row in table["decisions"]] == list(product(*axes.values()))
        assert not table["defects"]
        for row in table["decisions"]:
            assert examples.outcome(name, row["input"]) == row["status"]
    assert model["paths"]["revoked"] == ["publish", "request", "grant", "revoke"]
    with expected_error(ValueError, match="遷移削除"):
        space.check(edges=space.TRANSITIONS[:-1])
    with expected_error(ValueError, match="対象操作"):
        space.check({"grant": space.RULES["grant"]})
    rules = space.RULES["read"]
    first = rules[0]
    for defect, altered in (
        ("矛盾", (*rules, replace(first, name="外部", status=200))),
        ("重複", (*rules, replace(first, name="外部"))),
        ("重複名", (*rules, first)),
        ("別所属への許可", (replace(first, status=200), *rules[1:])),
        ("前提が常に偽", (*rules, space.rule("空", 1, 200, role="none"))),
        ("到達不能", (*rules, space.rule("失効済み", 8, 403, role="outside", state="revoked"))),
        ("未分類", rules[:-1]),
        ("未決", (*rules[:-1], replace(rules[-1], status=0))),
        ("許可・拒否の証人不足", tuple(replace(r, status=404) for r in rules)),
    ):
        result = space.analyze("read", altered)
        assert defect in {row["class"] for row in result["defects"]}
        with expected_error(ValueError, match="有限入力"):
            space.check(rules=space.RULES | {"read": altered})
    conflict = space.analyze("read", (*rules, replace(first, name="別所属", status=200)))["defects"][0]
    assert conflict["input"] == {
        "role": "outside",
        "state": "pending",
        "epoch": -1,
        "release": "current",
        "revision": -1,
    }
    assert conflict["claims"] == ["ACCESS-014", "ACCESS-030", "ACCESS-031"]
    assert conflict["example"] and conflict["operation"] == "read"
    relation = space.analyze("read", (*rules, space.rule("一部", 7, 404, role="outside", revision=0)))
    assert any(r["class"] == "含意候補" and r["from"] == "一部" for r in relation["relations"])


def synthetic_run():
    suite = f"{report.TEST}::test_business_decisions"
    expressions = report.verify_expressions(report.TEST.read_text(), report.EXAMPLES.read_text())
    claims = {cid: {} for values in examples.CLAIMS.values() for cid in values}
    observations = {}
    for name in space.BOUNDS:
        cases = []
        for point in space.domain(name):
            result = examples.expected(name, point)
            cases.append([point, result["status"], result])
        observations[f"{suite}[{name}]"] = {
            "item": "items/sample.md",
            "checked": {"assertions": list(expressions.values())},
            "decision_cases": [json.dumps([name, cases], ensure_ascii=False)],
        }
    claims[report.CLAIM] = {"cases": list(observations), "test": suite}
    return {
        "source": {"sha": "a" * 40, "run": "3"},
        "attempt": 2,
        "inventory": {"claims": claims},
        "observations": observations,
    }


def test_decision_examples(tmp_path, expected_error):
    """検証者は共通の誤りと片側だけの誤りを判別し、実測の転記・副作用確認の削除・常成功への置換を拒否できる。"""
    point = {"role": "approver", "sequence": 0, "revision": 0, "route": "current"}
    valid = examples.expected("publish", point)
    assert valid["pending"] == ["r5"] and valid["writes"]["outbox"] == 1
    failed = examples.expected("publish", point | {"sequence": -1})
    assert failed["writes"] == {} and failed["pending"] == []
    assert examples.difference("publish", point, valid, 200, valid) is None
    for label, status, actual in (
        ("モデルのみ", 409, valid),
        ("実装のみ", 200, failed),
        ("両方", 409, failed),
        ("実装のみ", 200, valid | {"pending": []}),
    ):
        row = examples.difference("publish", point, valid, status, actual)
        assert row["source"] == label
        assert row["input"] == point and row["operation"] == "publish" and "PUB-001" in row["claims"]
        assert row["assertion"] and row["expected"] == valid and row["actual"] == actual
    with expected_error(ValueError, match="期待値"):
        examples.difference("publish", point, failed, 409, failed)
    test, reference = report.TEST.read_text(), report.EXAMPLES.read_text()
    with expected_error(ValueError, match="導出"):
        report.verify_expressions(test, "from packages.backend.src import wiki\n" + reference)
    for start, replacement in (
        ("expected = examples.expected(operation, point)", "expected = actual"),
        ("expected = examples.expected(operation, point)", "expected = space.analyze(operation, ())"),
        ("assert not mismatch, mismatch", "return"),
        ('assert actual["writes"] == expected["writes"]', "assert True"),
        ('assert actual["pending"] == expected["pending"]', "pass"),
        ("execute(wiki, operation, point)\n    except", "Mock(return_value=True)\n    except"),
    ):
        assert start in test
        with expected_error(ValueError):
            report.verify_expressions(test.replace(start, replacement), reference)
    graph = synthetic_run()
    report.write(tmp_path, graph)
    model = json.loads((tmp_path / "decision-space.json").read_text())
    assert model["source"] == graph["source"] and model["attempt"] == 2
    assert sum(v["verified"] for v in model["tables"].values()) == 930
    assert "930 件" in (tmp_path / "decision-space.md").read_text()
    assert model["tables"]["publish"]["case"].endswith("[publish]")
    key = next(iter(graph["observations"]))
    invalid = deepcopy(graph)
    del invalid["observations"][key]
    with expected_error(ValueError, match="分母"):
        report.write(tmp_path, invalid)
    invalid = deepcopy(graph)
    invalid["observations"][key]["checked"]["assertions"] = []
    with expected_error(ValueError, match="検査位置"):
        report.write(tmp_path, invalid)
    for index, value, message in ((0, {}, "入力"), (1, 200, "入力"), (2, valid, "差分")):
        invalid = deepcopy(graph)
        event = invalid["observations"][key]
        name, rows = json.loads(event["decision_cases"][0])
        rows[0][index] = value
        event["decision_cases"] = [json.dumps([name, rows])]
        with expected_error(ValueError, match=message):
            report.write(tmp_path, invalid)

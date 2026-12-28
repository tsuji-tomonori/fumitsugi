"""競合の同期点と物理版の検査器を試す。"""

import json
from copy import deepcopy

from packages.tools.ci import conflict_schedule as model


def record(name, reverse):
    observed = model.outcome(name, reverse)
    sql = [["A", "BEGIN"]]
    for session, phase in observed["events"]:
        if phase in model.SYNC.values():
            verb = next(k for k, v in model.SYNC.items() if v == phase)
            sql.append([session, verb])
            if verb == "SELECT":
                sql.append([session, verb])
    return observed | {"sql": sql}


def test_schedule_integrity(tmp_path, expected_error):
    """検証担当者は古い判定による許可、競合成功、二重履歴、同期点の欠測、過剰再送と応答消失の誤分類を拒否する。"""
    assert model.PAIRS.keys() == {"admin", "move", "epoch", "publish", "grant", "search", "quote", "worker"}
    assert model.outcome("admin", False)["admins"] == ["operator"]
    assert model.outcome("admin", True)["admins"] == ["other"]
    assert model.outcome("move", True)["parent"] is None
    assert model.outcome("epoch", False)["status"] == "承認待ち"
    assert model.outcome("grant", True)["generation"] == 5
    assert model.outcome("publish", True)["audit"] == ["公開", "承認"]
    assert model.outcome("worker", True)["notifications"] == [["index", "r5"], ["notice", "r5"]]
    for invalid, reverse in [("unknown", False), ("lost-grant", True), ("admin", 1)]:
        with expected_error(ValueError, match="未登録"):
            model.validate(invalid, reverse, {})
    for name, reverse, field, value in (
        ("admin", False, "admins", []),
        ("quote", True, "hits", [["doc", "r5"]]),
        ("search", False, "latest", [["doc", "r5"]]),
        ("move", True, "parent", "destination"),
        ("epoch", False, "status", "承認済み"),
        ("publish", False, "versions", {"doc": [[1, 3]]}),
        ("grant", False, "audit", ["閲覧承認", "閲覧承認"]),
        ("worker", True, "duplicate", True),
        ("lost-publish", False, "unchanged", False),
        ("grant", False, "connections", 1),
    ):
        with expected_error(ValueError, match="確定行"):
            model.validate(name, reverse, record(name, reverse) | {field: value})
    target = record("grant", True)
    for event in target["events"]:
        with expected_error(ValueError, match="順序"):
            model.validate("grant", True, target | {"events": [e for e in target["events"] if e != event]})
    for before, after in (("busy-snapshot", "reply"), ("reject-409", "reply"), ("reply", "lost")):
        rows = [[actor, after if step == before else step] for actor, step in target["events"]]
        with expected_error(ValueError, match="順序"):
            model.validate("grant", True, target | {"events": rows})
    with expected_error(ValueError, match="順序"):
        model.validate("grant", True, target | {"events": target["events"] + [["retry", "read"]]})
    with expected_error(ValueError, match="実測"):
        model.validate("grant", True, target | {"sql": target["sql"][:-1]})
    with expected_error(ValueError, match="未登録"):
        model.validate("grant", True, target | {"sql": [["retry", "DROP"]]})
    events = {}
    for name in model.PAIRS:
        for order in range(2):
            events[f"{model.NODE}[{name}-{order}]"] = {
                "item": "item.md",
                "conflict_case": [json.dumps(record(name, bool(order)))],
            }
    for kind in ("publish", "grant"):
        events[f"{model.LOSS}[{kind}]"] = {
            "item": "item.md",
            "conflict_case": [json.dumps(record("lost-" + kind, False))],
        }
    boundary = {
        "sqlstate": "40001",
        "status": 409,
        "retry_limit": 1,
        "simulated_deliveries": 2,
        "external_atomic": False,
    }
    events[model.BOUNDARY] = {"conflict_case": [], "external_boundary": [json.dumps(boundary)]}
    graph = {"source": {"sha": "a" * 40, "run": "5"}, "attempt": 3, "observations": events}
    model.write(tmp_path, graph)
    report = json.loads((tmp_path / "conflicts.json").read_text())
    assert len(report["cases"]) == 18 and report["attempt"] == 3
    assert report["source"] == graph["source"] and report["boundary"] == boundary
    assert "実DSQLの計測を含めない" in (tmp_path / "conflicts.md").read_text()
    invalid = deepcopy(graph)
    del invalid["observations"][f"{model.LOSS}[publish]"]
    with expected_error(ValueError, match="過不足"):
        model.write(tmp_path, invalid)
    events[model.BOUNDARY]["external_boundary"] = [json.dumps(boundary | {"external_atomic": True})]
    with expected_error(ValueError, match="模擬"):
        model.write(tmp_path, graph)

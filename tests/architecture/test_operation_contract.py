"""返却先と保存先を異なる入口・行に差し替える欠陥の検査。"""

import json
from copy import deepcopy
from types import SimpleNamespace

from packages.tools.ci import operation_report as report
from packages.tools.ci.obligation_scope import HANDLERS, WORK, digest
from packages.tools.testing import operation_contract as contract
from packages.tools.testing import record_fields as fields


def test_record_fields(expected_error):
    """検証者はIDと版の所属、必須項目と型、NULL、参照先、削除済み添付枠への書き戻しを検査できる。"""
    doc = dict(id="d", project="g", sequence=2, published="r", draft=None, owner="a", steps=[], viewers=[])
    records = {
        ("group", "g"): (1, {"id": "g"}),
        ("rev", "r"): (2, {"id": "r", "document": "d"}),
        ("doc", "d"): (1, doc),
    }
    fields.validate("doc", "d", doc, records)
    fields.validate("notice", "r", {"id": "r", "document": "d"}, records)
    for change in (
        {"sequence": True},
        {"sequence": None},
        {"id": "e"},
        {"private": True},
        {"published": "missing"},
        {"project": "foreign"},
    ):
        with expected_error(ValueError):
            fields.validate("doc", "d", doc | change, records)
    with expected_error(ValueError, match="必須"):
        fields.validate("doc", "d", {"id": "d"}, records)
    with expected_error(ValueError, match="別文書"):
        fields.validate("doc", "d", doc, records | {("rev", "r"): (1, {"id": "r", "document": "e"})})
    with expected_error(ValueError, match="非同期"):
        fields.validate("notice", "missing", {"id": "missing", "document": "d"}, records)
    parent = {("personal-draft", "slot"): (1, {"attachment_slots": []})}
    payload = {"id": "slot/0", "data": "", "name": "test"}
    fields.validate("personal-draft-file", "slot/0", {"id": "slot/0"}, parent)
    with expected_error(ValueError, match="許可"):
        fields.validate("personal-draft-file", "slot/0", payload, parent)
    parent["personal-draft", "slot"][1]["attachment_slots"].append("slot/0")
    fields.validate("personal-draft-file", "slot/0", payload, parent)
    old = {("doc", "d"): (1, doc | {"sequence": 1}), ("notice", "r"): (1, {})}
    assert fields.modified(old, records, set(old)) == {"doc": [["sequence"]]}
    assert fields.modified(records, records, {("doc", "d")}) == {"doc": [[]]}
    result = fields.projection([{"document": "d", "id": "r"}], {"d": "作成", "r": "公開"})
    assert result[1] == {"$[].document 作成": 1, "$[].id 公開": 1}
    assert fields.projection([{"document": "other", "id": "old"}], {"other": "別組織", "old": "旧版"}) != result
    assert fields.projection([{"document": "d", "id": "r"}] * 2, {"d": "作成", "r": "公開"}) != result


def test_operation_contract(tmp_path, monkeypatch, expected_error):
    """検証者は実SQLiteの読取列と保存内容、返却の過剰や欠落、別経路の代用、禁止された同値更新を検出できる。"""
    from packages.database.src.store import transaction
    from packages.tools.testing.storage_trace import checked

    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    checker = contract.Contract()
    observer = SimpleNamespace(active=False)
    checker.install(monkeypatch, observer)
    row = {"id": "owner", "name": "利用者", "display_name": "利用者"}
    with transaction(True) as db:
        db.put("profile", row)
        assert not checker.statements
        observer.active = True
        assert db.get("governance", "administrators") is None
    data = {"admin": True, "auditor": False, "subject": "owner"}
    receipt = {"route": ["GET", "/api/me", 200], "changed": 0, "commit": True, "mutations": {}}
    raw = checker.statements.copy()
    checker.verify("me", {}, {}, data, receipt)
    assert checker.receipts == {"me": digest(checker.cases["me"])}
    with expected_error(ValueError, match="重複"):
        checker.verify("me", {}, {}, data, receipt)
    with expected_error(ValueError, match="未観測"):
        checker.result()
    checker.cases = {"me": checker.cases["me"]}
    assert checker.result().keys() == {"me"}
    for change, reply in (
        ({}, data | {"internal": True}),
        ({}, {}),
        ({"route": ["GET", "/api/groups", 200]}, data),
        ({"mutations": {"UPDATE governance": 1}}, data),
    ):
        checker.receipts.clear()
        checker.statements = raw.copy()
        with expected_error(ValueError, match="不一致"):
            checker.verify("me", {}, {}, reply, receipt | change)
    before = {("profile", "owner"): (1, row)}
    with transaction(True) as db:
        assert db.get("profile", "owner") == row
        db.put("profile", row)
        cursor = db.sql("SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id", ("profile",))
        assert [tuple(r[:2]) for r in cursor.fetchall()] == [("owner", 2)]
    result = contract.replay("profile", checker.statements, before, {"owner": "利用者"}, {})
    assert result["selected"] == {"profile/利用者": 2}
    for columns, rows in ((["payload"], cursor.rows), (cursor.columns, []), (cursor.columns, cursor.rows * 2)):
        with expected_error(ValueError, match="読取"):
            contract.compare_read("profile", cursor, rows, columns, {})
    with expected_error(ValueError, match="準備"):
        contract.compare_read("profile", cursor, cursor.rows, cursor.columns, {})
    event = ("UPDATE", "profile", "owner")
    with expected_error(ValueError, match="許可した更新行"):
        checked([event], [("BEGIN", None, None), event, ("COMMIT", None, None)], before, before, set())
    origins = {"r": "native-old", "d": "graph-doc", "old": "native-graph-new", "other": "other-doc"}
    audit = {"kind": "公開", "document": "d", "revision": "r", "id": "e"}
    access = SimpleNamespace(columns=["payload"], rows=[(json.dumps(audit),)])
    assert contract.compare_read("archive-old", access, access.rows, access.columns, origins) == ["公開照合"]
    assert contract.compare_read("audit", access, access.rows, access.columns, {"e": "工程"}) == ["工程"]
    with expected_error(ValueError, match="監査読取"):
        contract.compare_read("archive-current", access, [("invalid",)], access.columns, origins)
    for patch in ({"document": "other"}, {"revision": "old"}, {"kind": "閲覧"}):
        access.rows = [(json.dumps(audit | patch),)]
        with expected_error(ValueError, match="対象版"):
            contract.compare_read("archive-old", access, access.rows, access.columns, origins)
    with expected_error(ValueError, match="工程"):
        contract.inventory({"cases": {}}, {})


def test_operation_report(tmp_path, expected_error):
    """受入担当者はHTTP・キュー・再送と全配備入口に必須・許可・禁止を割り当て、欠測や余分な読書きを区別できる。"""
    from packages.backend.src.api import app
    from packages.tools.testing.storage_inventory import INVARIANTS

    checker = contract.Contract()
    cases = checker.cases
    routes = {method + " " + route.path_format for route in app.routes for method in route.methods}
    node = "tests/test_storage.py::test_storage_route_journey"
    entry_sql = [[name, *operation.split()] for name, ops in report.STACK.items() for operation in ops]
    statements = {label: digest(row) for label, row in cases.items()}
    graph = {
        "inventory": {
            "routes": dict.fromkeys(routes),
            "kinds": INVARIANTS,
            "handlers": {name: {"condition": cid} for name, cid in (HANDLERS | WORK).items()},
            "claims": {"QA-114": {"cases": [node]}},
        },
        "observations": {node: {"operation_contract": [json.dumps(statements)], "entry_sql": entry_sql}},
        "reverse": {
            "executed_handler": {
                name: [cid] for name, cid in (HANDLERS | WORK).items() if name != "handler.handler"
            }
        },
        "source": {"sha": "b" * 40, "run": "3"},
        "attempt": 4,
    }
    report.write(tmp_path, graph, {"line": [10, 10, 90]})
    output = json.loads((tmp_path / "operation-contract.json").read_text())
    assert output["routes"].keys() == routes | {"WORKER cleanup", "WORKER consume"}
    assert output["handlers"].keys() == HANDLERS.keys() | WORK.keys()
    assert output["handlers"]["packages.backend.src.outbox.dispatch"]["allowed"] == []
    assert output["routes"]["GET /api/me"]["required"] == ["SELECT governance"]
    assert "UPDATE outbox" in output["routes"]["GET /api/me"]["optional"]
    assert "UPDATE governance" in output["routes"]["GET /api/me"]["prohibited"]
    assert "DELETE outbox" in output["routes"]["WORKER consume"]["optional"]
    assert output["routes"]["GET /api/documents/{key}"]["rejections"]
    assert "実DSQL" in (tmp_path / "operation-contract.md").read_text()
    for part in ("kinds", "routes", "handlers"):
        invalid = deepcopy(graph)
        invalid["inventory"][part].pop(next(iter(invalid["inventory"][part])))
        with expected_error(ValueError):
            report.write(tmp_path, invalid, {})
    for extra in (["dispatch", "UPDATE", "governance"], ["consume", "SELECT", "access"]):
        invalid = deepcopy(graph)
        invalid["observations"][node]["entry_sql"].append(extra)
        with expected_error(ValueError, match="禁止"):
            report.handlers(invalid)
    invalid = deepcopy(graph)
    invalid["observations"][node]["entry_sql"].append(["api", "SELECT", "group"])
    assert report.handlers(invalid) == report.handlers(graph)
    for bad in ([], ["{}"], [json.dumps(statements | {"me": statements["groups"]})]):
        invalid = deepcopy(graph)
        invalid["observations"][node]["operation_contract"] = bad
        with expected_error(ValueError, match="実測"):
            report.matrix(invalid, cases)
    for edit in ({"mutations": {"INSERT other": 1}}, {"route": ["GET", "/api/metadata", 403], "commit": False}):
        invalid = deepcopy(cases)
        invalid["metadata"]["write"].update(edit)
        graph["observations"][node]["operation_contract"] = [
            json.dumps({k: digest(v) for k, v in invalid.items()})
        ]
        with expected_error(ValueError, match="未登録|未観測"):
            report.matrix(graph, invalid)

"""#96 の独立した判定表を、各ケース専用の実DBとHTTPで再生する。"""

import json
import sqlite3
from pathlib import Path

from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.database.src.store import transaction
from packages.tools.testing.operations_policy96 import ACTORS, OPERATIONS, expected_cases, expected_status

TRACE = "00000000-0000-0000-0000-000000000096"
STAMP = "2026-12-01T00:00:00+00:00"
MOVE = {"action": "移管", "target": "team", "parent": "destination"}
EDIT = {
    "kind": "プロジェクト",
    "parent": "parent",
    "name": "変更後",
    "leaders": ["leader", "author"],
    "members": ["member"],
    "expected": 1,
}


def _seed():
    def group(key, kind, parent, leaders, members):
        return {
            "id": key,
            "name": key,
            "kind": kind,
            "parent": parent,
            "leaders": leaders,
            "members": members,
            "verified": leaders + members,
            "viewers": [],
            "steps": [],
            "access_steps": [],
            "generation": 1,
        }

    with transaction(write=True) as db:
        db.put(
            "governance",
            {
                "id": "administrators",
                "roles": {
                    "admin": True,
                    "assigned": True,
                    "stale-admin": False,
                    "disabled-admin": False,
                },
                "disabled": ["disabled-admin"],
                "generation": 1,
            },
        )
        db.put("group", group("parent", "部署", None, ["parent-auditor"], []))
        db.put("group", group("destination", "部署", None, ["outsider"], []))
        db.put("group", group("team", "プロジェクト", "parent", ["leader", "author"], ["member"]))
        db.put(
            "doc",
            {
                "id": "doc",
                "project": "team",
                "owner": "author",
                "draft": None,
                "published": "rev",
                "sequence": 1,
                "access_epoch": 0,
                "viewers": [],
                "steps": [],
                "access_steps": [],
            },
        )
        db.put(
            "audit",
            {
                "id": "event",
                "document": "doc",
                "actor": "reporter",
                "revision": "rev",
                "trace": TRACE,
                "kind": "閲覧",
                "time": STAMP,
            },
        )
        db.put(
            "inquiry",
            {
                "id": "ticket",
                "reporter": "reporter",
                "assignee": "assigned",
                "generation": 1,
                "time": STAMP,
                "trace": TRACE,
                "status": "対応中",
                "answer": "限定情報",
                "history": [{"actor": "reporter", "operation": "受付", "time": STAMP}],
            },
        )
        db.put(
            "rule",
            {
                "id": "rule",
                "project": "team",
                "title": "規程",
                "checks": ["確認"],
                "author": "author",
                "approved_by": None,
            },
        )


def _snapshot(path):
    # Storeの取得・認可実装によらず物理SQLiteのコミット済み行を直接読む。
    conn = sqlite3.connect(path)
    try:
        return {
            (kind, key): (version, json.loads(payload))
            for kind, key, version, payload in conn.execute("SELECT kind,id,version,payload FROM entries")
        }
    finally:
        conn.close()


def _login(actor):
    token_admin, _, auditor, *_ = ACTORS[actor]
    identity = (actor, auditor, token_admin)
    calls = []

    def actual_principal():
        calls.append(identity)
        return identity

    app.dependency_overrides[principal] = actual_principal
    return identity, calls


def _facts(before, identity, authenticated, receipt_owner, receipt):
    # 値の抽出元は実HTTPと同じコミット済みSQLite。Wikiの認可関数や固定ACTORSから再計算しない。
    actor, auditor, token_admin = identity
    governance = before["governance", "administrators"][1]
    doc = before["doc", "doc"][1]
    group = before["group", doc["project"]][1]
    scope = set(group["leaders"] + group["members"])
    verified = set()
    ancestors = set()
    parent = group["parent"]
    while parent:
        assert parent not in ancestors
        ancestors.add(parent)
        layer = before["group", parent][1]
        scope.update(layer["leaders"] + layer["members"])
        verified.update(set(layer["leaders"]) & set(layer["verified"]))
        parent = layer["parent"]
    ticket = before["inquiry", "ticket"][1]
    rule = before["rule", "rule"][1]
    return {
        "tokenAdmin": token_admin,
        "auditor": auditor,
        "authObserved": authenticated,
        "currentAdmin": governance["roles"].get(actor, token_admin),
        "disabled": actor in governance["disabled"],
        "projectLeaders": sorted(group["leaders"]),
        "projectMembers": sorted(set(group["leaders"] + group["members"])),
        "verifiedParentManagers": sorted(verified),
        "organizationScope": sorted(scope),
        "receiptOwner": receipt_owner,
        "receiptId": receipt or None,
        "reporter": ticket["reporter"],
        "assignee": ticket["assignee"],
        "inProgress": ticket["status"] == "対応中",
        "ruleAuthor": rule["author"],
        "approved": rule["approved_by"] is not None,
    }


def _request(client, op, receipt):
    if op == "policy_read":
        return client.get("/api/approval-policy")
    if op == "policy_write":
        return client.put("/api/approval-policy", json={"steps": ["admin"], "expected": 0})
    if op == "metadata_write":
        return client.put("/api/metadata/region", json={"label": "地域", "visibility": "全員", "expected": 0})
    if op == "group_edit":
        return client.put("/api/groups/team", json=EDIT)
    if op == "roster":
        return client.get("/api/groups/team/members")
    if op == "move_preview":
        return client.post("/api/organization-changes/preview", json=MOVE)
    if op == "move_commit":
        return client.post("/api/organization-changes", json={"change": MOVE, "receipt": receipt})
    if op == "organization_audit":
        return client.get(f"/api/activity/{TRACE}?scope=organization")
    if op == "audit_export":
        return client.post("/api/audit-export", params={"trace": TRACE})
    if op == "inbox":
        return client.get("/api/inquiries")
    if op == "private_answer":
        return client.get("/api/inquiry-threads")
    if op == "answer":
        return client.post(
            "/api/inquiry-threads/ticket", json={"expected": 1, "action": "回答", "answer": "回答96"}
        )
    if op == "rule_approve":
        return client.post("/api/rules/rule/approve")
    assert op == "unknown"
    return client.get("/api/unknown-operation96")


def _observed(op, response):
    if response.status_code != 200:
        return False
    body = response.json()
    if op == "audit_export":
        return any(row["trace"] == TRACE for row in body)
    if op == "private_answer":
        for row in body:
            assert row["id"] == "ticket"
            if row["answer"] is not None or row["history"]:
                assert row["answer"] == "限定情報" and row["history"]
                return True
        return False
    return True


def _verify_rows(op, actor, allowed, before, after, status):
    # 認可拒否時の業務更新ゼロ。監査出力の空結果だけは監査操作記録の追記を許す。
    changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
    if op == "audit_export" and status == 200:
        assert len(changed) == 1
        key = next(iter(changed))
        assert key[0] == "audit-export" and key not in before
        assert after[key][1]["count"] == int(allowed) and after[key][1]["actor"] == actor
    elif not allowed or op in {
        "policy_read",
        "roster",
        "move_preview",
        "organization_audit",
        "inbox",
        "private_answer",
    }:
        assert not changed
    elif op == "policy_write":
        assert changed == {("policy", "workflow")}
        assert after["policy", "workflow"][1] == {
            "id": "workflow",
            "steps": ["admin"],
            "access_steps": [],
            "auto_values": [],
            "generation": 1,
        }
    elif op == "metadata_write":
        assert changed == {("field", "region")}
        assert after["field", "region"][1] == {
            "id": "region",
            "label": "地域",
            "visibility": "全員",
            "generation": 1,
        }
    elif op == "group_edit":
        assert changed == {("group", "team")}
        assert after["group", "team"][1]["name"] == "変更後"
        assert after["group", "team"][1]["generation"] == 2
        assert after["group", "team"][1]["parent"] == "parent"
    elif op == "move_commit":
        assert {key[0] for key in changed} == {"governance", "group", "doc", "org-audit"}
        assert after["group", "team"][1]["parent"] == "destination"
        assert after["group", "team"][1]["generation"] == 2
        assert after["doc", "doc"][1]["sequence"] == 2 and after["doc", "doc"][1]["access_epoch"] == 1
        other = changed - {("group", "team"), ("doc", "doc")}
        for key in other:
            if key[0] == "org-audit":
                assert after[key][1]["actor"] == actor and after[key][1]["command"] == MOVE
            else:
                assert after[key][1] == before[key][1]
    elif op == "answer":
        assert changed == {("inquiry", "ticket"), ("inquiry-audit", "ticket/2"), ("inquiry-notice", "ticket")}
        ticket = after["inquiry", "ticket"][1]
        assert (ticket["status"], ticket["generation"], ticket["answer"]) == ("回答済み", 2, "回答96")
        assert after["inquiry-notice", "ticket"][1]["recipient"] == "reporter"
        assert after["inquiry-audit", "ticket/2"][1]["actor"] == actor
    elif op == "rule_approve":
        assert changed == {("rule", "rule"), ("group", "team")}
        assert after["rule", "rule"][1] == {**before["rule", "rule"][1], "approved_by": actor}
        assert after["group", "team"][1] == before["group", "team"][1]
    else:
        raise AssertionError(op)
    return [list(key) for key in sorted(changed)]


def replay(root: Path, monkeypatch):
    rows = []
    previous = app.dependency_overrides[principal]
    try:
        with monkeypatch.context() as env, TestClient(app) as session:
            for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "INVITE_FUNCTION"):
                env.delenv(name, raising=False)
            for (actor, operation), expected in expected_cases().items():
                path = root / f"96-{actor}-{operation}.sqlite"
                env.setenv("WIKI_DB", str(path))
                _seed()
                receipt = ""
                receipt_owner = None
                if operation == "move_commit":
                    issuer_identity, issuer_calls = _login("admin")
                    reply = _request(session, "move_preview", "")
                    assert reply.status_code == 200
                    receipt = reply.json()["receipt"]
                    assert issuer_calls == [issuer_identity]
                    receipt_owner = issuer_calls[0][0]
                identity, principal_calls = _login(actor)
                before = _snapshot(path)
                response = _request(session, operation, receipt)
                assert principal_calls == ([] if operation == "unknown" else [identity])
                facts = _facts(
                    before,
                    principal_calls[0] if principal_calls else identity,
                    bool(principal_calls),
                    receipt_owner,
                    receipt,
                )
                assert response.status_code == expected_status(actor, operation), (actor, operation, response.text)
                observed = _observed(operation, response)
                if operation == "private_answer" and response.status_code == 200 and not expected:
                    assert (
                        response.json() == []
                        if actor != "admin"
                        else (
                            len(response.json()) == 1
                            and response.json()[0]["answer"] is None
                            and response.json()[0]["history"] == []
                        )
                    )
                assert observed == expected, (actor, operation, response.status_code, response.text)
                after = _snapshot(path)
                changed = _verify_rows(operation, actor, expected, before, after, response.status_code)
                delta = [
                    [kind, key, before[kind, key][0] if (kind, key) in before else None, after[kind, key][0]]
                    for kind, key in changed
                ]
                rows.append(
                    {
                        "actor": actor,
                        "operation": operation,
                        "expected": expected,
                        "allowed": observed,
                        "status": response.status_code,
                        "changed": changed,
                        "delta": delta,
                        "facts": facts,
                        "screen": OPERATIONS[operation][0],
                        "route": OPERATIONS[operation][1],
                        "condition": OPERATIONS[operation][2],
                    }
                )
    finally:
        app.dependency_overrides[principal] = previous
    return rows


def synthetic_receipt(actor, operation):
    """証跡受領器の単体fixture。実DBの観測を代用しない。"""
    from packages.tools.testing.operations_policy96 import expected_delta

    token, current, auditor, disabled, *_ = ACTORS[actor]
    allowed = expected_cases()[actor, operation]
    status = expected_status(actor, operation)
    screen, route, condition, _ = OPERATIONS[operation]
    facts = {
        "tokenAdmin": token,
        "auditor": auditor,
        "authObserved": operation != "unknown",
        "currentAdmin": current,
        "disabled": disabled,
        "projectLeaders": ["author", "leader"],
        "projectMembers": ["author", "leader", "member"],
        "verifiedParentManagers": ["parent-auditor"],
        "organizationScope": ["author", "leader", "member", "parent-auditor"],
        "receiptOwner": "admin" if operation == "move_commit" else None,
        "receiptId": "b" * 64 if operation == "move_commit" else None,
        "reporter": "reporter",
        "assignee": "assigned",
        "inProgress": True,
        "ruleAuthor": "author",
        "approved": False,
    }
    seed = [["audit-export", "a" * 32, None, 1]] if operation == "audit_export" and status == 200 else []
    delta = [list(item) for item in expected_delta(actor, operation, facts, seed)]
    return {
        "actor": actor,
        "operation": operation,
        "expected": allowed,
        "allowed": allowed,
        "status": status,
        "screen": screen,
        "route": route,
        "condition": condition,
        "facts": facts,
        "delta": delta,
        "changed": [item[:2] for item in delta],
    }

"""残りの保護操作を、実API入口・独立SQLite・本文・外部呼出し記録で照合する。"""

import hashlib
import io
import json
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import urlencode

from packages.database.src.store import transaction
from packages.tools.testing.remaining_policy96 import OPERATIONS, READS, expected_cases, expected_status
from tests.lifecycle_policy96 import (
    ACTORS,
    DOC,
    FENCES,
    GRANTED,
    REV,
    SETTINGS,
    STAMP,
    TRACE,
    access,
    audit_indexes,
    call,
    facts,
    personal,
    seed,
)
from tests.operations_policy96 import _snapshot

CATALOG_DOC = "d" * 32
CATALOG_REV = "e" * 32
CATALOG_TAG = "region-secret"
CATALOG_OPERATIONS = {
    "catalog_audience",
    "catalog_reference",
    "catalog_metadata",
    "catalog_paused",
    "catalog_workspace",
    "catalog_workspace_paused",
    "catalog_metrics",
    "catalog_metrics_paused",
}
SNAPSHOT_OPERATIONS = {"audit_snapshot", "audit_snapshot_revoked", "audit_export_snapshot_revoked"}
AUDIT_OPERATIONS = SNAPSHOT_OPERATIONS | {"audit_records"}
AUDIT_ID = "y/doc/indexed96"
AUDIT_QUERY = {"trace": TRACE, "document": DOC, "limit": 1}

EVIDENCE = {"check": "確認", "document": DOC, "revision": REV, "section": 1, "quote": "根拠", "holds": True}


def stamp(*values):
    return hashlib.sha256(json.dumps(values, ensure_ascii=False).encode()).hexdigest()


def seed_extra(op, objects):
    seed(op)
    objects.mkdir()
    (objects / REV).write_text(
        json.dumps({"sections": [{"heading": "確認", "text": "根拠"}], "attachments": []}, ensure_ascii=False)
    )
    with transaction(write=True) as db:
        release = db.get("audit", "release")
        db.put("audit", release | {"trace": "00000000-0000-0000-0000-000000000097"})
        for actor in ACTORS:
            db.put("profile", dict(id=actor, name="氏名" + actor, display_name="表示" + actor, generation=1))
            db.put("favorite", dict(id=personal(actor), owner=actor, document=DOC, time=STAMP))
        db.put(
            "rule",
            dict(id="rule", project="team", title="規程", checks=["確認"], author="owner", approved_by="leader"),
        )
        db.put(
            "review",
            dict(
                id="review",
                rule="rule",
                reviewer="leader",
                time=STAMP,
                project="team",
                trace=[{"criterion_id": "rule/1", "check": "確認", "evidence": EVIDENCE | {"heading": "確認"}}],
                verdict="OK",
            ),
        )
        if op == "withdraw":
            doc = db.get("doc", DOC)
            db.put("doc", doc | {"draft": "draft", "latest": "draft"})
            db.put(
                "rev",
                dict(
                    id="draft",
                    document=DOC,
                    author="owner",
                    title="未承認版",
                    created=STAMP,
                    steps=["project_leader"],
                    votes=[],
                    number=3,
                    status="承認待ち",
                    metadata=[],
                ),
            )
    if op in CATALOG_OPERATIONS:
        with transaction(write=True) as db:
            doc = db.get("doc", DOC)
            db.put(
                "doc",
                doc
                | {
                    "id": CATALOG_DOC,
                    "published": CATALOG_REV,
                    "latest": CATALOG_REV,
                    "paused": op.endswith("_paused"),
                },
            )
            db.put(
                "rev", db.get("rev", REV) | {"id": CATALOG_REV, "document": CATALOG_DOC, "metadata": [CATALOG_TAG]}
            )
            db.put("field", {"id": "region", "label": "地域", "visibility": "所属者", "generation": 1})
            db.put(
                "group",
                {
                    "id": CATALOG_TAG,
                    "kind": "region",
                    "name": "限定地域",
                    "parent": None,
                    "leaders": ["owner"],
                    "members": [GRANTED],
                    "viewers": [],
                    "verified": [],
                    "steps": [],
                    "access_steps": [],
                    "generation": 1,
                },
            )
            for actor in (GRANTED, "reader-revoked", "reader-epoch", "reader-voter", "reader-removed"):
                old = db.get("access", access(actor))
                db.put("access", old | {"id": access(actor, CATALOG_DOC), "document": CATALOG_DOC})
    if op in AUDIT_OPERATIONS:
        with transaction(write=True) as db:
            db.put(
                "decision",
                {
                    "id": "access/synthetic/2",
                    "actor": "leader",
                    "author": GRANTED,
                    "time": STAMP,
                    "reason": "非公開合成理由",
                },
            )
            db.record_audit(
                {
                    "id": AUDIT_ID,
                    "actor": "leader",
                    "time": STAMP,
                    "kind": "閲覧差戻し",
                    "trace": TRACE,
                    "document": DOC,
                    "revision": REV,
                    "decision_key": "access/synthetic/2",
                    "applicant": GRANTED,
                }
            )
    if op == "withdraw":
        (objects / "draft").write_text((objects / REV).read_text())


def extra_facts(before, actor, op, snapshot=None):
    target = CATALOG_DOC if op in CATALOG_OPERATIONS else DOC
    values = facts(before, actor, "grant_revoke" if op == "access_tasks" else op, target)
    leaders = set()
    for group in values["scopeGroups"][1:]:
        row = before["group", group][1]
        leaders.update(set(row["leaders"]) & set(row["verified"]))
    draft = before["doc", DOC][1]["draft"]
    groups = values["groups"]
    disabled = set(before["governance", "administrators"][1]["disabled"])
    candidates = set(groups[values["scopeGroups"][0]]["leaders"])
    layers = [groups[key]["viewers"] for key in values["scopeGroups"]] + [groups["document-viewers"]["viewers"]]

    def audience(subject):
        return all(
            not layer or any(subject in groups[key]["leaders"] + groups[key]["members"] for key in layer)
            for layer in layers
        )

    route_usable = not candidates.intersection(disabled) or any(
        audience(person) for person in candidates - disabled - {actor}
    )
    snapshot_current = bool(
        snapshot
        and any(
            "upper-auditor" in groups[key]["leaders"] + groups[key]["members"] for key in values["scopeGroups"]
        )
    )
    metadata = before["rev", before["doc", target][1]["published"]][1].get("metadata", [])
    if op in CATALOG_OPERATIONS:
        assert metadata == [CATALOG_TAG] and before["field", "region"][1]["visibility"] == "所属者"
    if snapshot:
        observed = {
            key
            for (kind, key), (_, row) in before.items()
            if kind == "audit" and row["trace"] == TRACE and row["document"] == DOC
        }
        assert observed == {"event", AUDIT_ID} and snapshot["total"] == len(observed)
    values["extra"] = {
        "verifiedSupervisors": sorted(leaders),
        "activityActor": before["audit", "event"][1]["actor"],
        "recipient": GRANTED,
        "draftAuthor": before["rev", draft][1]["author"] if draft else "no-draft",
        "approvedRule": bool(before["rule", "rule"][1]["approved_by"]),
        "routeUsable": route_usable,
        "catalogActive": not before["doc", target][1].get("paused", False),
        "metadataGroup": metadata[0] if op in CATALOG_OPERATIONS else "no-metadata-group",
        "snapshotIssuer": "upper-auditor" if snapshot else "no-snapshot",
        "snapshotCurrent": snapshot_current,
        "snapshotHash": snapshot["snapshot"] if snapshot else "",
        "snapshotAsOf": snapshot["as_of"] if snapshot else "",
    }
    return values


def request(actor, op, snapshot=None):
    path = "/api/documents/" + DOC
    key = stamp(actor if op == "message_read" else GRANTED, "公開", REV)
    bulletin = stamp("admin", "top", "top", ["upper-auditor"], "合成周知", "nonce96")
    if op in SNAPSHOT_OPERATIONS:
        method = "POST" if op == "audit_export_snapshot_revoked" else "GET"
        path = "/api/audit-export" if method == "POST" else "/api/audit-records"
        query = {"trace": TRACE, "document": DOC, "as_of": snapshot["as_of"], "snapshot": snapshot["snapshot"]}
        if method == "GET":
            query |= {"page": 2, "limit": 1}
        return call(actor, method, path + "?" + urlencode(query))
    routes = {
        "identity": ("GET", "/api/me", None),
        "profile_read": ("GET", "/api/profile", None),
        "profile_update": ("PUT", "/api/profile", {"expected": 1, "name": "変更氏名", "display_name": "変更表示"}),
        "metadata": ("GET", "/api/metadata", None),
        "groups_projection": ("GET", "/api/groups", None),
        "documents_projection": ("GET", "/api/documents", None),
        "shelf_projection": ("GET", "/api/shelf?kind=%E3%81%8A%E6%B0%97%E3%81%AB%E5%85%A5%E3%82%8A", None),
        "access_tasks": ("GET", "/api/access-requests", None),
        "self_activity": ("GET", "/api/activity", None),
        "inquiry": ("POST", "/api/activity/" + TRACE + "/inquiries", None),
        "feed": ("GET", "/api/messages", None),
        "message_read": ("PUT", "/api/messages/" + key + "/read", None),
        "message_foreign": ("PUT", "/api/messages/" + key + "/read", None),
        "bulletin": (
            "POST",
            "/api/bulletins",
            {"target": "top", "title": "合成周知", "nonce": "nonce96", "receipt": bulletin},
        ),
        "group_create": (
            "POST",
            "/api/groups",
            {"kind": "プロジェクト", "parent": "top", "name": "新グループ", "leaders": [actor]},
        ),
        "invite": (
            "POST",
            "/api/invitations",
            {"email": "invited@example.test", "name": "新規", "display_name": "新規利用者"},
        ),
        "document_create": ("POST", "/api/documents", SETTINGS | {"expected": 0}),
        "office_sync": ("POST", path + "/office", {"action": "sync"}),
        "revision": (
            "POST",
            path + "/revisions",
            {"expected": 2, "title": "新版", "sections": [{"heading": "確認", "text": "新版本文"}]},
        ),
        "withdraw": ("POST", path + "/withdrawal", {"expected": 2}),
        "access_request": ("POST", path + "/access-requests", None),
        "rule_list": ("GET", "/api/rules", None),
        "rule_create": ("POST", "/api/rules", {"project": "team", "title": "新規程", "checks": ["確認"]}),
        "review_evaluate": ("POST", "/api/rules/rule/reviews", {"facts": [EVIDENCE]}),
        "review_read": ("GET", "/api/reviews/review", None),
        "catalog_audience": ("GET", "/api/catalog?number=1", None),
        "catalog_reference": ("GET", "/api/catalog?references=" + CATALOG_DOC, None),
        "catalog_metadata": ("GET", "/api/catalog?number=1&metadata=" + CATALOG_TAG, None),
        "catalog_paused": ("GET", "/api/catalog?number=1&references=" + CATALOG_DOC, None),
        "catalog_workspace": ("GET", "/api/catalog?number=1&view=workspace", None),
        "catalog_workspace_paused": ("GET", "/api/catalog?number=1&view=workspace", None),
        "catalog_metrics": ("GET", "/api/catalog?number=1&view=metrics", None),
        "catalog_metrics_paused": ("GET", "/api/catalog?number=1&view=metrics", None),
        "audit_records": ("GET", "/api/audit-records?" + urlencode({**AUDIT_QUERY, "limit": 10}), None),
    }
    method, url, body = routes[op]
    return call(actor, method, url, body)


def observe(actor, op, status, body):
    if status not in (200, 201):
        return False
    if op in CATALOG_OPERATIONS:
        if op == "catalog_reference":
            assert body["rows"] == []
            return any(row["id"] == CATALOG_DOC and row["revision"] == CATALOG_REV for row in body["permitted"])
        rows = [row for row in body["rows"] if row["id"] == CATALOG_DOC]
        assert len(rows) <= 1
        if op in {"catalog_workspace", "catalog_workspace_paused"}:
            assert body["pending_total"] == 0
            assert all(row["revision"] == CATALOG_REV for row in rows)
            return bool(rows)
        if op in {"catalog_metrics", "catalog_metrics_paused"}:
            assert "pending_total" not in body
            return bool(rows)
        if op == "catalog_paused":
            assert not any(row["id"] == CATALOG_DOC for row in body["permitted"])
            return bool(rows)
        if rows:
            [row] = rows
            if row["requires_request"]:
                assert row["revision"] is None and row["metadata"] == {}
            else:
                assert row["revision"] == CATALOG_REV
        return bool(rows)
    if op == "audit_records":
        if not body["rows"]:
            assert body["total"] == 0
            return False
        assert {row["id"] for row in body["rows"]} == {"event", AUDIT_ID}
        [decision] = [row for row in body["rows"] if row["decision"]]
        assert decision["id"] == AUDIT_ID and decision["decision"]["reason_recorded"] is True
        assert "非公開合成理由" not in str(body) and "applicant" not in str(body)
        return True
    if op == "audit_snapshot":
        assert (body["total"], body["page"], body["pages"]) == (2, 2, 2)
        assert [row["id"] for row in body["rows"]] == ["event"]
        return True
    if op in {"audit_snapshot_revoked", "audit_export_snapshot_revoked"}:
        raise AssertionError("旧監査範囲の再利用を許可してはならない")
    if op == "groups_projection":
        return any(row["id"] == "team" and row["can_list_members"] for row in body)
    if op in {"documents_projection", "shelf_projection"}:
        return any(row["id"] == DOC and row["revision"] == REV and not row["requires_request"] for row in body)
    if op == "access_tasks":
        return any(row["id"] == access(GRANTED) for row in body)
    if op == "self_activity":
        return any(row["trace"] == TRACE for row in body)
    if op == "feed":
        return any(row["kind"] == "公開" and row["target"] == DOC for row in body["items"])
    if op == "rule_list":
        return any(row["id"] == "rule" for row in body)
    if op == "identity":
        assert body["subject"] == actor
    if op == "profile_read":
        assert body["id"] == actor and body["name"] == "氏名" + actor
    if op == "profile_update":
        assert body["id"] == actor and body["name"] == "変更氏名" and body["generation"] == 2
    if op == "metadata":
        assert {row["id"] for row in body} == {"部署", "プロジェクト"}
    if op == "inquiry":
        assert body["reporter"] == actor and body["trace"] == TRACE
    if op in {"message_read", "message_foreign"}:
        assert any(row["id"] == stamp(actor, "公開", REV) and row["read"] for row in body["items"])
    if op == "bulletin":
        assert body["sent"] is True and body["count"] == 1
    if op == "group_create":
        assert body["leaders"] == [actor] and body["name"] == "新グループ"
    if op == "invite":
        assert body["id"] == "invited96"
    if op == "document_create":
        assert body["owner"] == actor and body["published"] is None
    if op == "office_sync":
        assert body == {"action": "sync", "generation": 0, "history": [], "people": []}
    if op == "revision":
        assert body["published"] == REV and body["draft"] and body["sequence"] == 3
    if op == "withdraw":
        assert body["draft"] is None and body["published"] == REV and body["sequence"] == 3
    if op == "access_request":
        assert body["author"] == actor and body["document"] == DOC
    if op == "rule_create":
        assert body["author"] == actor and body["approved_by"] is None
    if op in {"review_evaluate", "review_read"}:
        assert body["verdict"] == "OK" and body["trace"][0]["evidence"]["revision"] == REV
    return True


def changes(actor, op, allowed, before, after, objects_before, objects_after, external):
    changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
    object_changes = {
        key
        for key in objects_before.keys() | objects_after.keys()
        if objects_before.get(key) != objects_after.get(key)
    }
    if not allowed or op in READS:
        assert not changed and not object_changes and not external, (op, actor, changed, object_changes, external)
        return [], []
    # 固定対象と可変の生成IDを分け、対象外行を一切許さない。
    expected = set()

    def newly(kind):
        return {key for key in changed if key[0] == kind and key not in before}

    if op == "profile_update":
        expected = {("profile", actor)}
        assert after["profile", actor][1]["name"] == "変更氏名" and after["profile", actor][1]["generation"] == 2
    elif op == "inquiry":
        expected = newly("inquiry") | newly("inquiry-audit")
        assert len(expected) == 2
        [key] = newly("inquiry")
        assert after[key][1]["reporter"] == actor
    elif op in {"message_read", "message_foreign"}:
        expected = {("read-receipt", stamp(actor, "公開", REV))}
        assert after[next(iter(expected))][1]["owner"] == actor
    elif op == "bulletin":
        expected = newly("bulletin")
        assert len(expected) == 1
        [key] = expected
        assert after[key][1]["people"] == ["upper-auditor"]
    elif op == "group_create":
        created = newly("group")
        assert len(created) == 1
        [key] = created
        assert after[key][1]["parent"] == "top" and after[key][1]["leaders"] == [actor]
        expected = created | {("group", "top")}
    elif op == "invite":
        expected = {("profile", "invited96")}
        assert external == 1
    elif op == "document_create":
        created = newly("doc")
        assert len(created) == 1
        [key] = created
        assert after[key][1]["owner"] == actor and after[key][1]["published"] is None
        expected = FENCES | created
    elif op == "revision":
        created = newly("rev")
        audit = newly("audit")
        assert len(created) == len(audit) == 1
        [key] = created
        assert after[key][1]["author"] == actor and after["doc", DOC][1]["draft"] == key[1]
        assert object_changes == {key[1]} and json.loads(objects_after[key[1]])["sections"] == [
            {"heading": "確認", "text": "新版本文"}
        ]
        expected = FENCES | created | audit | audit_indexes(audit, before, after) | {("doc", DOC)}
    elif op == "withdraw":
        audit = newly("audit")
        assert len(audit) == 1
        assert after["rev", "draft"][1]["status"] == "取下げ"
        expected = FENCES | audit | audit_indexes(audit, before, after) | {("doc", DOC), ("rev", "draft")}
    elif op == "access_request":
        expected = FENCES | {("doc", DOC)}
        key = ("access", access(actor))
        resulting = after[key][1]
        if actor == GRANTED:
            assert resulting == before[key][1]
        else:
            assert resulting["status"] == "承認待ち" and resulting["epoch"] == 4
            audit = newly("audit")
            assert len(audit) == 1
            expected |= {key} | audit | audit_indexes(audit, before, after)
            if key in before:
                old = newly("access-history")
                assert len(old) == 1
                expected |= old
    elif op == "rule_create":
        created = newly("rule")
        assert len(created) == 1
        [key] = created
        assert after[key][1]["author"] == actor
        expected = created | {("group", "team")}
    elif op == "review_evaluate":
        created = newly("review")
        assert len(created) == 1
        [key] = created
        assert after[key][1]["reviewer"] == actor and after[key][1]["verdict"] == "OK"
        expected = FENCES | created | {("doc", DOC)}
    else:
        raise AssertionError(op)
    assert changed == expected, (op, actor, expected, changed)
    if op != "revision":
        assert not object_changes
    if op != "invite":
        assert not external
    return [list(key) for key in sorted(changed)], sorted(object_changes)


def replay(root: Path, monkeypatch):
    rows = []
    with monkeypatch.context() as env:
        for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
            env.delenv(name, raising=False)
        env.setenv("ORIGIN_SECRET", "synthetic96")
        env.setenv("INVITE_FUNCTION", "synthetic-only")
        for (actor, op), allowed in expected_cases().items():
            db = root / f"remaining96-{actor}-{op}.sqlite"
            objects = root / f"objects96-{actor}-{op}"
            env.setenv("WIKI_DB", str(db))
            env.setenv("WIKI_OBJECTS", str(objects))
            seed_extra(op, objects)
            snapshot = None
            if op in SNAPSHOT_OPERATIONS:
                status, snapshot = call("upper-auditor", "GET", "/api/audit-records?" + urlencode(AUDIT_QUERY))
                assert (
                    status == 200
                    and snapshot["total"] == 2
                    and [row["id"] for row in snapshot["rows"]] == [AUDIT_ID]
                )
                # 他の有効な管理者も同じ監査範囲へ入れる。旧検索票自体は本人専用。
                with transaction(write=True) as store:
                    top = store.get("group", "top")
                    top["members"].append("admin")
                    if op != "audit_snapshot":
                        top["leaders"].remove("upper-auditor")
                        top["verified"].remove("upper-auditor")
                    store.put("group", top)
            before = _snapshot(db)
            observed_facts = extra_facts(before, actor, op, snapshot)

            def object_snapshot():
                return {p.name: p.read_bytes() for p in objects.iterdir()}

            old_objects = object_snapshot()
            fake = Mock()
            fake.invoke.return_value = {"Payload": io.BytesIO(b'{"subject":"invited96"}')}
            with patch("boto3.client", return_value=fake) as client:
                status, body = request(actor, op, snapshot)
                if op == "invite" and allowed:
                    client.assert_called_once()
                    assert client.call_args.args == ("lambda",)
                    fake.invoke.assert_called_once()
                    assert fake.invoke.call_args.kwargs["FunctionName"] == "synthetic-only"
                    assert json.loads(fake.invoke.call_args.kwargs["Payload"])["email"] == "invited@example.test"
                else:
                    client.assert_not_called()
            assert status == expected_status(actor, op), (actor, op, status, body)
            decision = observe(actor, op, status, body)
            assert decision is allowed, (actor, op, status, body)
            changed, object_changes = changes(
                actor, op, allowed, before, _snapshot(db), old_objects, object_snapshot(), fake.invoke.call_count
            )
            rows.append(
                dict(
                    actor=actor,
                    operation=op,
                    expected=allowed,
                    allowed=decision,
                    status=status,
                    changed=changed,
                    objects=object_changes,
                    external_calls=fake.invoke.call_count,
                    screen=OPERATIONS[op][0],
                    route=OPERATIONS[op][1],
                    condition=OPERATIONS[op][2],
                    facts=observed_facts,
                )
            )
    return rows

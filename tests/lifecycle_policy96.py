"""確定済みの所属・階層・付与記録から、独立Cedar照合用の実HTTP基準を作る。"""

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

from packages.backend.src.api import app, handler
from packages.backend.src.browser_session import COOKIE, proof
from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.testing.lifecycle_policy96 import (
    ACTORS,
    OPERATIONS,
    expected_cases,
    expected_status,
    inventory96,
)
from tests.operations_policy96 import _snapshot

DOC, REV = "doc", "rev"
STAMP = "2026-12-01T00:00:00+00:00"
TRACE = "00000000-0000-0000-0000-000000000096"
TOKEN_ADMINS = {"stale-admin", "disabled"}
AUDITORS = {"upper-auditor", "stale-upper"}
GRANTED = "reader-granted"
SETTINGS = {
    "project": "team",
    "viewers": ["doc-audience"],
    "steps": ["provider"],
    "access_steps": ["project_leader"],
    "expected": 2,
}
FENCES = {
    ("policy", "workflow"),
    *(("group", key) for key in ("top", "middle", "team", "upper-audience", "doc-audience")),
}


def personal(actor):
    return hashlib.sha256((actor + "\0" + DOC).encode()).hexdigest()


def access(actor, document=DOC):
    return hashlib.sha256((document + "/" + actor).encode()).hexdigest()


def seed(operation):
    def group(key, kind, parent, leaders, members, viewers=()):
        return dict(
            id=key,
            name=key,
            kind=kind,
            parent=parent,
            leaders=leaders,
            members=members,
            viewers=list(viewers),
            verified=leaders + members,
            steps=[],
            access_steps=[],
            generation=1,
        )

    with transaction(write=True) as db:
        db.put(
            "governance",
            {
                "id": "administrators",
                "roles": {"admin": True, "stale-admin": False, "disabled": False},
                "disabled": ["disabled"],
                "generation": 1,
            },
        )
        db.put("group", group("top", "部署", None, ["upper-auditor"], [], ["upper-audience"]))
        db.put("group", group("middle", "部署", "top", [], []))
        db.put(
            "group",
            group(
                "team", "プロジェクト", "middle", ["leader", "excluded-leader", "disabled"], ["owner", "writer"]
            ),
        )
        db.put(
            "group",
            group(
                "upper-audience",
                "プロジェクト",
                None,
                [],
                [a for a in ACTORS if a not in {"excluded-leader", "outside"}],
            ),
        )
        db.put(
            "group",
            group(
                "doc-audience",
                "プロジェクト",
                None,
                [],
                [a for a in ACTORS if a not in {"reader-removed", "outside"}],
            ),
        )
        db.put(
            "doc",
            dict(
                id=DOC,
                project="team",
                owner="owner",
                published=REV,
                draft=None,
                latest=REV,
                sequence=2,
                viewers=["doc-audience"],
                steps=["project_leader"],
                access_steps=["project_leader"],
                access_epoch=4,
            ),
        )
        db.put(
            "rev",
            dict(
                id=REV,
                document=DOC,
                author="owner",
                title="合成手順",
                created=STAMP,
                steps=["project_leader"],
                votes=["leader"],
                number=2,
                status="公開済み",
                metadata=[],
            ),
        )
        db.put("notice", dict(id=REV, document=DOC))
        db.put(
            "audit",
            dict(id="event", actor=GRANTED, time=STAMP, kind="閲覧", trace=TRACE, document=DOC, revision=REV),
        )
        db.put(
            "audit",
            dict(id="release", actor="leader", time=STAMP, kind="公開", trace=TRACE, document=DOC, revision=REV),
        )
        for actor in ACTORS:
            db.put(
                "personal-draft",
                dict(
                    id=personal(actor),
                    title="私用" + actor,
                    text="未公開" + actor,
                    reason=None,
                    expected=2,
                    generation=1,
                    attachment_slots=[],
                ),
            )
        for actor in (GRANTED, "reader-revoked", "reader-epoch", "reader-voter", "reader-removed"):
            pending = actor == GRANTED and operation == "grant_withdraw"
            db.put(
                "access",
                dict(
                    id=access(actor),
                    document=DOC,
                    author=actor,
                    status="承認待ち" if pending else "取消済み" if actor == "reader-revoked" else "承認済み",
                    generation=1 if pending else 2,
                    epoch=3 if actor == "reader-epoch" else 4,
                    steps=["project_leader"],
                    votes=[] if pending else ["old-leader" if actor == "reader-voter" else "leader"],
                ),
            )


def facts(before, actor, operation, document=DOC):
    """HTTP直前の確定行から属性を独立に読み、認可関数の結果を使用しない。"""
    groups = {key: value for (kind, key), (_, value) in before.items() if kind == "group"}
    doc = before["doc", document][1]
    ancestors = []
    current = doc["project"]
    while current is not None:
        assert current not in ancestors, "組織階層に循環"
        ancestors.append(current)
        current = groups[current]["parent"]
    admins = before["governance", "administrators"][1]
    grant = before.get(
        ("access", access(GRANTED if operation in {"grant_revoke", "grant_withdraw"} else actor, document))
    )
    return {
        "tokenAdmin": actor in TOKEN_ADMINS,
        "tokenAuditor": actor in AUDITORS,
        "currentAdmin": admins["roles"].get(actor, actor in TOKEN_ADMINS),
        "disabled": actor in admins["disabled"],
        "scopeGroups": ancestors,
        "groups": {key: {k: g[k] for k in ("leaders", "members", "viewers")} for key, g in groups.items()}
        | {"document-viewers": {"leaders": [], "members": [], "viewers": doc["viewers"]}},
        "owner": doc["owner"],
        "epoch": doc["access_epoch"],
        "accessRoute": list(
            dict.fromkeys(
                [
                    *before.get(("policy", "workflow"), (0, {}))[1].get("access_steps", []),
                    *(step for key in reversed(ancestors) for step in groups[key]["access_steps"]),
                    *doc["access_steps"],
                ]
            )
        ),
        "grant": grant[1] if grant else None,
    }


def request(actor, operation):
    target = "/api/documents/" + DOC
    requests = {
        "settings": ("PUT", target + "/settings", SETTINGS),
        "preview": ("POST", target + "/approval-preview", {"applicant": actor, "settings": SETTINGS}),
        "publication_control": ("POST", target + "/publication", {"expected": 2, "action": "掲載停止"}),
        "versions": ("GET", target + "/versions", None),
        "draft_read": ("GET", target + "/personal-draft", None),
        "draft_save": (
            "PUT",
            target + "/personal-draft",
            {"expected": 2, "generation": 1, "title": "新しい私用", "text": "非公開編集"},
        ),
        "grant_revoke": ("POST", "/api/access-requests/" + access(GRANTED) + "/revocation", {"expected": 2}),
        "grant_withdraw": ("POST", "/api/access-requests/" + access(GRANTED) + "/withdrawal", {"expected": 1}),
        "metrics": ("GET", target + "/metrics", None),
        "audit": ("GET", target + "/audit", None),
        "usage": ("GET", "/api/usage", None),
        "notice": ("GET", "/api/notices", None),
        "favorite": ("PUT", "/api/shelf/" + DOC, {"revision": REV, "action": "追加"}),
    }
    method, path, data = requests[operation]
    return call(actor, method, path, data)


def call(actor, method, path, data=None):
    path, _, query = path.partition("?")
    token = "synthetic96-" + actor
    event = {
        "version": "2.0",
        "routeKey": "ANY /api/{proxy+}",
        "rawPath": path,
        "rawQueryString": query,
        "headers": {
            "authorization": "Bearer " + token,
            "content-type": "application/json",
            "x-fumitsugi-origin": "synthetic96",
        },
        "cookies": [COOKIE + "=" + proof(token)],
        "requestContext": {
            "http": {"method": method, "path": path, "sourceIp": "127.0.0.1"},
            "authorizer": {
                "jwt": {
                    "claims": {
                        "sub": actor,
                        "token_use": "access",
                        "cognito:groups": json.dumps(
                            [
                                role
                                for role, subjects in (("admins", TOKEN_ADMINS), ("auditors", AUDITORS))
                                if actor in subjects
                            ]
                        ),
                    }
                }
            },
        },
        "isBase64Encoded": False,
    }
    if data is not None:
        event["body"] = json.dumps(data, ensure_ascii=False)
    response = handler(event, SimpleNamespace(aws_request_id=str(uuid4())))
    return response["statusCode"], json.loads(response["body"])


def observe(op, actor, status, body):
    if status != 200:
        return False
    if op in {"notice", "usage"}:
        return any(row["id" if op == "notice" else "document"] == DOC for row in body)
    if op == "versions":
        assert [v["id"] for v in body] == [REV]
    if op == "draft_read":
        assert body["draft"]["text"] == "未公開" + actor
    if op == "draft_save":
        assert body["text"] == "非公開編集" and body["generation"] == 2
    if op == "metrics":
        assert body == {"views": 1, "readers": 1, "citations": 0}
    if op == "audit":
        assert {r["kind"] for r in body} == {"閲覧", "公開"}
    if op == "favorite":
        assert body == {"favorite": True}
    if op == "preview":
        assert body["applicant"] == actor and body["sequence"] == 2
    if op in {"settings", "publication_control"}:
        assert body["sequence"] == 3
    if op in {"grant_revoke", "grant_withdraw"}:
        assert body["status"] == ("取消済み" if op == "grant_revoke" else "取下げ")
    return True


def audit_indexes(events, before, after):
    """新しい監査行に対する索引を実レコードから独立に照合し、無関係な索引追加を許さない。"""
    expected = set()
    for key in events:
        assert key not in before and key[1].startswith("y/")
        event = after[key][1]
        identity = event["trace"].replace("-", "") + "/" + key[1][2:]
        index = ("audit-trace", identity)
        assert index not in before and after[index] == (1, {"id": identity, "event": key[1]})
        expected.add(index)
    return expected


def verify_rows(op, actor, allowed, before, after):
    changed = {k for k in before.keys() | after.keys() if before.get(k) != after.get(k)}
    if not allowed or op in {"preview", "versions", "draft_read", "metrics", "audit", "usage", "notice"}:
        assert not changed
    else:
        extras = {}
        if op == "draft_save":
            extras = {("personal-draft", personal(actor))}
            assert after["personal-draft", personal(actor)][1]["text"] == "非公開編集"
        if op == "favorite":
            extras = {("favorite", personal(actor))}
            assert after["favorite", personal(actor)][1]["owner"] == actor
        if op in {"grant_revoke", "grant_withdraw"}:
            key = ("access", access(GRANTED))
            extras = {key}
            assert after[key][1]["status"] == ("取消済み" if op == "grant_revoke" else "取下げ")
        if op in {"grant_revoke", "grant_withdraw", "publication_control"}:
            audit = {k for k in changed if k[0] == "audit"}
            assert len(audit) == 1
            [event] = [after[k][1] for k in audit]
            assert event["actor"] == actor and event["document"] == DOC
            extras = set(extras) | audit | audit_indexes(audit, before, after)
        assert changed == FENCES | {("doc", DOC)} | set(extras), (op, actor, changed)
        for key in FENCES:
            if key in before:
                assert before[key][1] == after[key][1]
        old, new = before["doc", DOC][1], after["doc", DOC][1]
        if op == "settings":
            assert new == old | {"steps": ["provider"], "sequence": 3}
        elif op == "publication_control":
            assert new == old | {"paused": True, "access_epoch": 5, "sequence": 3}
        else:
            assert new == old
    return [list(k) for k in sorted(changed)]


LEGACY_BODY = {"sections": [{"heading": "合成手順", "text": "確定した旧版本文"}], "attachments": []}


def object_snapshot(path):
    return {item.name: item.read_bytes() for item in path.iterdir() if item.is_file()} if path.exists() else {}


def missing_origin_recovery(root, env):
    """版のメタ行だけでは保存できず、物体原本が戻ってから初めて旧形式の下書きを保存できる。"""
    db = root / "lifecycle96-missing-origin.sqlite"
    objects = root / "lifecycle96-missing-origin-objects"
    env.setenv("WIKI_DB", str(db))
    env.setenv("WIKI_OBJECTS", str(objects))
    seed("draft_save")
    before = _snapshot(db)
    assert object_snapshot(objects) == {}
    status, body = request("owner", "draft_save")
    assert status == 409 and body == {
        "detail": "表計算データを復元できません。公開版を保持したまま再取得してください。"
    }
    assert _snapshot(db) == before and object_snapshot(objects) == {}
    Objects().save(REV, LEGACY_BODY)
    original = object_snapshot(objects)
    assert set(original) == {REV} and json.loads(original[REV]) == LEGACY_BODY
    status, body = request("owner", "draft_save")
    assert status == expected_status("owner", "draft_save") == 200
    assert observe("draft_save", "owner", status, body)
    verify_rows("draft_save", "owner", True, before, _snapshot(db))
    assert object_snapshot(objects) == original


def replay(root: Path, monkeypatch):
    rows = []
    with monkeypatch.context() as env:
        for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "INVITE_FUNCTION"):
            env.delenv(name, raising=False)
        env.setenv("ORIGIN_SECRET", "synthetic96")
        missing_origin_recovery(root, env)
        for (actor, op), allowed in expected_cases().items():
            path = root / f"lifecycle96-{actor}-{op}.sqlite"
            objects = root / f"lifecycle96-{actor}-{op}-objects"
            env.setenv("WIKI_DB", str(path))
            env.setenv("WIKI_OBJECTS", str(objects))
            seed(op)
            # 認可主体を変えても同じ確定版の実物体を参照する。欠損は旧形式ではない。
            Objects().save(REV, LEGACY_BODY)
            original = object_snapshot(objects)
            assert set(original) == {REV} and json.loads(original[REV]) == LEGACY_BODY
            before = _snapshot(path)
            observed_facts = facts(before, actor, op)
            status, body = request(actor, op)
            assert status == expected_status(actor, op), (actor, op, status, body)
            decision = observe(op, actor, status, body)
            assert decision is allowed, (actor, op, status, body)
            assert object_snapshot(objects) == original
            rows.append(
                {
                    "actor": actor,
                    "operation": op,
                    "expected": allowed,
                    "allowed": decision,
                    "status": status,
                    "changed": verify_rows(op, actor, allowed, before, _snapshot(path)),
                    "screen": OPERATIONS[op][0],
                    "route": OPERATIONS[op][1],
                    "condition": OPERATIONS[op][2],
                    "facts": observed_facts,
                }
            )
    return rows, inventory96(app.openapi())

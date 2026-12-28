"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""

import hashlib
import json
from collections import Counter

import pytest

from packages.backend.src import native_review, organization_changes
from packages.backend.src.errors import Problem
from packages.backend.src.schemas import OrganizationChange
from packages.backend.src.wiki import Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.ci import decision_space as space
from packages.tools.testing.storage_trace import changed, object_snapshot, snapshot

ACCESS = hashlib.sha256(b"doc/reader").hexdigest()
CONTENT = {"title": "共有手順", "sections": [{"heading": "例", "text": "保存された手順"}], "attachments": []}


def seed(operation, point):
    publish = operation == "publish"
    grant = point.get("state", "pending")
    group = dict(kind="プロジェクト", parent=None, steps=[], leaders=[], members=[], generation=1, viewers=[])
    doc = dict(
        id="doc",
        project="team",
        owner="owner",
        sequence=5,
        viewers=[],
        steps=["project_leader"],
        access_steps=["project_leader"],
        access_epoch=3,
        paused=point.get("release") == "paused",
        published=None if publish or point.get("release") == "absent" else "r5",
        draft="r5" if publish else None,
        latest="r5",
    )
    revision = dict(
        id="r5",
        document="doc",
        author="owner",
        title="共有手順",
        number=5,
        steps=["provider" if point.get("route") == "changed" and publish else "project_leader"],
        votes=[] if publish else ["approver"],
        status="承認待ち" if publish else "公開済み",
    )
    ticket = dict(
        id=ACCESS,
        document="doc",
        author="reader",
        generation=4,
        epoch=3 + point.get("epoch", 0),
        steps=["project_leader"],
        votes=["approver"] if grant == "granted" else [],
        status={"pending": "承認待ち", "granted": "承認済み", "revoked": "取消済み", "returned": "差戻し"}[grant],
    )
    with transaction(write=True) as db:
        db.put(
            "group",
            group
            | dict(
                id="team", name="開発", leaders=["owner", "approver"], members=["member"], viewers=["audience"]
            ),
        )
        db.put(
            "group",
            group | dict(id="audience", name="開発・閲覧", members=["owner", "approver", "member", "reader"]),
        )
        db.put("group", group | dict(id="elsewhere", name="別部署", leaders=["outside"]))
        db.put("doc", doc)
        db.put("rev", revision)
        db.put("access", ticket)
        db.put(
            "governance",
            dict(
                id="administrators",
                generation=2,
                roles={"operator": point.get("admin") != "revoked", "other": True},
                disabled=["operator"] if point.get("admin") == "disabled" else [],
            ),
        )
        db.put("profile", dict(id="other", name="別の管理者"))
    Objects().save("r5", CONTENT)


def check_sheet(point):
    book = {
        "tables": [
            {
                "id": "t",
                "sheets": [{"id": "a", "cells": [{"row": 1, "column": 1, "formula": "=1+1", "result": 2}]}],
            }
        ]
    }
    mode = point["proof"]
    marker = {}
    body = {}
    if mode != "legacy":
        version = {"v1": 1, "unknown": 3}.get(mode, 2)
        payload = {
            "tables": [
                {
                    "table": "t",
                    "sheet": "a",
                    "calculation_version": None,
                    "calculation_at": None,
                    "calculation_zone": None,
                    "results": [{"row": 1, "column": 1, "result": 2}],
                    "pivots": {},
                }
            ],
            "charts": [],
        }
        if version != 1:
            payload["version"] = version
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        marker["native_derivation"] = {"version": version, "digest": digest}
        if mode != "mismatch":
            body["native_derivation"] = marker["native_derivation"].copy()
        if mode == "tampered":
            book["tables"][0]["sheets"][0]["cells"][0]["result"] = 1
    native_review.verify_derivation(book, body, marker, required=point["mode"] == "approve")
    return book["tables"][0]["sheets"][0]["cells"][0]["result"]


def execute(wiki, operation, point):
    if operation == "retire":
        command = OrganizationChange(action="剥奪", target="operator" if point["target"] == "self" else "other")
        preview = organization_changes.preview(wiki, command)
        delta = point["receipt"]
        receipt = (
            preview["receipt"]
            if not delta
            else organization_changes.digest(
                [
                    wiki.me,
                    command.model_dump(),
                    {"generation": 2 + delta, "groups": [], "documents": [], "references": 0},
                ]
            )
        )
        return organization_changes.apply(wiki, command, receipt)["actor"]
    if operation == "sheet":
        return check_sheet(point)
    revision = "r" + str(5 + point.get("revision", 0))
    if operation == "publish":
        return wiki.vote("doc", revision, True, 5 + point["sequence"])["published"]
    if operation == "grant":
        return wiki.access_vote(ACCESS, 4 + point["generation"], True)["status"]
    if operation == "revoke":
        return wiki.revoke_access(ACCESS, 4 + point["generation"])["status"]
    if operation == "read":
        row = wiki.read("doc", revision=revision)
        return [row["id"], row["sections"][0]["text"]]
    if operation == "revise":
        steps = ["project_leader" if point["route"] == "current" else "provider"]
        return wiki.revise("doc", CONTENT | {"expected": 5 + point["sequence"], "expected_route": steps})[
            "sequence"
        ]
    raise ValueError(operation)


def run_case(directory, monkeypatch, operation, point):
    monkeypatch.setenv("WIKI_DB", str(directory) + ".db")
    monkeypatch.setenv("WIKI_OBJECTS", str(directory))
    seed(operation, point)
    before, objects = snapshot(), object_snapshot()
    result = None
    status = 200
    try:
        with transaction(write=True) as db:
            wiki = Wiki(db, Objects(), point.get("role", "operator"), admin=operation == "retire")
            result = execute(wiki, operation, point)
    except Problem as exc:
        status = exc.code
    after, files = snapshot(), object_snapshot()
    changes = changed(before, after)
    keys = Counter(kind for kind, _ in changes)
    saved = {kind: row for (kind, key), (_, row) in after.items() if (kind, key) in changes}
    doc = saved.get("doc", {})
    target = doc.get("draft")
    return {
        "status": status,
        "result": result,
        "writes": dict(keys),
        "audit": sorted(after[key][1]["kind"] for key in changes if key[0] == "audit" and key in after),
        "pending": [item["id"] for item in wiki.pending],
        "objects": len(changed(objects, files)),
        "release": saved.get("outbox", {}).get("id"),
        "grant": saved.get("access", {}).get("status"),
        "other": saved.get("governance", {}).get("roles", {}).get("other"),
        "draft_saved": bool(target and target in files and target == saved.get("rev", {}).get("id")),
        "current": doc.get("published"),
        "vote": saved.get("rev", {}).get("status"),
    }


@pytest.mark.parametrize("operation", tuple(space.BOUNDS))
def test_business_decisions(tmp_path, monkeypatch, request, operation):
    """検証者は許可と拒否の全有限入力について実際の承認、取消、版と保存結果・送信待ちを独立の業務例と照合できる。"""
    from packages.tools.ci import decision_examples as examples

    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL"):
        monkeypatch.delenv(name, raising=False)
    table = space.analyze(operation, space.RULES[operation])
    assert not table["defects"]
    records = []
    for index, case in enumerate(table["decisions"]):
        point = case["input"]
        expected = examples.expected(operation, point)
        actual = run_case(tmp_path / str(index), monkeypatch, operation, point)
        mismatch = examples.difference(operation, point, expected, case["status"], actual)
        assert not mismatch, mismatch
        assert actual["status"] == expected["status"] == case["status"]
        assert actual["writes"] == expected["writes"]
        assert actual["pending"] == expected["pending"]
        assert actual["audit"] == expected["audit"]
        assert actual == expected
        records.append([point, case["status"], actual])
    assert len(records) == table["denominator"]
    request.node.user_properties.append(
        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))
    )

"""公開履歴の現在の編集権限、実公開、版所有を実HTTPと確定行で独立観測する。"""

import json
import re
from unittest.mock import patch

from packages.database.src.store import transaction
from packages.tools.testing.archive_policy96 import CONDITION, ROUTE, expected_cases, expected_status
from tests.lifecycle_policy96 import DOC, REV, STAMP, TRACE, audit_indexes, call, facts, seed
from tests.operations_policy96 import _snapshot

CURRENT, OLD, DRAFT, FOREIGN, MISSING = (digit * 32 for digit in "01234")
REVISION = {
    "current": CURRENT,
    "old": OLD,
    "unpublished": DRAFT,
    "foreign": FOREIGN,
    "missing": MISSING,
    "membership_lost": OLD,
    "audience_lost": OLD,
    "malformed": "bad-revision",
}


def archived_fixture(objects, scenario):
    seed("archive")
    objects.mkdir()
    with transaction(True) as db:
        document = db.get("doc", DOC)
        base = db.get("rev", REV)
        db.put("doc", document | {"published": CURRENT, "latest": DRAFT, "draft": DRAFT})
        for number, key in enumerate((OLD, CURRENT, DRAFT, FOREIGN), 1):
            db.put(
                "rev",
                base
                | {
                    "id": key,
                    "document": "foreign" if key == FOREIGN else DOC,
                    "number": number,
                    "status": "承認待ち" if key == DRAFT else "公開済み",
                },
            )
            if key != DRAFT:
                # FOREIGNは対象文書に古い誤った監査が残る場合も、rev.documentの照合で拒否する。
                db.record_audit(
                    {
                        "id": "y/doc/archive-" + key[:2],
                        "actor": "leader",
                        "time": STAMP,
                        "kind": "公開",
                        "trace": TRACE,
                        "document": DOC,
                        "revision": key,
                    }
                )
            (objects / key).write_text(
                json.dumps(
                    {
                        "sections": [{"heading": "固定版", "text": "本文-" + key}],
                        "attachments": [{"name": "private.txt", "data": "YWJj"}],
                    }
                )
            )
        db.record_audit(
            {
                "id": "y/doc/archive-missing",
                "actor": "leader",
                "time": STAMP,
                "kind": "公開",
                "trace": TRACE,
                "document": DOC,
                "revision": MISSING,
            }
        )
        if scenario == "membership_lost":
            row = db.get("group", "team")
            db.put("group", row | {"members": [name for name in row["members"] if name != "writer"]})
        if scenario == "audience_lost":
            row = db.get("group", "doc-audience")
            db.put("group", row | {"members": [name for name in row["members"] if name != "owner"]})


def replay(root, monkeypatch):
    rows = []
    with monkeypatch.context() as env:
        for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
            env.delenv(name, raising=False)
        env.setenv("ORIGIN_SECRET", "synthetic96")
        for (actor, scenario), allowed in expected_cases().items():
            directory = root / f"{actor}-{scenario}"
            directory.mkdir()
            db, objects = directory / "db.sqlite", directory / "objects"
            env.setenv("WIKI_DB", str(db))
            env.setenv("WIKI_OBJECTS", str(objects))
            archived_fixture(objects, scenario)
            before = _snapshot(db)
            attributes = facts(before, actor, "archive")
            version = REVISION[scenario]
            revision = before.get(("rev", version), (0, {}))[1]
            attributes["archive"] = {
                "valid": bool(re.fullmatch("[0-9a-f]{32}", version)),
                "published": any(
                    row["kind"] == "公開" and row["document"] == DOC and row["revision"] == version
                    for (kind, _), (_, row) in before.items()
                    if kind == "audit"
                ),
                "owned": revision.get("document") == DOC,
                "current": before["doc", DOC][1]["published"] == version,
            }

            def object_snapshot():
                return {p.name: p.read_bytes() for p in objects.iterdir()}

            originals = object_snapshot()
            with patch("boto3.client") as client:
                status, body = call(actor, "GET", "/api/documents/" + DOC + "/versions/" + version)
                client.assert_not_called()
            assert status == expected_status(actor, scenario), (actor, scenario, status, body)
            assert (status == 200) is allowed
            after = _snapshot(db)
            changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
            assert object_snapshot() == originals
            if allowed:
                assert body == {
                    "id": version,
                    "document": DOC,
                    "title": revision["title"],
                    "author": revision["author"],
                    "created": revision["created"],
                    "number": revision["number"],
                    "sections": json.loads(originals[version])["sections"],
                }
                event = {key for key in changed if key[0] == "audit"}
                assert len(event) == 1
                [key] = event
                row = after[key][1]
                assert row["actor"] == actor and row["kind"] == "公開履歴閲覧"
                assert row["document"] == DOC and row["revision"] == version
                assert changed == event | audit_indexes(event, before, after)
            else:
                assert not changed and "本文-" not in json.dumps(body) and "private.txt" not in json.dumps(body)
            rows.append(
                {
                    "actor": actor,
                    "scenario": scenario,
                    "operation": "archive",
                    "route": ROUTE,
                    "condition": CONDITION,
                    "expected": allowed,
                    "allowed": status == 200,
                    "status": status,
                    "facts": attributes,
                    "changed": sorted(key[0] for key in changed),
                    "objects": [],
                    "external_calls": 0,
                }
            )
    return rows

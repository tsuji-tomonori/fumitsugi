"""同一通知対象の公開版・作業版を、原本更新と権限取消の境界で照合する。"""

import hashlib
import json
import sqlite3

from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.backend.src.wiki import Wiki
from packages.database.src import store
from packages.database.src.objects import Objects as RevisionObjects
from packages.tools.testing.storage_trace import object_snapshot, snapshot
from tests.test_publication import doc, group


def notice_id(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode()).hexdigest()


def revise(wiki, document, title):
    return wiki.revise(
        document["id"],
        {
            "title": title,
            "expected": document["sequence"],
            "sections": [{"heading": "合成", "text": title}],
            "attachments": [],
        },
    )


def check_coherence(monkeypatch, tmp_path):
    path = tmp_path / "notice-coherence125.db"
    monkeypatch.setenv("WIKI_DB", str(path))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "notice-coherence125-objects"))
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    with store.transaction(True) as db:
        owner = Wiki(db, RevisionObjects(), "owner", admin=True)
        scope = group(owner, "部署", name="当初閲覧範囲", members=["approver"])
        restricted = group(owner, "部署", name="変更後閲覧範囲")
        project = group(owner, leaders=["owner", "approver"])
        current = revise(owner, doc(owner, project, viewers=[scope["id"]]), "旧公開版")
        key, public_revision = current["id"], current["published"]
        db.put("notice", {"id": public_revision, "document": key})
        configured = owner.document({**current, "steps": ["project_leader"], "expected": current["sequence"]}, key)
        first = revise(owner, configured, "新承認待ち")
        assert first["published"] == public_revision and first["draft"] != public_revision
    with sqlite3.connect(path) as conn:
        assert conn.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
    monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("approver", False, False))

    def expected(title, sequence, *, read=False):
        return {
            "items": [
                {
                    "id": notice_id("approver", "公開承認依頼", notice_id(key, sequence)),
                    "kind": "公開承認依頼",
                    "title": title,
                    "target": key,
                    "action": True,
                    "read": False,
                },
                {
                    "id": notice_id("approver", "公開", public_revision),
                    "kind": "公開",
                    "title": "旧公開版",
                    "target": key,
                    "action": False,
                    "read": read,
                },
            ],
            "unread": 1 if read else 2,
            "pending": 1,
        }

    def clean_read(http, result):
        before, files = snapshot(), object_snapshot()
        response = http.get("/api/messages")
        assert response.status_code == 200 and response.json() == result
        assert snapshot() == before and object_snapshot() == files
        return response.content

    def stale_read(http, key):
        before, files = snapshot(), object_snapshot()
        result = http.put("/api/messages/" + key + "/read")
        assert result.status_code == 404 and result.json() == {"detail": "対象の通知がありません。"}
        assert snapshot() == before and object_snapshot() == files

    def at_boundary(http, changes):
        original = store.Store.read_stamp
        writer_results = []
        stamp_checks = []

        def stamp(db):
            observed = original(db)
            stamp_checks.append(observed)
            index = len(stamp_checks) - 1
            if index < len(changes):
                with store.transaction(True) as independent:
                    changes[index](Wiki(independent, RevisionObjects(), "owner", admin=True))
                writer_results.append((snapshot(), object_snapshot()))
            return observed

        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "read_stamp", stamp)
            response = http.get("/api/messages")
        assert len(stamp_checks) == 2 and len(writer_results) == len(changes)
        assert all(("doc", key) in receipt for receipt in stamp_checks)
        assert stamp_checks[0][("doc", key)] != stamp_checks[1][("doc", key)]
        assert (snapshot(), object_snapshot()) == writer_results[-1]
        return response

    def new_version(title):
        def change(wiki):
            revise(wiki, wiki.row("doc", key), title)

        return change

    def change_scope(wiki):
        old = wiki.row("doc", key)
        wiki.document({**old, "viewers": [restricted["id"]], "expected": old["sequence"]}, key)

    with TestClient(app) as http:
        pair = expected("新承認待ち", first["sequence"])
        original_bytes = clean_read(http, pair)
        assert len({row["id"] for row in pair["items"]}) == 2
        old_action, published_notice = [row["id"] for row in pair["items"]]
        before, files = snapshot(), object_snapshot()
        marked = http.put("/api/messages/" + published_notice + "/read")
        read_pair = expected("新承認待ち", first["sequence"], read=True)
        assert marked.status_code == 200 and marked.json() == read_pair
        after = snapshot()
        assert after.keys() - before.keys() == {("read-receipt", published_notice)}
        assert all(after[k] == before[k] for k in before)
        assert object_snapshot() == files
        read_bytes = clean_read(http, read_pair)

        # Feed was computed with the old sequence. The writer changes it before refresh.
        second = at_boundary(http, [new_version("再提出版")])
        current_pair = expected("再提出版", first["sequence"] + 1, read=True)
        assert second.status_code == 200 and second.json() == current_pair
        assert second.content == clean_read(http, current_pair)
        stale_read(http, old_action)

        # Two modifications across both allowed snapshots are rejected, never mixed.
        unstable = at_boundary(http, [new_version("変更1"), new_version("変更2")])
        assert unstable.status_code == 409 and unstable.json() == {
            "detail": "一覧の内容が変わりました。再取得してください。"
        }
        latest_pair = expected("変更2", first["sequence"] + 3, read=True)
        clean_read(http, latest_pair)
        newest_action = latest_pair["items"][0]["id"]

        # Scope removed while the two-source notification feed is in flight.
        removed = at_boundary(http, [change_scope])
        empty = {"items": [], "unread": 0, "pending": 0}
        assert removed.status_code == 200 and removed.json() == empty
        assert removed.content == clean_read(http, empty)
        for stale in (old_action, newest_action, published_notice):
            stale_read(http, stale)
        assert http.get("/api/documents/" + key).status_code == 404

    return {
        "both_public_and_draft": True,
        "unique_ordered_notifications": 2,
        "first_response_bytes": len(original_bytes),
        "read_response_bytes": len(read_bytes),
        "revised_response_bytes": len(second.content),
        "sequence_rebuilt": 200,
        "double_sequence_change": 409,
        "scope_revoked": 200,
        "stale_read_404": 4,
        "reader_side_effects": 0,
        "writer_snapshot_preserved": True,
        "synthetic_sqlite_wal": True,
    }

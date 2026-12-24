"""PUB-035の合成HTTP・非同期処理を物理行まで照合する。"""

import json

from packages.backend.src import worker
from packages.backend.src.api import app, principal
from packages.database.src import store
from packages.tools.testing.storage_trace import Observer, object_snapshot, snapshot


def trace_publication(client, monkeypatch, tmp_path):
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "storage-trace.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "storage-trace-objects"))
    for name in ("BODY_BUCKET", "DSQL_HOST", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    app.dependency_overrides[principal] = lambda: ("owner", False, True)
    project = client.post(
        "/api/groups", json={"kind": "プロジェクト", "name": "照合の対象", "leaders": ["owner", "lead"]}
    )
    assert project.status_code == 201
    project = project.json()["id"]
    other = client.post("/api/groups", json={"kind": "プロジェクト", "name": "対象外", "leaders": ["owner"]})
    assert other.status_code == 201
    unrelated = client.post("/api/documents", json={"project": other.json()["id"]})
    assert unrelated.status_code == 201
    created = client.post("/api/documents", json={"project": project, "steps": ["person/lead"]})
    assert created.status_code == 201
    key = created.json()["id"]
    path = "/api/documents/" + key
    common = {("group", project), ("policy", "workflow"), ("doc", key)}
    draft = {"expected": 1, "title": "照合用の合成文書", "sections": [{"heading": "概要", "text": "合成本文"}]}
    observer = Observer(monkeypatch)
    receipts = {}

    def audit_rows(before, after, expected_events, actor, revision):
        rows = {
            pair: value[1]
            for pair, value in after.items()
            if pair not in before and pair[0] == "audit" and value[1]["document"] == key
        }
        assert sorted(v["kind"] for v in rows.values()) == sorted(expected_events)
        assert all(v["actor"] == actor and v["revision"] == revision for v in rows.values())
        expected = set(rows)
        for row in rows.values():
            # 監査本体から独立に要求ID索引キーを構成。対象以外の索引を許可行に加えない。
            identifier = row["trace"].replace("-", "") + "/" + row["id"].removeprefix("y/")
            pair = ("audit-trace", identifier)
            assert pair not in before and after[pair] == (1, {"id": identifier, "event": row["id"]})
            expected.add(pair)
        return expected

    before = snapshot()
    objects_before = object_snapshot()
    with observer.capture():
        accepted = client.post(path + "/revisions", json=draft)
    assert accepted.status_code == 201
    revision = accepted.json()["draft"]
    assert accepted.json()["published"] is None
    after = snapshot()
    receipts["submit"] = observer.receipt(
        before, after, common | {("rev", revision)} | audit_rows(before, after, ["保存"], "owner", revision)
    )
    obj = object_snapshot()
    assert set(obj) == set(objects_before) | {revision}
    assert all(obj[name] == content for name, content in objects_before.items())
    assert json.loads(obj[revision])["sections"] == draft["sections"]
    assert after["doc", key][1]["sequence"] == 2
    assert after["doc", key][1]["draft"] == revision
    assert after["rev", revision][1]["status"] == "承認待ち"

    before = snapshot()
    with observer.capture():
        stale = client.post(path + "/revisions", json=draft)
    assert stale.status_code == 409
    receipts["stale"] = observer.receipt(before, snapshot(), set(), rollback=True)
    assert object_snapshot() == obj

    vote = {"expected": 2, "revision": revision, "accept": True}
    before = snapshot()
    with observer.capture():
        denied = client.post(path + "/votes", json=vote)
    assert denied.status_code == 403
    # 自己承認の拒否より前に実行された競合防止のUPDATEはロールバックしなければならない。
    receipts["denied"] = observer.receipt(
        before, snapshot(), set(), rollback=True, attempted={("group", project), ("policy", "workflow")}
    )
    assert object_snapshot() == obj

    app.dependency_overrides[principal] = lambda: ("lead", False, False)
    before = snapshot()
    with observer.capture():
        approved = client.post(path + "/votes", json=vote)
    assert approved.status_code == 200
    after = snapshot()
    receipts["approve"] = observer.receipt(
        before,
        after,
        common
        | {("rev", revision), ("outbox", revision)}
        | audit_rows(before, after, ["承認", "公開"], "lead", revision),
    )
    assert after["doc", key][1]["published"] == revision
    assert after["doc", key][1]["draft"] is None
    assert after["rev", revision][1]["status"] == "公開済み"
    assert after["outbox", revision][1]["document"] == key
    assert object_snapshot() == obj

    event = {"Records": [{"messageId": "trace-97", "body": revision}]}
    before = snapshot()
    original = store.Store.put

    def interrupted(db, kind, row):
        result = original(db, kind, row)
        if kind == "index":
            raise TimeoutError("索引の中断")
        return result

    with monkeypatch.context() as patch:
        patch.setattr(store.Store, "put", interrupted)
        with observer.capture():
            failed = worker.consume(event, None)
    assert failed == {"batchItemFailures": [{"itemIdentifier": "trace-97"}]}
    receipts["worker-interrupt"] = observer.receipt(
        before, snapshot(), set(), rollback=True, attempted={("index", revision)}
    )
    assert object_snapshot() == obj
    with observer.capture():
        done = worker.consume(event, None)
    assert done == {"batchItemFailures": []}
    after = snapshot()
    receipts["worker"] = observer.receipt(
        before, after, {("index", revision), ("notice", revision), ("outbox", revision)}
    )
    assert after["index", revision][1]["sections"] == draft["sections"]
    assert after["notice", revision][1]["document"] == key
    assert ("outbox", revision) not in after
    assert object_snapshot() == obj
    with observer.capture():
        duplicate = worker.consume(event, None)
    assert duplicate == {"batchItemFailures": []}
    receipts["duplicate"] = observer.receipt(after, snapshot(), set())
    assert object_snapshot() == obj
    return receipts


def migration_resume(monkeypatch, tmp_path, expected_error):
    """SQLの権限文はスタブ、物理DDLと既存行は別のSQLite接続で確認する。"""
    import sqlite3

    path = tmp_path / "legacy-migration.db"
    original = ("doc", "legacy", 7, '{"id":"legacy","sequence":6,"published":"v1"}')
    with sqlite3.connect(path) as db:
        db.execute(store.SCHEMA)
        db.execute("INSERT INTO entries VALUES(?,?,?,?)", original)

    class Result:
        def __init__(self, found):
            self.found = found

        def fetchone(self):
            return (1,) if self.found else None

    class Migration:
        role = False
        failed = False
        permission = False
        members = set()
        calls = []

        def __enter__(self):
            self.connection = sqlite3.connect(path, autocommit=True)
            return self

        def __exit__(self, *_):
            self.connection.close()

        def execute(self, sql):
            self.calls.append(sql)
            if sql == store.SCHEMA:
                return self.connection.execute(sql)
            if sql == "SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'":
                return Result(self.role)
            if sql == "CREATE ROLE fumitsugi_app WITH LOGIN":
                assert not self.role
                self.role = True
            elif sql == "GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app":
                if not self.failed:
                    self.failed = True
                    raise TimeoutError("権限付与が一時停止した")
                self.permission = True
            elif sql in grants:
                assert self.role
                self.members.add(sql)
            else:
                raise AssertionError("未登録の移行SQL")

    roles = ("arn:aws:iam::111111111111:role/Application", "arn:aws:iam::111111111111:role/Cleanup")
    grants = {f"AWS IAM GRANT fumitsugi_app TO '{role}'" for role in roles}
    monkeypatch.setenv("APP_ROLE", roles[0])
    monkeypatch.setenv("CLEANUP_ROLE", roles[1])
    migration = Migration()
    monkeypatch.setattr(store, "connect", lambda admin: migration)

    def existing():
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
            return db.execute("SELECT kind,id,version,payload FROM entries").fetchall()

    with expected_error(TimeoutError):
        worker.migrate({}, None)
    assert existing() == [original]
    assert migration.role and not migration.permission and migration.members == grants
    assert worker.migrate({}, None) == {"migrated": True}
    assert existing() == [original]
    assert migration.role and migration.permission and migration.members == grants
    assert migration.calls.count(store.SCHEMA) == 2
    assert migration.calls.count("CREATE ROLE fumitsugi_app WITH LOGIN") == 1
    assert all(migration.calls.count(sql) == 2 for sql in grants)
    return {
        "ddl_attempts": 2,
        "role_creations": 1,
        "iam_grants": len(grants),
        "failure_seen": migration.failed,
        "permission_after_retry": migration.permission,
        "preserved_rows": len(existing()),
    }


def unreferenced(db, revisions):
    """障害試験で保存した候補のうち、DBに参照が残らないものを照合する。"""
    candidates = set(revisions)
    for kind in ("rev", "index", "outbox", "notice"):
        candidates.difference_update(row["id"] for row in db.rows(kind))
    for record in db.rows("doc"):
        candidates.difference_update(record.get(key) for key in ("draft", "published", "latest"))
    return candidates

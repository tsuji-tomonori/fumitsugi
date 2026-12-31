import io
from unittest.mock import MagicMock

import pytest

from packages.backend.src import worker
from packages.database.src import store
from packages.database.src.objects import Objects as RevisionObjects


def test_store_concurrency(tmp_path, monkeypatch, expected_error):
    """同時更新や重複登録を拒否し途中の変更をロールバックする。"""
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    with store.transaction(True) as db:
        db.put("g", {"id": "one"})
    with expected_error(store.Conflict), store.transaction(True) as db:
        db.put("g", {"id": "one"})
    with expected_error(store.Conflict), store.transaction(True) as db:
        db.get("g", "one")
        db.versions["g", "one"] = 9
        db.put("g", {"id": "one"})
    with expected_error(ValueError), store.transaction(True) as db:
        db.put("g", {"id": "two"})
        raise ValueError()
    with store.transaction() as db:
        assert db.rows("g") == [{"id": "one"}]
        db.renew_read()
        assert not db.versions and not db.lookup
        assert db.get("g", "one") == {"id": "one"}


def test_aws_adapters(monkeypatch):
    """本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。"""
    import boto3
    import psycopg

    cloud = MagicMock()
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: cloud)
    monkeypatch.setenv("BODY_BUCKET", "documents")
    repo = RevisionObjects()
    repo.save("version", {"body": "本文"})
    saved = cloud.put_object.call_args.kwargs
    assert (saved["Key"], saved["IfNoneMatch"]) == ("revisions/version", "*")
    data = io.BytesIO(saved["Body"])
    cloud.get_object.return_value = {"Body": data}
    assert repo.read("version") == {"body": "本文"}
    assert data.closed
    monkeypatch.setenv("DSQL_HOST", "endpoint")
    monkeypatch.setattr(psycopg, "connect", lambda **params: params)
    assert store.connect()["user"] == "fumitsugi_app"
    assert store.connect(True)["sslmode"] == "verify-full"
    cloud.generate_db_connect_auth_token.assert_called_once_with(Hostname="endpoint")
    cloud.generate_db_connect_admin_auth_token.assert_called_once_with(Hostname="endpoint")
    conn = MagicMock()
    store.Store(conn).renew_read()
    conn.rollback.assert_called_once()
    store.Store(conn).sql("select x where id=?", ("x",))
    conn.execute.assert_called_once_with("select x where id=%s", ("x",))


def test_migration(monkeypatch, expected_error, tmp_path, request):
    """移行は許可した実行ロールだけに再実行可能な権限を付ける。"""
    db = MagicMock()
    monkeypatch.setattr(store, "connect", lambda admin: db)
    monkeypatch.setenv("APP_ROLE", "invalid")
    with expected_error(ValueError):
        worker.migrate({}, None)
    monkeypatch.setenv("APP_ROLE", "arn:aws:iam::111111111111:role/Fumitsugi")
    conn = db.__enter__.return_value
    conn.execute.return_value.fetchone.side_effect = [None, (1,)]
    assert worker.migrate({}, None)["migrated"]
    assert worker.migrate({}, None)["migrated"]
    statements = [call.args[0] for call in conn.execute.call_args_list]
    assert statements.count("CREATE ROLE fumitsugi_app WITH LOGIN") == 1
    assert all("ON SCHEMA public" not in sql for sql in statements)
    assert statements.count("GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app") == 2

    import json

    from tests.storage_trace97 import migration_resume

    with monkeypatch.context() as patch:
        receipt = migration_resume(patch, tmp_path, expected_error)
    assert receipt == {
        "ddl_attempts": 2,
        "role_creations": 1,
        "iam_grants": 2,
        "failure_seen": True,
        "permission_after_retry": True,
        "preserved_rows": 1,
    }
    request.node.user_properties.append(("storage_migration97", json.dumps(receipt, sort_keys=True)))


def test_worker_retries(monkeypatch, expected_error):
    """索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。"""
    import hashlib
    import json
    from contextlib import contextmanager
    from types import SimpleNamespace

    import boto3

    from packages.backend.src import native_evidence, native_review, outbox, spreadsheet
    from packages.backend.src.event_log import Failure, Operation
    from tests.test_native_evidence import fixture_book
    from tests.test_native_spreadsheets import payload

    calls, events, sent, emitted = [], [], [], []
    records = {}

    class DB:
        def get(self, kind, key):
            return records.get((kind, key))

        def rows(self, kind):
            return [row for (category, _), row in records.items() if category == kind]

        def put(self, kind, row):
            records[(kind, row["id"])] = row
            calls.append(("put", kind, row["id"]))

        def remove(self, kind, key):
            records.pop((kind, key), None)
            calls.append(("remove", kind, key))

    db = DB()

    @contextmanager
    def transaction(write=False):
        assert write is True
        events.append("begin")
        try:
            yield db
        except Exception:
            events.append("failure")
            raise
        else:
            events.append("commit")

    def send_message(**values):
        sent.append(values)
        if values["MessageBody"] == "broken":
            raise OSError("synthetic queue failure")

    def sqs(service, **kwargs):
        assert service == "sqs" and kwargs["config"].connect_timeout == 1
        return SimpleNamespace(send_message=send_message)

    monkeypatch.setattr(boto3, "client", sqs)
    monkeypatch.setattr(outbox, "transaction", transaction)
    monkeypatch.setattr(outbox, "emit", lambda *values: emitted.append(values))
    monkeypatch.delenv("QUEUE_URL", raising=False)
    outbox.dispatch([{"id": "none", "trace": "trace"}])
    outbox.recover()
    assert sent == [] and events == []
    monkeypatch.setenv("QUEUE_URL", "synthetic://queue")
    outbox.dispatch([{"id": "ok", "trace": "trace-a"}, {"id": "broken", "trace": "trace-b"}])
    assert [s["MessageBody"] for s in sent] == ["ok", "broken"]
    assert sent[0] == {
        "QueueUrl": "synthetic://queue",
        "DelaySeconds": 60,
        "MessageBody": "ok",
        "MessageAttributes": {"trace": {"DataType": "String", "StringValue": "trace-a"}},
    }
    assert emitted == [(Operation.PUBLICATION, 503, Failure.ASYNC)]
    monkeypatch.setattr(outbox.time, "time", lambda: 1000)
    outbox.recover()
    assert events == ["begin", "commit"] and calls == []
    for job in (
        {"id": "b", "retry_at": 900, "trace": "b"},
        {"id": "a", "retry_at": 900, "trace": "a"},
        {"id": "later", "retry_at": 1100, "trace": "later"},
    ):
        records["outbox", job["id"]] = job
    delivered = []

    def after_commit(jobs):
        assert events[-1] == "commit"
        delivered.extend(j["id"] for j in jobs)

    monkeypatch.setattr(outbox, "dispatch", after_commit)
    outbox.recover()
    outbox.recover()
    outbox.recover()
    assert delivered == ["a", "b"] and {row["id"]: row["retry_at"] for row in db.rows("outbox")} == {
        "a": 1300,
        "b": 1300,
        "later": 1100,
    }
    assert calls == [("put", "outbox", "a"), ("put", "outbox", "b")]
    with monkeypatch.context() as isolate:
        isolate.setattr(db, "rows", lambda _: (_ for _ in ()).throw(OSError("db unavailable")))
        outbox.recover()
    assert events[-1] == "failure" and emitted[-1] == (Operation.PUBLICATION, 503, Failure.ASYNC)
    assert delivered == ["a", "b"]

    # 同じworkerを実行し、版の公開状態・原本の検証・索引/通知/再送待ちの操作順を確認する。
    records.clear()
    calls.clear()
    requests = []
    document = "a" * 32
    book = spreadsheet.Workbook.model_validate(fixture_book(document, 3500)).model_dump()
    content = payload({"id": document, "sequence": 1}, book)
    receipt = native_review.derivation_receipt(book)
    bodies = {
        "plain": {"sections": [{"heading": "手順", "text": "旧本文"}]},
        "native": {"sections": content["sections"], "spreadsheet": book, "native_derivation": receipt},
        "unverified": {"sections": content["sections"], "spreadsheet": book},
        "failure": {"sections": [{"heading": "失敗", "text": "未確定"}]},
    }
    for key in ("plain", "native", "unverified", "failure"):
        target = document if key in {"native", "unverified"} else "doc-" + key
        if key != "unverified":
            records["doc", target] = {"id": target, "published": key}
        records["outbox", key] = {"id": key, "document": target}
    records["outbox", "stale"] = {"id": "stale", "document": "doc-plain"}
    records["outbox", "missing-doc"] = {"id": "missing-doc", "document": "absent"}
    for key in ("plain", "failure"):
        records["rev", key] = {"id": key, "document": "doc-" + key}
    for key in ("native", "unverified"):
        records["rev", key] = {"id": key, "document": document, "spreadsheet_digest": spreadsheet.digest(book)}
    records["rev", "native"]["native_derivation"] = receipt
    monkeypatch.setattr(worker, "transaction", transaction)
    monkeypatch.setattr(worker, "Objects", lambda: SimpleNamespace(read=lambda key: bodies[key]))
    monkeypatch.setattr(worker, "model_used", SimpleNamespace(get=lambda: "合成モデル"))

    def vectors(texts, prefix):
        requests.append((texts, prefix))
        if texts == ["失敗 未確定"]:
            raise OSError("synthetic encoder failure")
        return [[1, 0]]

    monkeypatch.setattr(worker, "vectors", vectors)
    worker.process("not-queued")
    assert calls == [] and requests == []
    worker.process("stale")
    worker.process("missing-doc")
    assert calls == [("remove", "outbox", "stale"), ("remove", "outbox", "missing-doc")]
    calls.clear()
    worker.process("plain")
    assert calls == [("put", "index", "plain"), ("put", "notice", "plain"), ("remove", "outbox", "plain")]
    assert records["index", "plain"] == {
        "id": "plain",
        "sections": bodies["plain"]["sections"],
        "model_embeddings": [[1, 0]],
        "encoder": "合成モデル",
    }
    assert records["notice", "plain"] == {"id": "plain", "document": "doc-plain"}
    calls.clear()
    worker.process("native")
    assert calls == [("put", "index", "native"), ("put", "notice", "native"), ("remove", "outbox", "native")]
    indexed = records["index", "native"]
    projected = list(native_evidence.projections(book))
    raw = b"".join(
        json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode() + b"\n"
        for item in projected
    )
    assert indexed["native_source"] == receipt
    assert indexed["native_projection"] == {
        "version": 1,
        "count": len(projected),
        "digest": hashlib.sha256(raw).hexdigest(),
    }
    assert requests[-1][1] == "検索文書: " and not any("<!--" in text for text in requests[-1][0])
    records["doc", document]["published"] = "unverified"
    worker.process("unverified")
    assert records["index", "unverified"]["native_source"] is None
    assert records["index", "unverified"]["native_projection"] == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    }
    calls.clear()
    with expected_error(OSError, match="encoder failure"):
        worker.process("failure")
    assert events[-1] == "failure" and calls == [] and ("outbox", "failure") in records
    assert ("index", "failure") not in records and ("notice", "failure") not in records

    def process(key):
        if key == "unavailable":
            raise OSError()

    monkeypatch.setattr(worker, "process", process)
    response = worker.consume({"Records": [{"messageId": x, "body": x} for x in ["ok", "unavailable"]]}, None)
    assert response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}]


def test_document_listing_query_budget(wiki):
    """800件を超える公開文書と閲覧申請を複数の一括照会で読み、文書数に比例する個別SQLを防ぐ。"""
    team = {
        "id": "team",
        "kind": "プロジェクト",
        "name": "共有",
        "parent": None,
        "leaders": ["owner"],
        "members": [],
        "viewers": [],
        "steps": [],
    }
    wiki.db.put("group", team)
    for i in range(805):
        doc = {
            "id": f"d{i}",
            "project": "team",
            "owner": "author",
            "viewers": [],
            "published": f"r{i}",
            "draft": None,
            "steps": [],
            "request_access": True,
        }
        wiki.db.put("doc", doc)
        wiki.db.put("rev", {"id": f"r{i}", "document": doc["id"], "title": f"手順{i}", "number": 1})
    wiki.me = "reader"
    statements = []
    wiki.db.conn.set_trace_callback(statements.append)
    rows = wiki.listing()
    wiki.db.conn.set_trace_callback(None)
    selects = [sql for sql in statements if sql.startswith("SELECT ")]
    assert len(rows) == 805 and all(row["requires_request"] for row in rows)
    assert len(selects) <= 11, len(selects)
    plan = wiki.db.sql(
        "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id IN (?,?)",
        ("rev", "r1", "r2"),
    ).fetchall()
    assert any("INDEX" in row[-1] and "kind=? AND id=?" in row[-1] for row in plan)


def test_document_audit_scale():
    """旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。"""
    from packages.tools.testing.audit_scale import measure

    result = measure(2000)
    assert result["returned"] == 2 and result["vm_steps_under"] <= 600


def test_store_records(tmp_path, monkeypatch):
    """運用担当者は旧版・新版の監査を文書別に取得でき、削除したレコードのキャッシュを再利用しない。"""
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "store"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    with store.transaction(write=True) as db:
        ids = ["old-1", "old-2", "z/doc/3", "z/other/4"]
        for key, document in zip(ids, ["doc", "other", "doc", "other"], strict=True):
            db.put("audit", {"id": key, "document": document})
        assert {row["id"] for row in db.document_audit("doc")} == {ids[0], ids[2]}
        for kind in ("policy", "ordinary"):
            assert db.get(kind, "one") is None
            db.put(kind, {"id": "one"})
            db.put(kind, {"id": "one", "edited": True})
            assert db.get(kind, "one")["edited"]
            db.remove(kind, "one")
            assert db.get(kind, "one") is None
    objects = RevisionObjects()
    objects.save("one", {"title": "本文"})
    assert objects.read("one") == {"title": "本文"}


def test_lifecycle_cleanup(wiki, expected_error, monkeypatch):
    """後片付けは全対象の実行名・所有者・閲覧範囲・版一覧を事前検証し、別組織・通常文書を保持する。"""
    from packages.backend.src.verification_cleanup import cleanup

    db = wiki.db
    marker = "FT-" + "a" * 32
    db.put("group", {"id": "all", "name": marker + "-閲覧", "leaders": ["owner"], "members": ["reader", "lead"]})
    project = {
        "id": "project",
        "name": marker + "-執筆",
        "leaders": ["owner", "lead"],
        "members": [],
        "viewers": ["all"],
    }
    db.put("group", project)
    db.put("group", {"id": "keep", "name": "通常のプロジェクト"})
    doc = {"id": "doc", "project": "project", "owner": "owner", "viewers": ["all"], "published": "revision"}
    db.put("doc", doc)
    db.put("doc", {"id": "keep", "project": "keep"})
    db.put("rev", {"id": "revision", "document": "doc", "author": "owner", "title": marker})
    removed = []
    with expected_error(ValueError):
        cleanup(db, marker, ["owner", "different", "reader"], removed.append)
    assert not removed and db.get("doc", "doc") == doc
    cleanup(db, marker, ["owner", "lead", "reader"], removed.append)
    assert removed == ["revision"] and db.get("doc", "doc") is None and db.get("rev", "revision") is None
    assert db.get("group", "all") is None and db.get("group", "keep") and db.get("doc", "keep")

    # Lambda入口は実クラウドを使わず、名前・版・主体・原本キーを厳格に証明した後だけ削除を許す。
    from contextlib import contextmanager
    from copy import deepcopy

    import boto3

    from packages.backend.src import verification_cleanup

    valid_revision = "b" * 32
    actors = ["owner", "lead", "reader"]
    groups = [
        {"id": "all", "name": marker + "-閲覧", "leaders": ["owner"], "members": ["lead", "reader"]},
        project,
        {"id": "keep", "name": "通常の組織"},
    ]
    docs = [doc | {"published": valid_revision}, {"id": "keep", "project": "keep"}]
    revisions = [{"id": valid_revision, "document": "doc", "author": "owner", "title": marker}]
    deleted, bodies = [], []

    class CleanupDB:
        def __init__(self):
            self.groups, self.docs, self.revisions = deepcopy((groups, docs, revisions))
            self.events = [
                {"id": "audit-own", "document": "doc", "actor": "owner"},
                {"id": "audit-other", "document": "keep"},
            ]

        def rows(self, kind):
            return {"doc": self.docs, "group": self.groups}[kind]

        def get(self, kind, key):
            assert kind == "rev"
            return next((r for r in self.revisions if r["id"] == key), None)

        def document_audit(self, key):
            return [row for row in self.events if row["document"] == key]

        def remove(self, kind, key):
            deleted.append((kind, key))

    for mutation, failure in (
        (lambda d: d.groups.append(d.groups[0].copy()), "重複"),
        (lambda d: d.groups[0].update(members=["lead"]), "閲覧グループ"),
        (lambda d: d.groups.pop(0), "プロジェクト"),
        (lambda d: d.groups[1].update(members=["other"]), "プロジェクト"),
        (lambda d: d.docs[0].update(owner="other"), "所有者"),
        (lambda d: d.revisions.clear(), "検証版"),
        (lambda d: d.revisions[0].update(title="普通の文書"), "検証版"),
    ):
        fixture = CleanupDB()
        mutation(fixture)
        with expected_error(ValueError, match=failure):
            cleanup(fixture, marker, actors, bodies.append)
        assert deleted == [] and bodies == []
    fixture = CleanupDB()
    fixture.groups.pop(1)
    # 執筆グループが消えていても、別文書が閲覧グループを参照する限り削除しない。
    with expected_error(ValueError, match="別の文書"):
        cleanup(fixture, marker, actors, bodies.append)
    assert deleted == [] and bodies == []
    fixture.docs.pop(0)
    cleanup(fixture, marker, actors, bodies.append)
    assert deleted == [("group", "all")] and bodies == []
    deleted.clear()
    fixture = CleanupDB()
    cleanup(fixture, marker, actors, bodies.append)
    import hashlib

    expected_access = hashlib.sha256(b"doc/reader").hexdigest()
    assert bodies == [valid_revision]
    assert deleted == [(kind, valid_revision) for kind in ("outbox", "notice", "index", "rev")] + [
        ("audit", "audit-own"),
        ("access", expected_access),
        ("doc", "doc"),
        ("group", "all"),
        ("group", "project"),
    ]
    deleted.clear()
    bodies.clear()
    names = [f"fumitsugi-e2e-1-1-{i:032x}@example.invalid" for i in range(3)]
    cognito, bucket = MagicMock(), MagicMock()
    identities = dict(zip(names, actors, strict=True))
    cognito.admin_get_user.side_effect = lambda **values: {
        "UserAttributes": [{"Name": "sub", "Value": identities[values["Username"]]}]
    }
    prefix = "revisions/" + valid_revision
    paginator = bucket.get_paginator.return_value
    paginator.paginate.return_value = [
        {"Versions": [{"Key": prefix, "VersionId": "one"}, {"Key": prefix + "-other", "VersionId": "neighbor"}]},
        {"DeleteMarkers": [{"Key": prefix, "VersionId": "two"}]},
    ]
    endpoints = []

    def cloud(service, **kwargs):
        endpoints.append(service)
        assert kwargs["config"].read_timeout == 4
        return {"cognito-idp": cognito, "s3": bucket}[service]

    @contextmanager
    def transaction(write=False):
        assert write is True
        yield fixture

    monkeypatch.setattr(boto3, "client", cloud)
    monkeypatch.setattr(verification_cleanup, "transaction", transaction)
    monkeypatch.setenv("POOL", "synthetic-pool")
    monkeypatch.setenv("BODY_BUCKET", "synthetic-bucket")
    event = {"marker": marker, "users": names}
    with expected_error(ValueError, match="実行が不正"):
        verification_cleanup.handler(event | {"marker": "unsafe"}, None)
    with expected_error(ValueError, match="実行が不正"):
        verification_cleanup.handler(event | {"users": names[:2]}, None)
    assert endpoints == []
    with expected_error(ValueError, match="検証利用者"):
        verification_cleanup.handler(event | {"users": ["ordinary", *names[1:]]}, None)
    assert cognito.admin_get_user.call_count == 0
    with expected_error(ValueError, match="検証利用者"):
        verification_cleanup.handler(event | {"users": [names[0], names[0], names[2]]}, None)
    with expected_error(ValueError, match="検証利用者"):
        verification_cleanup.handler(event | {"users": [*names[:2], names[2].replace("-1-1-", "-2-1-")]}, None)
    assert cognito.admin_get_user.call_count == 0
    identities[names[-1]] = actors[0]
    with expected_error(ValueError, match="独立した検証利用者"):
        verification_cleanup.handler(event, None)
    assert bucket.delete_object.call_count == 0 and deleted == []
    identities[names[-1]] = actors[-1]
    fixture = CleanupDB()
    fixture.docs[0]["published"] = "unsafe"
    fixture.revisions[0]["id"] = "unsafe"
    with expected_error(ValueError, match="版の形式が不正"):
        verification_cleanup.handler(event, None)
    assert bucket.delete_object.call_count == 0 and deleted == []
    fixture = CleanupDB()
    assert verification_cleanup.handler(event, None) == {"removed": True}
    paginator.paginate.assert_called_once_with(Bucket="synthetic-bucket", Prefix=prefix)
    assert [call.kwargs for call in bucket.delete_object.call_args_list] == [
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "one"},
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "two"},
    ]
    assert ("doc", "doc") in deleted and ("audit", "audit-own") in deleted
    assert (
        ("doc", "keep") not in deleted
        and ("group", "keep") not in deleted
        and ("audit", "audit-other") not in deleted
    )


def test_cleanup_preflight_and_restart(tmp_path, monkeypatch, expected_error, request):
    """片付け対象全件の不整合・版一覧異常・DB操作失敗は外部削除0、部分削除とcommit失敗は未完として残し、同一主体の再実行で残分だけを消す。"""
    import hashlib
    from contextlib import contextmanager
    from copy import deepcopy

    import boto3

    from packages.backend.src import verification_cleanup as cleanup

    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "cleanup.db"))
    monkeypatch.setenv("POOL", "synthetic-pool-416")
    monkeypatch.setenv("BODY_BUCKET", "synthetic-bucket-416")
    marker = "FT-" + "a" * 32
    actors = ["owner", "lead", "reader"]
    names = [f"fumitsugi-e2e-4-1-{i:032x}@example.invalid" for i in range(3)]
    event = {"marker": marker, "users": names}
    revisions = ("a" * 32, "b" * 32)
    unrelated = "c" * 32
    objects = {}
    deletes, listings = [], []
    neighbor = ("revisions/" + revisions[0] + "-neighbor", "normal-original")
    keep = ("revisions/" + unrelated, "normal-original")

    def seed():
        with store.transaction(write=True) as db:
            db.put(
                "group",
                {"id": "audience", "name": marker + "-閲覧", "leaders": ["owner"], "members": ["lead", "reader"]},
            )
            db.put(
                "group",
                {
                    "id": "project",
                    "name": marker + "-執筆",
                    "leaders": ["owner", "lead"],
                    "members": [],
                    "viewers": ["audience"],
                },
            )
            for index, revision in enumerate(revisions):
                key = f"doc-{index}"
                db.put(
                    "doc",
                    {
                        "id": key,
                        "project": "project",
                        "owner": "owner",
                        "viewers": ["audience"],
                        "latest": revision,
                        "published": revision,
                        "draft": None,
                    },
                )
                db.put("rev", {"id": revision, "document": key, "author": "owner", "title": marker})
                db.record_audit(
                    {
                        "id": f"y/{key}/audit",
                        "document": key,
                        "actor": "owner",
                        "revision": revision,
                        "trace": f"{index + 1:032x}",
                    }
                )
                db.put("access", {"id": hashlib.sha256((key + "/reader").encode()).hexdigest()})
                for kind in ("notice", "index", "outbox"):
                    db.put(kind, {"id": revision})
            if not db.get("group", "keep"):
                db.put("group", {"id": "keep", "name": "通常"})
                db.put("doc", {"id": "keep", "project": "keep", "published": unrelated})
                db.put("rev", {"id": unrelated, "document": "keep", "author": "ordinary", "title": "通常"})
        for revision in revisions:
            for version in ("one", "two"):
                objects["revisions/" + revision, version] = f"{revision}/{version}".encode()
        objects[neighbor], objects[keep] = b"neighbor", b"normal"

    def snapshot():
        with store.transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    class Cognito:
        def admin_get_user(self, **kwargs):
            assert kwargs["UserPoolId"] == "synthetic-pool-416"
            return {"UserAttributes": [{"Name": "sub", "Value": actors[names.index(kwargs["Username"])]}]}

    class S3:
        bad_list = None
        fail_delete = None

        def get_paginator(self, name):
            assert name == "list_object_versions"
            return self

        def paginate(self, *, Bucket, Prefix):
            assert Bucket == "synthetic-bucket-416"
            listings.append(Prefix)
            if Prefix == self.bad_list:
                # A malformed last page must not permit any earlier deletion.
                yield {"Versions": [{"Key": Prefix, "VersionId": "one"}]}
                yield {"DeleteMarkers": [{"Key": Prefix, "VersionId": ""}]}
                return
            for key, version in sorted(objects):
                if key.startswith(Prefix):
                    field = "DeleteMarkers" if version == "two" else "Versions"
                    yield {field: [{"Key": key, "VersionId": version}]}

        def delete_object(self, *, Bucket, Key, VersionId):
            assert Bucket == "synthetic-bucket-416"
            if (Key, VersionId) == self.fail_delete:
                raise RuntimeError("synthetic object deletion failure")
            deletes.append((Key, VersionId))
            assert (Key, VersionId) in objects
            del objects[Key, VersionId]

    bucket = S3()
    monkeypatch.setattr(boto3, "client", lambda service, **_: {"cognito-idp": Cognito(), "s3": bucket}[service])
    seed()
    initial = snapshot()
    initial_objects = deepcopy(objects)

    # Later document/reference faults: the earlier valid target must never be changed.
    for kind, key, update, message in (
        ("doc", "doc-1", {"owner": "ordinary"}, "所有者"),
        ("rev", revisions[1], {"title": "通常"}, "検証版"),
        ("rev", revisions[1], {"author": "ordinary"}, "検証版"),
        ("doc", "doc-1", {"published": "unsafe", "latest": None}, "版の形式"),
        ("doc", "keep", {"viewers": ["audience"]}, "別の文書"),
        ("doc", "keep", {"latest": revisions[0]}, "別の文書"),
        ("group", "keep", {"parent": "project"}, "別の組織"),
    ):
        with store.transaction(write=True) as db:
            old = db.get(kind, key)
            db.put(kind, old | update)
        before = snapshot()
        with expected_error(ValueError, match=message):
            cleanup.handler(event, None)
        assert snapshot() == before and objects == initial_objects and not deletes and not listings
        with store.transaction(write=True) as db:
            db.get(kind, key)
            db.put(kind, old)
    # Actual row versions advance when fixtures are restored; use the exact current snapshot.
    initial = snapshot()
    bucket.bad_list = "revisions/" + revisions[1]
    with expected_error(ValueError, match="版一覧"):
        cleanup.handler(event, None)
    assert snapshot() == initial and objects == initial_objects and not deletes
    assert listings == ["revisions/" + revision for revision in revisions]
    listings.clear()
    bucket.bad_list = None

    original_remove = store.Store.remove

    def fail_remove(self, kind, key):
        if kind == "doc" and key == "doc-1":
            raise RuntimeError("synthetic DB operation failure")
        return original_remove(self, kind, key)

    with monkeypatch.context() as failure:
        failure.setattr(store.Store, "remove", fail_remove)
        with expected_error(RuntimeError, match="DB operation"):
            cleanup.handler(event, None)
    assert snapshot() == initial and objects == initial_objects and not deletes

    # A failed external delete rolls back SQLite, not already deleted external bytes.
    bucket.fail_delete = ("revisions/" + revisions[0], "two")
    with expected_error(RuntimeError, match="object deletion"):
        cleanup.handler(event, None)
    assert snapshot() == initial
    assert deletes == [("revisions/" + revisions[0], "one")]
    assert objects == {key: value for key, value in initial_objects.items() if key not in deletes}
    bucket.fail_delete = None
    assert cleanup.handler(event, None) == {"removed": True}
    assert len(deletes) == 4 and len(set(deletes)) == 4
    assert objects == {neighbor: b"neighbor", keep: b"normal"}
    with store.transaction() as db:
        assert not db.get("doc", "doc-0") and not db.get("doc", "doc-1")
        assert db.get("doc", "keep") and db.get("rev", unrelated) and db.get("group", "keep")

    # Simulate failure immediately before commit, after all deletes. This is not an
    # actual DSQL/S3 atomic transaction: only the same retained identity/scope can retry.
    seed()
    before_commit = snapshot()
    deletes.clear()

    @contextmanager
    def fail_commit(write=False):
        with store.transaction(write=write) as db:
            yield db
            raise RuntimeError("synthetic pre-commit failure")

    with monkeypatch.context() as failure:
        failure.setattr(cleanup, "transaction", fail_commit)
        with expected_error(RuntimeError, match="pre-commit"):
            cleanup.handler(event, None)
    assert snapshot() == before_commit and len(deletes) == 4
    assert objects == {neighbor: b"neighbor", keep: b"normal"}
    # No external originals are deleted a second time; the same known synthetic scope
    # can remove DB references only. If identities were discarded, this retry is not possible.
    assert cleanup.handler(event, None) == {"removed": True}
    assert len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"}
    with store.transaction() as db:
        assert db.get("doc", "keep") and db.get("group", "keep") and db.get("rev", unrelated)
        assert not db.get("doc", "doc-0") and not db.get("doc", "doc-1")
    # 同じmarkerの閲覧グループだけが残った場合も、参照0だけを削除する。
    with store.transaction(write=True) as db:
        db.put(
            "group",
            {"id": "audience", "name": marker + "-閲覧", "leaders": ["owner"], "members": ["lead", "reader"]},
        )
        external = db.get("doc", "keep")
        db.put("doc", external | {"viewers": ["audience"]})
    orphan_with_reference = snapshot()
    with expected_error(ValueError, match="別の文書"):
        cleanup.handler(event, None)
    assert snapshot() == orphan_with_reference and len(deletes) == 4
    with store.transaction(write=True) as db:
        db.get("doc", "keep")
        db.put("doc", external)
    assert cleanup.handler(event, None) == {"removed": True}
    assert len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"}
    with store.transaction() as db:
        assert not db.get("group", "audience") and db.get("doc", "keep") == external
    # 承認後に旧版への直接参照が外れても、比較元と監査を確認した二版だけを消す。
    seed()
    key = "doc-1"
    native = event | {"native": True}
    access = hashlib.sha256((key + "/reader").encode()).hexdigest()
    with store.transaction(write=True) as db:
        db.remove("doc", "doc-0")
        db.remove("access", hashlib.sha256(b"doc-0/reader").hexdigest())
        for index, revision in enumerate(revisions):
            db.remove("audit", f"y/doc-{index}/audit")
            db.put(
                "rev",
                db.get("rev", revision)
                | {
                    "document": key,
                    "status": "公開済み",
                    "spreadsheet_digest": revision,
                    "comparison_base": revisions[0] if index else None,
                },
            )
            db.record_audit(
                {
                    "id": f"y/{key}/publication-{index}",
                    "kind": "公開",
                    "revision": revision,
                    "trace": f"{index + 10:032x}",
                    "actor": "lead",
                    "document": key,
                }
            )
        db.put("access", db.get("access", access) | {"author": "reader", "document": key, "status": "取消済み"})
    deletes.clear()
    for kind, identifier, fields, message in (
        ("rev", revisions[1], {"comparison_base": revisions[1]}, "検証監査"),
        ("rev", revisions[0], {"document": "keep"}, "検証版"),
        ("rev", revisions[0], {"spreadsheet_digest": revisions[1]}, "改訂"),
        ("audit", f"y/{key}/publication-0", {"kind": "保存"}, "比較元"),
        ("access", access, {"status": "承認済み"}, "閲覧取消"),
    ):
        with store.transaction(write=True) as db:
            original = db.get(kind, identifier)
            db.put(kind, original | fields)
        with expected_error(ValueError, match=message):
            cleanup.handler(native, None)
        assert not deletes
        with store.transaction(write=True) as db:
            db.get(kind, identifier)
            db.put(kind, original)
    retained = deepcopy(objects)
    for target in list(objects):
        if target[0] == "revisions/" + revisions[1]:
            del objects[target]
    with expected_error(ValueError, match="検証原本"):
        cleanup.handler(native, None)
    assert not deletes
    objects.update(retained)
    with monkeypatch.context() as stale:
        stale.setattr(bucket, "delete_object", lambda **_: None)
        with expected_error(ValueError, match="削除を確認"):
            cleanup.handler(native, None)
    token = hashlib.sha256("/".join([marker, *actors, key, *revisions, access]).encode()).hexdigest()
    assert cleanup.handler(native, None) == {"removed": True, "native_revisions": token}
    assert len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"}
    with store.transaction() as db:
        assert not db.get("doc", key) and not db.get("access", access)
        assert not list(db.document_audit(key)) and not db.rows("audit-trace")
        assert all(
            not db.get(kind, revision) for revision in revisions for kind in ("rev", "notice", "index", "outbox")
        )
        assert db.get("doc", "keep") == external
    with expected_error(ValueError, match="一意"):
        cleanup.handler(native, None)
    request.node.user_properties.append(
        ("cleanup_scope", "synthetic SQLite + fake object versions; not real DSQL/S3 atomicity")
    )


def test_lifecycle_verdict(expected_error):
    """本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。"""
    from packages.tools.ci.lifecycle import verify

    sha = "a" * 40
    checks = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    assert verify({"sha": sha, "checks": checks}, sha) == sha
    for changed in ({"sha": "b" * 40, "checks": checks}, {"sha": sha, "checks": checks[:-1]}):
        with expected_error(ValueError):
            verify(changed, sha)


def test_wiki_scale_distribution_and_budget(expected_error):
    """同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。"""

    from packages.tools.testing.wiki_scale import enforce, workload

    first = workload(2, 2)
    second = workload(2, 2)
    assert first["dataset_sha256"] == second["dataset_sha256"]
    assert first["authorized"] == 36 and first["audit_events"] == 576
    for metric, budget in first["budgets"].items():
        with expected_error(ValueError, match=metric):
            enforce({**first["search"], metric: budget + 1}, first["budgets"])


def test_committed_outbox(client, monkeypatch, expected_error, tmp_path, request):
    """未確定の本文を公開せず、送信失敗と重複配送の後も公開監査・索引・通知を一度だけ残す。"""
    from unittest.mock import Mock

    import boto3

    from packages.backend.src import outbox
    from packages.backend.src.wiki import Wiki
    from tests.test_publication import doc, group, update

    queue = Mock()
    monkeypatch.setenv("QUEUE_URL", "queue")
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: queue)
    objects = RevisionObjects()
    with store.transaction(True) as db:
        w = Wiki(db, objects, "owner")
        record = doc(w, group(w))
    with expected_error(ValueError), store.transaction(True) as db:
        w = Wiki(db, objects, "owner")
        lost = update(w, record)["published"]
        raise ValueError("確定前の中断")
    assert not queue.send_message.called
    with store.transaction(True) as db:
        assert db.get("rev", lost) is None and db.rows("outbox") == []
        w = Wiki(db, objects, "owner")
        assert not w.listing()
        key = update(w, record)["published"]
    queue.send_message.side_effect = TimeoutError()
    outbox.dispatch(w.pending)
    queue.send_message.side_effect = None
    with store.transaction(True) as db:
        job = db.get("outbox", key)
        assert job["id"] == key
        db.put("outbox", {**job, "retry_at": 0})
    outbox.recover()
    outbox.recover()
    assert queue.send_message.call_count == 2
    assert queue.send_message.call_args.kwargs["MessageBody"] == key
    worker.process(key)
    worker.process(key)
    with store.transaction() as db:
        assert not db.rows("outbox")
        assert [row["id"] for row in db.rows("index")] == [key]
        assert [row["id"] for row in db.rows("notice")] == [key], "確定版の通知"
        assert [row["revision"] for row in db.rows("audit") if row["kind"] == "公開"] == [key]

    from tests.storage_trace97 import trace_publication

    with monkeypatch.context() as patch:
        receipts = trace_publication(client, patch, tmp_path)
    assert {name: (row["commit"], row["changed"]) for name, row in receipts.items()} == {
        "submit": (True, 6),
        "stale": (False, 0),
        "denied": (False, 0),
        "approve": (True, 9),
        "worker-interrupt": (False, 0),
        "worker": (True, 3),
        "duplicate": (True, 0),
    }
    assert receipts["worker"]["mutations"] == {"DELETE outbox": 1, "INSERT index": 1, "INSERT notice": 1}
    assert receipts["worker-interrupt"]["mutations"] == {"INSERT index": 1}
    assert receipts["denied"]["mutations"] == {"UPDATE group": 1, "UPDATE policy": 1}

    import json

    request.node.user_properties.append(("storage_trace97", json.dumps(receipts, sort_keys=True)))


def test_publication_interruptions(client, monkeypatch, expected_error):
    """本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。"""
    from packages.backend.src.wiki import Wiki
    from packages.tools.testing.interruptions import STEPS
    from tests.storage_trace97 import unreferenced
    from tests.test_publication import doc, group, update

    objects = RevisionObjects()
    saved = []
    save = objects.save
    put = store.Store.put
    with store.transaction(True) as db:
        wiki = Wiki(db, objects, "owner")
        project = group(wiki, leaders=["owner", "lead"])
        initial = doc(wiki, project, steps=["project_leader"])
    key = initial["id"]

    def interrupt_write(db, kind, row):
        result = put(db, kind, row)
        if kind == op:
            raise TimeoutError(kind)
        return result

    def interrupt_save(revision, payload):
        save(revision, payload)
        saved.append(revision)
        if op == "body":
            raise TimeoutError(op)

    monkeypatch.setattr(objects, "save", interrupt_save)
    monkeypatch.setattr(store.Store, "put", interrupt_write)
    for step in STEPS:
        op = step.operation
        if op in ("body", "rev"):
            with expected_error(TimeoutError, match=op), store.transaction(True) as db:
                update(Wiki(db, objects, "owner"), initial)
        elif op == "save":
            with store.transaction(True) as db:
                draft = update(Wiki(db, objects, "owner"), initial)["draft"]
        elif op in ("outbox", "doc"):
            with expected_error(TimeoutError, match=op), store.transaction(True) as db:
                Wiki(db, objects, "lead").vote(key, draft, True)
        elif op == "approve":
            with store.transaction(True) as db:
                Wiki(db, objects, "lead").vote(key, draft, True)
        elif op == "timeout":
            from packages.backend.src.wiki import Problem

            with expected_error(Problem), store.transaction(True) as db:
                Wiki(db, objects, "lead").vote(key, draft, True)
        elif op in ("index", "notice"):
            with expected_error(TimeoutError, match=op):
                worker.process(draft)
        else:
            assert op in ("deliver", "duplicate")
            worker.process(draft)
        with store.transaction() as db:
            record = db.get("doc", key)
            assert record["published"] == (saved[-1] if step.published else None)
            assert record["draft"] == (saved[-1] if step.draft else None)
            assert len(db.rows("outbox")) == step.queued
            assert len(db.rows("index")) == len(db.rows("notice")) == step.indexed
            assert [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            )
            assert unreferenced(db, saved) == set(saved[:2])
            assert bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published)


def test_document_windows(checked_response):
    """権限外の文書を除いて文書と公開通知をID順に区切り、名簿の取得範囲とページの境界を照合する。"""
    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_publication import doc, group, update

    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner")
        scope = group(w, "部署")
        project = group(w, leaders=["owner", "lead"], members=["reader"])
        expected = []
        for i in range(43):
            item = update(w, doc(w, project, viewers=[scope["id"]] if i % 3 == 0 else []))
            db.put("notice", dict(id=item["published"], document=item["id"]))
            if i % 3:
                expected.append((item["id"], item["published"]))
        expected.sort()
        assert len(expected) == 28
        plan = db.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?",
            ("doc", "", 20),
        ).fetchall()
        assert "INDEX" in str(plan)
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    for name in ("documents", "notices"):
        path = "/api/" + name
        with checked_response(name + "-all", path) as response:
            rows = [(row["id"], row["revision"]) for row in response.json()]
            assert rows == expected
        visited = []
        for page in range(4):
            params = {"limit": 10, "after": visited[-1] if visited else ""}
            with checked_response(f"{name}-page-{page + 1}", path, params=params) as response:
                rows = [(row["id"], row["revision"]) for row in response.json()]
                assert rows == expected[page * 10 : (page + 1) * 10]
                visited.extend(key for key, _ in rows)
        assert len(visited) == len(set(visited)) == 28
        with checked_response(name + "-limit", path, params={"limit": 101}) as response:
            [error] = response.json()["detail"]
            seen = error["loc"], error["type"], error["ctx"]["le"]
            assert seen == (["query", "limit"], "less_than_equal", 100)
    app.dependency_overrides[principal] = lambda: ("owner", False, True)
    path = "/api/groups/" + project["id"] + "/members"
    roster = [
        {
            "subject": subject,
            "role": role,
            "group": project["id"],
            "source": "プロジェクト",
            "membership": "直接",
            "name": None,
            "display_name": None,
            "status": "有効",
        }
        for subject, role in (("lead", "リーダー"), ("owner", "リーダー"), ("reader", "メンバー"))
    ]
    with checked_response("members-second", path, params={"offset": 1, "limit": 1}) as response:
        assert response.json() == [roster[1]]
    with checked_response("members-all", path) as response:
        assert response.json() == roster


def test_audit_trace_lookup(wiki, expected_error):
    """要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。"""
    import json
    from uuid import UUID

    db = wiki.db
    trace, other = str(UUID(int=1)), str(UUID(int=2))

    def event(key, document, trace_id):
        return {
            "id": key,
            "document": document,
            "trace": trace_id,
            "kind": "閲覧",
            "actor": "reader",
            "time": "2026-12-01T15:00:00+00:00",
        }

    former = [
        event("legacy", "doc", trace),
        event("z/doc/old", "doc", trace),
        event("z/other/old", "other", other),
    ]
    for row in former:
        db.put("audit", row)
    current = event("y/doc/current", "doc", trace)
    db.record_audit(current)
    assert len(db.audit_index_key(event("y/" + "a" * 32 + "/" + "b" * 32, "a" * 32, trace))) == 98

    with expected_error(ValueError, match="索引のキー"):
        db.record_audit(event("z/doc/not-indexed", "doc", trace))
    for i in range(2000):
        db.record_audit(event(f"y/other/new{i}", "other", other))

    # 新旧の監査を同じ要求IDで取得する。旧版の文書別検索にも新形式を返す。
    assert set(row["id"] for row in db.indexed_audit(trace)) == {"legacy", "z/doc/old", current["id"]}
    from packages.database.src.store import AUDIT_RANGE, LEGACY_AUDIT, TRACE_RANGE

    legacy_reader = [
        row
        for query, args in ((AUDIT_RANGE, ("z/doc/", "z/doc0")), (LEGACY_AUDIT, ("z/",)))
        for (payload,) in db.sql(query, args)
        if (row := json.loads(payload))["document"] == "doc"
    ]
    assert {row["id"] for row in legacy_reader} == {row["id"] for row in db.document_audit("doc")}
    assert len(legacy_reader) == 3
    prefix = trace.replace("-", "")
    plan = db.sql("EXPLAIN QUERY PLAN " + TRACE_RANGE, (prefix + "/", prefix + "0")).fetchall()
    assert any("INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan), plan
    work = 0

    def step():
        nonlocal work
        work += 1
        return 0

    db.conn.set_progress_handler(step, 1)
    try:
        assert len(list(db.indexed_audit(trace))) == 3
    finally:
        db.conn.set_progress_handler(None, 0)
    assert work < 600, work
    # 所属内監査の認可をイベント件数に比例する文書の個別照会で行わない。
    from packages.backend.src.activity import history

    db.put("group", dict(id="mine", leaders=["owner"], members=[], parent=None))
    db.put("group", dict(id="outside", leaders=["other"], members=[], parent=None))
    db.put("doc", dict(id="doc", project="mine"))
    db.put("doc", dict(id="other", project="outside"))
    wiki.auditor = True
    statements = []
    db.conn.set_trace_callback(statements.append)
    try:
        assert len(history(wiki, "organization")) == 3
    finally:
        db.conn.set_trace_callback(None)
    selects = [sql for sql in statements if sql.startswith("SELECT ")]
    assert len(selects) <= 4 and not any("kind='doc' AND id=" in query for query in selects), selects
    assert list(db.indexed_audit(str(UUID(int=3)))) == []
    db.remove("audit", current["id"])
    assert db.get("audit-trace", db.audit_index_key(current)) is None
    assert {row["id"] for row in db.indexed_audit(trace)} == {"legacy", "z/doc/old"}
    # 索引書き込みで失敗しても、監査だけが残らない。
    from packages.database.src.store import Conflict, transaction

    collision = event("y/another/new1", "another", other)
    index = {"id": db.audit_index_key(collision), "event": "y/other/new1"}
    db.put("audit-trace", index)
    db.conn.commit()
    with expected_error(Conflict), transaction(True) as batch:
        batch.record_audit(collision)
    with transaction() as read:
        assert read.get("audit", collision["id"]) is None
        assert read.get("audit-trace", index["id"]) == index

    # 実際の所属監査APIが使う照合でも、判断記録の件数に比例する個別SELECTを避ける。
    from packages.backend.src.insights import audit_rows

    for number in range(405):
        decision_id = f"publication/revision-{number}"
        row = dict(
            event(f"y/doc/decision{number}", "doc", trace),
            kind="差戻し",
            revision=f"revision-{number}",
            decision_key=decision_id,
        )
        db.record_audit(row)
        db.put(
            "decision",
            dict(
                id=decision_id,
                actor=row["actor"],
                author="applicant",
                time=row["time"],
                reason="合成非公開理由",
                reason_recorded=True,
                event=row["id"],
                document="doc",
                revision=row["revision"],
                result=row["kind"],
            ),
        )
    outside = dict(
        event("y/other/decision", "other", trace),
        kind="差戻し",
        revision="outside",
        decision_key="publication/outside",
    )
    db.record_audit(outside)
    db.put(
        "decision",
        dict(
            id="publication/outside",
            actor=outside["actor"],
            author="applicant",
            time=outside["time"],
            reason="他組織の非公開理由",
        ),
    )
    queries = []
    db.conn.set_trace_callback(queries.append)
    try:
        result = audit_rows(wiki, None, None, trace, None, "差戻し")
    finally:
        db.conn.set_trace_callback(None)
    assert len(result) == 405 and all(
        row["document"] == "doc" and row["decision"]["reason_recorded"] for row in result
    )
    assert "合成非公開理由" not in str(result) and "他組織の非公開理由" not in str(result)
    decision_queries = [query for query in queries if query.startswith("SELECT ") and "kind='decision'" in query]
    document_queries = [query for query in queries if query.startswith("SELECT ") and "kind='doc'" in query]
    assert len(decision_queries) == 2 and all(" id IN (" in query for query in decision_queries)
    assert len(document_queries) == 1 and all(" id IN (" in query for query in document_queries)
    assert not any("publication/outside" in query for query in decision_queries)
    decision_plan = db.sql(
        "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id IN (?,?)",
        ("decision", "publication/revision-0", "publication/revision-1"),
    ).fetchall()
    document_plan = db.sql(
        "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id IN (?,?)",
        ("doc", "doc", "other"),
    ).fetchall()
    assert all(
        any("INDEX" in step[-1] and "kind=? AND id=?" in step[-1] for step in plan)
        for plan in (decision_plan, document_plan)
    )
    # 独立トランザクション内の再検索はキャッシュに依存しない。所属全体も同じ件数と正しい範囲。
    db.conn.commit()
    with transaction() as reader:
        from packages.backend.src.wiki import Wiki

        current = Wiki(reader, None, "owner", True)
        queries = []
        reader.conn.set_trace_callback(queries.append)
        try:
            all_rows = audit_rows(current, None, None, None, None, "差戻し")
        finally:
            reader.conn.set_trace_callback(None)
        assert all_rows == result
        assert len([q for q in queries if q.startswith("SELECT ") and "kind='decision'" in q]) == 2
        assert len([q for q in queries if q.startswith("SELECT ") and "kind='doc'" in q]) == 1
        assert not any("kind='doc' AND id=" in q for q in queries)


def test_audit_multidocument_boundary(client, monkeypatch, request):
    """同一要求IDにまたがる多数の文書を現在の所属で一括照合し、旧形式・同時刻・遅延確定・失効の全頁と出力を実HTTPで確認する。"""
    import json
    from datetime import datetime, timedelta
    from uuid import uuid4

    from packages.backend.src.api import app, principal

    subject = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(subject)
    groups = []
    for name, members in (("合成監査対象", ["auditor", "other-auditor"]), ("合成監査範囲外", ["outside"])):
        body = {"kind": "プロジェクト", "name": name, "leaders": ["owner"], "members": members}
        response = client.post("/api/groups", json=body)
        assert response.status_code == 201
        groups.append(response.json())
    permitted, hidden = groups
    trace, other_trace = str(uuid4()), str(uuid4())
    utc, jst = "2026-12-01T15:00:00+00:00", "2026-12-02T00:00:00+09:00"
    earlier = "2026-12-01T23:59:59+09:00"
    selected = []
    secret = "Bearer synthetic-document-reason-must-not-leak"

    def event(key, document, moment=utc, **extra):
        return dict(
            id=key,
            document=document,
            revision="rev-" + document,
            trace=trace,
            time=moment,
            kind="差戻し",
            actor="reader",
            question=secret,
            **extra,
        )

    with store.transaction(True) as db:
        for i in range(412):
            key = f"audit-doc-{i:04}"
            group = permitted if i < 405 else hidden
            db.put("doc", dict(id=key, project=group["id"]))
            row = event(f"y/{key}/current", key, jst if i % 2 else utc)
            db.record_audit(row)
            if i < 405:
                selected.append(row)
            # 独立した要求IDが大量に存在しても照合に混ぜない。
            db.record_audit({**row, "id": f"y/{key}/other", "trace": other_trace})
        for key, moment in (("legacy-a", jst), ("z/audit-doc-0000/legacy", utc), ("legacy-earlier", earlier)):
            row = event(key, "audit-doc-0000", moment)
            db.put("audit", row)
            selected.append(row)
        db.record_audit(event("y/missing/current", "missing"))
        # 旧形式の別組織も、索引済みの別組織と同じ認可を適用する。
        db.put("audit", event("legacy-hidden", "audit-doc-0411"))
        # cache対象外であったdocを明示一括取得した時だけ、実値を再利用する。
        db.prefetch("doc", ("audit-doc-0000", "missing"))
        assert db.get("doc", "audit-doc-0000")["project"] == permitted["id"]
        assert db.get("doc", "missing") is None
        db.put("doc", dict(id="audit-doc-0000", project=hidden["id"]))
        assert db.get("doc", "audit-doc-0000")["project"] == hidden["id"]
        db.put("doc", dict(id="audit-doc-0000", project=permitted["id"]))
        assert db.get("doc", "audit-doc-0000")["project"] == permitted["id"]
    order = sorted(selected, key=lambda row: (datetime.fromisoformat(row["time"]), row["id"]), reverse=True)
    desired = [row["id"] for row in order]
    assert len(desired) == 408
    subject[:] = ["auditor", True, False]
    statements = []
    sql = store.Store.sql

    def observe(db, statement, args=()):
        if statement.startswith("SELECT "):
            statements.append((statement, tuple(args)))
        return sql(db, statement, args)

    monkeypatch.setattr(store.Store, "sql", observe)
    list_path, export_path = "/api/audit-records", "/api/audit-export"
    measurements = {}

    def get(path, params):
        statements.clear()
        result = client.get(path, params=params)
        return result, list(statements)

    first_response, trace_sql = get(list_path, {"trace": trace, "limit": 100})
    assert first_response.status_code == 200
    first = first_response.json()
    assert (first["total"], first["pages"], first["page"]) == (408, 5, 1)
    doc_queries = [(statement, args) for statement, args in trace_sql if args and args[0] == "doc"]
    assert len(doc_queries) == 2 and all(" id IN (" in statement for statement, _ in doc_queries)
    assert sorted(len(args) - 1 for _, args in doc_queries) == [13, 400]
    assert not any("kind=? AND id=?" in statement for statement, _ in doc_queries)
    snap = {"trace": trace, "as_of": first["as_of"], "snapshot": first["snapshot"]}
    # ページの間に別の書込みトランザクションが確定しても、検索境界以降なら同じ結果。
    newer = event(
        "y/audit-doc-0000/newer",
        "audit-doc-0000",
        (datetime.fromisoformat(first["as_of"]) + timedelta(microseconds=1)).isoformat(),
    )
    with store.transaction(True) as db:
        db.record_audit(newer)
    retrieved = list(first["rows"])
    for page in range(2, 6):
        response, page_sql = get(list_path, {**snap, "page": page, "limit": 100})
        assert response.status_code == 200
        body = response.json()
        assert body["total"] == 408 and body["snapshot"] == first["snapshot"]
        assert sum(bool(args and args[0] == "doc") for _, args in page_sql) == 2
        retrieved.extend(body["rows"])
    assert [row["id"] for row in retrieved] == desired and len({row["id"] for row in retrieved}) == 408
    assert secret not in str(retrieved) and all(row["document"] != "missing" for row in retrieved)
    statements.clear()
    export = client.post(export_path, params=snap)
    assert export.status_code == 200 and export.json() == retrieved
    export_sql = list(statements)
    assert sum(bool(args and args[0] == "doc") for _, args in export_sql) == 2
    # 時刻オフセットが混じっても、本人/組織の実履歴は実時刻と固定IDで整列する。
    summary, history_sql = get("/api/activity/" + trace, {"scope": "organization"})
    history_order = sorted(
        order + [newer],
        key=lambda row: (datetime.fromisoformat(row["time"]), row["kind"], row["id"]),
        reverse=True,
    )
    assert summary.status_code == 200 and summary.json() == [
        {k: row[k] for k in ("trace", "time", "kind")} for row in history_order
    ]
    assert sum(bool(args and args[0] == "doc") for _, args in history_sql) == 2
    whole, organization_sql = get(list_path, {"limit": 100, "as_of": first["as_of"]})
    assert whole.status_code == 200 and whole.json()["total"] == 813
    assert len([(s, a) for s, a in organization_sql if a and a[0] == "doc"]) == 1
    assert not any("kind=? AND id=?" in s for s, a in organization_sql if a and a[0] == "doc")
    boundary, _ = get(
        list_path,
        {"trace": trace, "start": "2026-12-02", "end": "2026-12-02", "limit": 100, "as_of": first["as_of"]},
    )
    assert boundary.status_code == 200 and boundary.json()["total"] == 407
    assert boundary.json()["rows"] == retrieved[:100]
    # スナップショットを要求した本人・条件・時点をすり替えられない。
    assert client.get(list_path, params={"trace": trace, "page": 2}).status_code == 422
    assert client.get(list_path, params={"trace": trace, "as_of": "2026-12-02T00:00:00"}).status_code == 422
    assert client.post(export_path, params={**snap, "operation": "閲覧"}).status_code == 409
    subject[:] = ["other-auditor", True, False]
    assert client.get(list_path, params={**snap, "page": 2}).status_code == 409
    assert client.post(export_path, params=snap).status_code == 409
    subject[:] = ["auditor", True, False]
    late = event("y/audit-doc-0000/late", "audit-doc-0000", jst)
    with store.transaction(True) as db:
        db.record_audit(late)
    assert client.get(list_path, params={**snap, "page": 2}).status_code == 409
    assert client.post(export_path, params=snap).status_code == 409
    # 遅着だけを消して検索結果を戻し、次の拒否が所属失効だけに起因することを確認する。
    with store.transaction(True) as db:
        db.remove("audit", late["id"])
    recovered = client.get(list_path, params={**snap, "page": 2, "limit": 100})
    assert recovered.status_code == 200 and recovered.json()["rows"] == retrieved[100:200]
    # 所属失効の実HTTP変更後は、新しい取引の全認可をやり直す。
    subject[:] = ["owner", False, True]
    response = client.put(
        "/api/groups/" + permitted["id"],
        json={
            "expected": permitted["generation"],
            "kind": "プロジェクト",
            "name": permitted["name"],
            "leaders": ["owner"],
            "members": ["other-auditor"],
        },
    )
    assert response.status_code == 200
    subject[:] = ["auditor", True, False]
    assert client.get(list_path, params={**snap, "page": 2}).status_code == 409
    assert client.post(export_path, params=snap).status_code == 409
    assert client.get("/api/activity/" + trace, params={"scope": "organization"}).status_code == 404
    current = client.get(list_path, params={"trace": trace})
    assert current.status_code == 200 and current.json()["total"] == 0 and current.json()["rows"] == []
    with store.transaction() as db:
        [receipt] = db.rows("audit-export")
        assert (
            receipt["actor"] == "auditor" and receipt["count"] == 408 and receipt["snapshot"] == first["snapshot"]
        )
        assert receipt["trace"] and secret not in str(receipt)
        for name, captured in (
            ("trace", trace_sql),
            ("trace_export", export_sql),
            ("history", history_sql),
            ("organization", organization_sql),
        ):
            plans = []
            for statement, args in captured:
                plan = db.sql("EXPLAIN QUERY PLAN " + statement, args).fetchall()
                plans.extend(row[-1] for row in plan)
            assert plans and all("INDEX" in line or "B-TREE" in line for line in plans), plans
            measurements[name] = {
                "selects": len(captured),
                "doc_selects": sum(bool(args and args[0] == "doc") for _, args in captured),
                "plans": plans,
            }
        assert any("kind=? AND id>? AND id<?" in row for row in measurements["trace"]["plans"])
        assert any("kind=? AND id=?" in row for row in measurements["trace"]["plans"])
        assert any("kind=?" in row for row in measurements["organization"]["plans"])
    request.node.user_properties.append(("audit_sql_measurement", json.dumps(measurements, ensure_ascii=False)))
    request.node.user_properties.append(
        (
            "observation",
            "合成SQLiteの実SQL: "
            + ", ".join(
                f"{name} SELECT={value['selects']} 文書照会={value['doc_selects']}"
                for name, value in measurements.items()
            ),
        )
    )


def test_audit_parallel_commit_boundary(client, monkeypatch, request):
    """監査の読取中に別HTTP要求が確定しても同じ検索時点で整列し、遅着・所属失効後の全頁と出力を拒否する。"""
    import json
    from concurrent.futures import ThreadPoolExecutor
    from datetime import datetime
    from threading import Event
    from uuid import uuid4

    from fastapi import Request

    from packages.backend.src import wiki
    from packages.backend.src.api import app, principal
    from packages.backend.src.event_log import scope

    # 合成DBだけをWALにして、読取と書込を別の実取引として同時進行させる。
    with store.connect() as connection:
        assert connection.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
    connection.close()

    def identity(req: Request):
        subject = req.headers["X-Test-Actor"]
        return subject, subject == "auditor", subject == "owner"

    app.dependency_overrides[principal] = identity
    owner, auditor = ({"X-Test-Actor": name} for name in ("owner", "auditor"))

    def make_document(name, members):
        group_body = {"name": name, "kind": "プロジェクト", "leaders": ["owner"], "members": members}
        group = client.post("/api/groups", headers=owner, json=group_body)
        assert group.status_code == 201
        target = group.json()
        document = client.post("/api/documents", headers=owner, json={"project": target["id"]})
        assert document.status_code == 201
        doc = document.json()
        path = "/api/documents/" + doc["id"]
        published = client.post(
            path + "/revisions",
            headers=owner,
            json={
                "expected": doc["sequence"],
                "title": "合成監査の本文",
                "sections": [{"heading": "手順", "text": "合成秘密・出力対象外"}],
            },
        )
        assert published.status_code == 201 and published.json()["published"]
        return target, group_body, doc["id"], published.json()["published"]

    first_group, second_group, outside_group = [
        make_document(name, people)
        for name, people in (("第一組織", ["auditor"]), ("第二組織", ["auditor"]), ("別組織", []))
    ]
    trace = str(uuid4())
    same = "2026-12-01T15:00:00+00:00"
    other_offset = "2026-12-02T00:00:00+09:00"

    def event(key, doc, moment):
        return {
            "id": key,
            "document": doc[2],
            "revision": doc[3],
            "trace": trace,
            "kind": "閲覧",
            "actor": "owner",
            "time": moment,
            "question": "合成秘密・出力対象外",
        }

    expected = [
        event("old-a", first_group, same),
        event("z/" + first_group[2] + "/old", first_group, other_offset),
        event("y/" + first_group[2] + "/new", first_group, same),
        event("y/" + second_group[2] + "/first", second_group, other_offset),
        event("y/" + second_group[2] + "/second", second_group, same),
    ]
    with store.transaction(True) as db:
        for row in expected + [event("old-hidden", outside_group, same)]:
            if row["id"].startswith("y/"):
                db.record_audit(row)
            else:
                db.put("audit", row)

    list_path, export_path = "/api/audit-records", "/api/audit-export"
    query = {"trace": trace, "limit": 2}
    sql = store.Store.sql
    entered, release = Event(), Event()
    statements = []
    armed = False

    def observe(db, statement, args=()):
        nonlocal armed
        result = sql(db, statement, args)
        if statement.startswith("SELECT "):
            statements.append((db.conn, statement, tuple(args)))
        if armed and statement == store.TRACE_RANGE and args[0] == trace.replace("-", "") + "/":
            armed = False
            entered.set()
            if not release.wait(10):
                raise TimeoutError("並走する書込の確定を待ち切れません。")
        return result

    monkeypatch.setattr(store.Store, "sql", observe)

    def read_page(params):
        return client.get(list_path, headers=auditor, params=params)

    def concurrent_read(pool, params, write):
        nonlocal armed
        entered.clear()
        release.clear()
        armed = True
        reading = pool.submit(read_page, params)
        try:
            if not entered.wait(10):
                raise TimeoutError("読取SQLの開始を確認できません。")
            # 先行する読取SQLを停止したまま、別HTTPの書込と実コミットを完了する。
            written = pool.submit(write).result(timeout=10)
            if reading.done():
                raise AssertionError("並行書込より先に読取が完了しました。")
        finally:
            release.set()
        return reading.result(timeout=10), written

    def view(group):
        # 実APIの同じ相関IDで発生した監査と索引をDBから読み戻す。
        with scope(trace=trace):
            return client.get("/api/documents/" + group[2], headers=owner)

    with ThreadPoolExecutor(max_workers=2) as pool:
        response, viewed = concurrent_read(pool, query, lambda: view(first_group))
        assert viewed.status_code == 200 and viewed.json()["id"] == first_group[3]
        assert response.status_code == 200
        first = response.json()
        assert (first["total"], first["pages"], first["page"]) == (5, 3, 1)
        with store.transaction() as db:
            added = [
                row
                for row in db.indexed_audit(trace)
                if row["id"] not in {r["id"] for r in expected} | {"old-hidden"}
            ]
            assert len(added) == 1 and added[0]["document"] == first_group[2] and added[0]["kind"] == "閲覧"
            assert db.get("audit-trace", db.audit_index_key(added[0])) == {
                "id": db.audit_index_key(added[0]),
                "event": added[0]["id"],
            }
        assert datetime.fromisoformat(added[0]["time"]) > datetime.fromisoformat(first["as_of"])
        snap = {**query, "as_of": first["as_of"], "snapshot": first["snapshot"]}
        page2, page3 = [read_page({**snap, "page": i}) for i in (2, 3)]
        assert page2.status_code == page3.status_code == 200
        seen = first["rows"] + page2.json()["rows"] + page3.json()["rows"]
        order = sorted(expected, key=lambda row: (datetime.fromisoformat(row["time"]), row["id"]), reverse=True)
        assert [row["id"] for row in seen] == [row["id"] for row in order]
        assert len({row["id"] for row in seen}) == 5
        export_query = {k: v for k, v in snap.items() if k != "limit"}
        exported = client.post(export_path, headers=auditor, params=export_query)
        assert exported.status_code == 200 and exported.json() == seen
        assert "合成秘密・出力対象外" not in exported.text

        # 記録時刻は過去でも確定が遅れた場合、先行読取は整合、次頁と出力は取り直す。
        with monkeypatch.context() as late:
            late.setattr(wiki, "now", lambda: other_offset)
            response, viewed = concurrent_read(pool, {**snap, "page": 2}, lambda: view(second_group))
        assert viewed.status_code == 200 and viewed.json()["id"] == second_group[3]
        assert response.status_code == 200 and response.json() == page2.json()
        assert read_page({**snap, "page": 2}).status_code == 409
        assert client.post(export_path, headers=auditor, params=export_query).status_code == 409
        fresh = read_page(query)
        assert fresh.status_code == 200 and fresh.json()["total"] == 7
        current_snap = {**query, "as_of": fresh.json()["as_of"], "snapshot": fresh.json()["snapshot"]}

        # 先行読取と所属変更の両順序を実HTTPで作り、以降の範囲を確認する。
        def revoke():
            group, body, _, _ = second_group
            return client.put(
                "/api/groups/" + group["id"],
                headers=owner,
                json={**body, "members": [], "expected": group["generation"]},
            )

        reading, revoked = concurrent_read(pool, {**current_snap, "page": 2}, revoke)
        assert revoked.status_code == 200 and revoked.json()["members"] == []
        assert reading.status_code == 200 and reading.json()["snapshot"] == current_snap["snapshot"]
        assert read_page({**current_snap, "page": 2}).status_code == 409
        current_export = {k: v for k, v in current_snap.items() if k != "limit"}
        assert client.post(export_path, headers=auditor, params=current_export).status_code == 409
        new_page = read_page({**query, "limit": 100})
        assert new_page.status_code == 200 and new_page.json()["total"] == 4
        assert {row["document"] for row in new_page.json()["rows"]} == {first_group[2]}
        new_history = client.get("/api/activity/" + trace, headers=auditor, params={"scope": "organization"})
        assert new_history.status_code == 200 and len(new_history.json()) == 4
        assert all(row["trace"] == trace for row in new_history.json())
        # 出力は書込み取引のため、認可・原本の読取・出力記録の確定までSQLiteでは失効取引を待たせる。
        new_export_query = {
            "trace": trace,
            "as_of": new_page.json()["as_of"],
            "snapshot": new_page.json()["snapshot"],
        }
        waiting_for_lock, observe_lock = Event(), Event()
        original_connect = store.connect

        def observe_connect(admin=False):
            conn = original_connect(admin)
            if observe_lock.is_set():
                conn.set_trace_callback(
                    lambda statement: waiting_for_lock.set() if statement == "BEGIN IMMEDIATE" else None
                )
            return conn

        monkeypatch.setattr(store, "connect", observe_connect)
        entered.clear()
        release.clear()
        armed = True
        exporting = pool.submit(client.post, export_path, headers=auditor, params=new_export_query)
        try:
            assert entered.wait(10)
            observe_lock.set()
            group, body, _, _ = first_group
            revoking = pool.submit(
                client.put,
                "/api/groups/" + group["id"],
                headers=owner,
                json={**body, "members": [], "expected": group["generation"]},
            )
            assert waiting_for_lock.wait(4)
            assert not exporting.done() and not revoking.done()
        finally:
            release.set()
            observe_lock.clear()
        next_export, final_revocation = exporting.result(timeout=10), revoking.result(timeout=10)
        assert next_export.status_code == 200 and next_export.json() == new_page.json()["rows"]
        assert final_revocation.status_code == 200 and final_revocation.json()["members"] == []
        assert client.post(export_path, headers=auditor, params=new_export_query).status_code == 409
        assert read_page(query).json()["rows"] == []
        assert (
            client.get("/api/activity/" + trace, headers=auditor, params={"scope": "organization"}).status_code
            == 404
        )

    with store.transaction() as db:
        receipts = db.rows("audit-export")
        assert len(receipts) == 2 and {row["count"] for row in receipts} == {4, 5}
        assert {row["snapshot"] for row in receipts} == {first["snapshot"], new_page.json()["snapshot"]}
        assert all(row["actor"] == "auditor" and row["trace"] for row in receipts)
        assert "合成秘密・出力対象外" not in str(receipts)
        plans = db.sql(
            "EXPLAIN QUERY PLAN " + store.TRACE_RANGE, (trace.replace("-", "") + "/", trace.replace("-", "") + "0")
        ).fetchall()
        assert any("INDEX" in row[-1] and "kind=? AND id>? AND id<?" in row[-1] for row in plans)
        # 実計画と個別文書照会なしを確認する。書込側のdoc単体取得は区別される。
        trace_queries = [
            (conn, params) for conn, statement, params in statements if statement == store.TRACE_RANGE
        ]
        audit_connections = {conn for conn, _ in trace_queries}
        audit_docs = [
            (conn, statement, params)
            for conn, statement, params in statements
            if conn in audit_connections and params and params[0] == "doc"
        ]
        assert len(trace_queries) >= 12 and audit_docs
        assert all(" id IN (" in statement and len(args) == 4 for _, statement, args in audit_docs)
        assert len(audit_docs) == len({conn for conn, _, _ in audit_docs})
    request.node.user_properties.append(
        (
            "audit_parallel_measurement",
            json.dumps(
                {
                    "engine": "SQLite WAL",
                    "overlap": 4,
                    "first_rows": 5,
                    "after_late": 7,
                    "after_revoke": 4,
                    "after_full_revoke": 0,
                    "exports": 2,
                    "trace_queries": len(trace_queries),
                    "doc_batches": len(audit_docs),
                    "individual_doc_queries": 0,
                    "plans": [row[-1] for row in plans],
                },
                ensure_ascii=False,
            ),
        )
    )


def test_catalog_pages(checked_response, monkeypatch, request):
    """所属・停止・メタデータを適用した文書だけを件数とページに含め、版の読取と返却量をページに限定する。"""
    import json
    from collections import Counter

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_publication import doc, group, update

    visible, scoped, tags, notice_rows = [], [], [], []
    tag_id = None
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        scope = group(w, "部署", members=["reader"])
        hidden = group(w, "部署", name="非表示範囲")
        project = group(w, members=["reader"])
        tag_id = scope["id"]
        subjects = [f"person-{i:04}" for i in range(805)]
        roster_group = group(w, "部署", name="計測名簿", members=subjects + ["reader"])
        for subject in subjects + ["reader", "owner"]:
            db.put("profile", dict(id=subject, name="合成 " + subject, display_name=subject))
        for i in range(805):
            key, revision = f"{i + 1:032x}", f"{i + 1000:032x}"
            allowed = i % 2 == 0 or i < 9
            paused = i in (10, 12)
            document = dict(
                id=key,
                project=project["id"],
                owner="owner",
                viewers=[] if i % 4 == 0 else [scope["id"]],
                published=revision,
                draft=None,
                steps=[],
                sequence=1,
                paused=paused,
            )
            if not allowed:
                document["viewers"] = [hidden["id"]]
            db.put("doc", document)
            db.put(
                "rev",
                dict(
                    id=revision,
                    document=key,
                    status="公開済み",
                    title=f"合成文書 {i}",
                    number=1,
                    metadata=[tag_id] if i % 3 == 0 else [],
                ),
            )
            if i % 3 != 2:
                db.put("notice", dict(id=revision, document=key))
            if allowed and not paused:
                visible.append((key, revision))
                if document["viewers"]:
                    scoped.append((key, revision))
                if i % 3 == 0:
                    tags.append((key, revision))
                if i % 3 != 2:
                    notice_rows.append((key, revision))
        plan = db.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?",
            ("doc", visible[90][0], 100),
        ).fetchall()
        original_candidates = db.conn.execute(
            store.CATALOG_SQLITE,
            ("doc", "", json.dumps([scope["id"], project["id"], roster_group["id"]]), 805),
        ).fetchall()
        original_candidate_bytes = sum(len(row[2].encode()) for row in original_candidates)
        assert len(original_candidates) == 407
        aggregate_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_COUNTS_SQLITE,
            (
                "reader",
                json.dumps([g["id"] for g in db.rows("group")]),
                json.dumps([scope["id"], project["id"], roster_group["id"]]),
            ),
        ).fetchall()
        key_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_KEYS_SQLITE,
            (
                json.dumps([project["id"]]),
                "reader",
                json.dumps([project["id"]]),
                json.dumps([scope["id"], project["id"], roster_group["id"]]),
                10,
                100,
            ),
        ).fetchall()
        reverse_key_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_REVERSE_KEYS_SQLITE,
            (
                json.dumps([project["id"]]),
                "reader",
                json.dumps([project["id"]]),
                json.dumps([scope["id"], project["id"], roster_group["id"]]),
                5,
                0,
            ),
        ).fetchall()
        summary_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_SUMMARY_SQLITE,
            ("doc", visible[90][0], json.dumps([scope["id"], project["id"], roster_group["id"]]), 100),
        ).fetchall()
        candidate_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_SQLITE,
            ("doc", visible[90][0], json.dumps([scope["id"], project["id"], roster_group["id"]]), 100),
        ).fetchall()
        lookup_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id IN (?,?)",
            ("notice", visible[0][1], visible[1][1]),
        ).fetchall()
        version_plan = db.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id,version FROM entries WHERE kind=? AND id IN (?,?)",
            ("doc", visible[0][0], visible[1][0]),
        ).fetchall()
    assert any("INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan)
    assert len(visible) == 405
    assert any("INDEX" in row[-1] and "kind=? AND id=?" in row[-1] for row in lookup_plan)
    reads, read_bytes, version_reads, version_bytes = Counter(), Counter(), Counter(), Counter()
    query_rows, query_bytes = Counter(), Counter()
    statements = []
    from tests.paging125 import count_versions, measure, metadata_pages

    decode, decode_summary, sql = store.Store.decode, store.Store.decode_summary, store.Store.sql

    def count_decode(db, kind, row):
        reads[kind] += 1
        read_bytes[kind] += len(row[2].encode())
        return decode(db, kind, row)

    def count_summary(db, kind, row):
        reads["doc-summary"] += 1
        read_bytes["doc-summary"] += len(row[2].encode())
        return decode_summary(db, kind, row)

    def count_sql(db, statement, args=()):
        statements.append((statement, args))
        return count_versions(
            sql(db, statement, args), statement, args, version_reads, version_bytes, query_rows, query_bytes
        )

    monkeypatch.setattr(store.Store, "decode", count_decode)
    monkeypatch.setattr(store.Store, "decode_summary", count_summary)
    monkeypatch.setattr(store.Store, "sql", count_sql)
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    expected_capability = {
        "subject": "reader",
        "display_name": "reader",
        "auditor": False,
        "admin": False,
        "catalog_paging": True,
        "catalog_views": True,
    }
    with checked_response("capability", "/api/me", params={"catalog": True}) as response:
        assert response.json() == expected_capability
    reads.clear()
    read_bytes.clear()
    statements.clear()
    with checked_response("legacy", "/api/documents") as response:
        assert [(row["id"], row["revision"]) for row in response.json()] == visible
        legacy_size = len(response.content)
    assert reads["rev"] == len(visible) + 2  # Legacy listing reads paused revisions before excluding them.
    for name, requested in (("first", 1), ("middle", 21), ("last", 41), ("clamp", 99)):
        reads.clear()
        read_bytes.clear()
        query_rows.clear()
        query_bytes.clear()
        statements.clear()
        actual = min(requested, 41)
        with checked_response(name, "/api/catalog", params={"number": requested}) as response:
            body = response.json()
            seen = body["number"], body["total"], [(row["id"], row["revision"]) for row in body["rows"]]
            assert seen == (actual, len(visible), visible[(actual - 1) * 10 : actual * 10])
        assert reads["rev"] == reads["doc"] == len(visible[(actual - 1) * 10 : actual * 10])
        assert "doc-summary" not in reads
        assert query_rows == {"aggregate": 2, "page-key": 2 * reads["doc"], "group-key": 4}
        assert read_bytes["doc"] + sum(query_bytes.values()) < original_candidate_bytes
        assert len(response.content) * 5 < legacy_size
        payload_sql = [
            statement for statement, args in statements if args and args[0] == "doc" and "payload" in statement
        ]
        version_sql = [
            statement for statement, args in statements if args and args[0] == "doc" and "payload" not in statement
        ]
        assert [q for q, _ in statements].count(store.CATALOG_COUNTS_SQLITE) == 2
        offset = (actual - 1) * 10
        size = len(visible[offset : offset + 10])
        tail_offset = len(visible) - offset - size
        expected_query = store.CATALOG_REVERSE_KEYS_SQLITE if tail_offset < offset else store.CATALOG_KEYS_SQLITE
        assert [args[-2:] for q, args in statements if q == expected_query] == [
            (size, min(offset, tail_offset))
        ] * 2
        hydrated = payload_sql
        assert len(hydrated) == 1 and hydrated[0].startswith(
            "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ("
        )
        assert version_sql and all(
            statement.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN (")
            for statement in version_sql
        )

    receipt = measure(
        app,
        reads,
        read_bytes,
        statements,
        visible,
        notice_rows,
        roster_group["id"],
        sorted(subjects + ["reader", "owner"]),
        version_reads,
        version_bytes,
        query_rows,
        query_bytes,
        monkeypatch,
    )
    receipt["metadata_pages"] = metadata_pages(
        app,
        reads,
        read_bytes,
        statements,
        version_reads,
        version_bytes,
        query_rows,
        query_bytes,
        tags,
        tag_id,
        project["id"],
        monkeypatch,
    )
    receipt["original_candidate_bytes"] = original_candidate_bytes
    receipt["plans"] = [row[-1] for row in plan + lookup_plan]
    receipt["candidate_plan"] = [row[-1] for row in candidate_plan]
    receipt["summary_plan"] = [row[-1] for row in summary_plan]
    receipt["aggregate_plan"] = [row[-1] for row in aggregate_plan]
    receipt["key_plan"] = [row[-1] for row in key_plan]
    receipt["reverse_key_plan"] = [row[-1] for row in reverse_key_plan]
    receipt["version_plan"] = [row[-1] for row in version_plan]
    assert receipt["version_plan"] == ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)"]
    assert any(
        "SEARCH entries USING INDEX" in line and "kind=? AND id>?" in line for line in receipt["candidate_plan"]
    )
    assert not any("TEMP B-TREE FOR ORDER BY" in line for line in receipt["candidate_plan"])
    assert receipt["plans"] == [
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)",
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)",
    ]
    with checked_response(
        "filtered", "/api/catalog", params={"number": 3, "metadata": tag_id, "space": project["id"]}
    ) as response:
        body = response.json()
        seen = body["total"], [(row["id"], row["revision"]) for row in body["rows"]]
        assert seen == (len(tags), tags[20:30])
    with checked_response("empty", "/api/catalog", params={"number": 5, "space": hidden["id"]}) as response:
        body = response.json()
        assert (body["number"], body["total"], body["rows"]) == (1, 0, [])
    chosen = scoped[0][0]
    reads.clear()
    query_rows.clear()
    query_bytes.clear()
    with checked_response(
        "reference", "/api/catalog", params=[("references", chosen), ("references", f"{214:032x}")]
    ) as response:
        body = response.json()
        seen = (
            [(row["id"], row["revision"]) for row in body["permitted"]],
            body["rows"],
            body["work"],
            project["id"] in body["spaces"],
        )
        assert seen == ([scoped[0]], [], True, True)
    assert reads["doc"] == 1 and query_rows["reference-key"] == 2
    with store.transaction(True) as db:
        record = db.get("group", scope["id"])
        db.put("group", {**record, "members": []})
        record = db.get("doc", visible[0][0])
        db.put("doc", {**record, "paused": True})
    remaining = [row for row in visible if row not in scoped and row != visible[0]]
    with checked_response("revoked", "/api/catalog", params={"number": 99, "references": chosen}) as response:
        body = response.json()
        seen = body["total"], body["permitted"], [(row["id"], row["revision"]) for row in body["rows"]]
        assert seen == (len(remaining), [], remaining[(body["number"] - 1) * 10 :])

    # 一覧の閲覧申請対象は題名だけ。本文・版・メタデータ・引用資格は混ぜない。
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        w.configure("field", "プロジェクト", {"label": "プロジェクト", "visibility": "全員", "expected": 0})
        restricted = group(w, name="閲覧申請対象")
        locked = update(w, doc(w, restricted, request_access=True, access_steps=["person/owner"]))
        group(w, "部署", name="審査担当の所属", members=["reviewer"])
        db.put("notice", dict(id=locked["published"], document=locked["id"]))
        pending = update(w, doc(w, restricted, steps=["person/reviewer"]))
        assert pending["draft"] and not pending["published"]
    app.dependency_overrides[principal] = lambda: ("outsider", False, False)
    with checked_response(
        "locked", "/api/catalog", params={"number": 1, "space": restricted["id"], "references": locked["id"]}
    ) as response:
        body = response.json()
        found = [(row["id"], row["revision"], row["metadata"], row["requires_request"]) for row in body["rows"]]
        seen = body["total"], found, body["permitted"], body["work"]
        assert seen == (1, [(locked["id"], None, {}, True)], [], False)
    with checked_response(
        "locked-notice", "/api/notices", params={"limit": 10, "after": visible[-1][0]}
    ) as response:
        assert all(row["id"] != locked["id"] for row in response.json())
    app.dependency_overrides[principal] = lambda: ("reviewer", False, False)
    with checked_response("outside-reviewer", "/api/catalog") as response:
        body = response.json()
        assert body["work"] is True and body["rows"] == []

    # 旧SELECTと同じ判定を、新旧同一payload・現在の認可状態で比較する。
    from tests.paging125 import equivalent, sql_dialect

    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        parent = group(w, "部署", name="継承閲覧範囲", viewers=[scope["id"]])
        child = group(w, parent=parent["id"], name="継承公開")
        inherited = update(w, doc(w, child))
        multiple = update(w, doc(w, restricted, viewers=[hidden["id"], scope["id"]]))
        # 旧writer相当の既存Store更新。別の投影台帳を更新しない。
        member = db.get("group", scope["id"])
        db.put("group", {**member, "members": ["reader"]})
        for key in (locked["published"], inherited["published"], multiple["published"]):
            rev = db.get("rev", key)
            db.put("rev", {**rev, "metadata": [tag_id]})
    targets = [locked["id"], inherited["id"], multiple["id"], chosen]
    expected_access = {"reader": {inherited["id"], multiple["id"], chosen}, "outsider": set()}
    before_equivalent = equivalent(app, principal, monkeypatch, targets, tag_id, restricted["id"], expected_access)
    assert before_equivalent == 36
    with store.transaction(True) as db:
        row = db.get("doc", multiple["id"])
        db.put("doc", {**row, "viewers": [hidden["id"]]})
        row = db.get("doc", inherited["id"])
        db.put("doc", {**row, "paused": True})
        actor = Wiki(db, RevisionObjects(), "outsider")
        request_row = actor.request_access(locked["id"])
        Wiki(db, RevisionObjects(), "owner", admin=True).access_vote(
            request_row["id"], request_row["generation"], True
        )
    expected_access = {"reader": {chosen}, "outsider": {locked["id"]}}
    after_equivalent = equivalent(app, principal, monkeypatch, targets, tag_id, restricted["id"], expected_access)
    assert after_equivalent == 36
    dsql_sql_contract = sql_dialect()
    assert dsql_sql_contract is True
    receipt.update(equivalent=[before_equivalent, after_equivalent], dsql_sql_contract=dsql_sql_contract)
    request.node.user_properties.append(("paging125", json.dumps(receipt, sort_keys=True)))


def test_storage_route_journey(client, monkeypatch, request):
    """全業務HTTP入口を合成SQLiteで実行し、許可対象の物理行・確定版・拒否時の副作用と未実測の箇所を照合する。"""
    import json

    from packages.backend.src.api import app
    from packages.tools.testing.operation_contract import Contract
    from tests.storage_routes97 import http_storage

    contract = Contract()
    result = http_storage(client, monkeypatch, request.node.user_properties, contract)
    observed = contract.result()
    assert observed.keys() == contract.cases.keys()
    request.node.user_properties.append(("operation_contract", json.dumps(observed, sort_keys=True)))
    routes = {
        tuple(row["route"][:2])
        for row in result["routes"].values()
        if row["route"][2] < 300 and row["route"][0] != "WORKER"
    }
    from fastapi.routing import APIRoute

    required = {
        (method, route.path)
        for route in app.routes
        if isinstance(route, APIRoute) and route.include_in_schema
        for method in route.methods
    }
    assert routes == required, sorted(required - routes)
    from packages.tools.testing.storage_routes import validate_receipt

    assert validate_receipt(result)[0] == result["static"]["write_rows"] - 1
    request.node.user_properties.append(
        ("storage_route97", json.dumps(result, ensure_ascii=False, sort_keys=True))
    )


def test_storage_route_guard(tmp_path, expected_error):
    """既知種別の未登録更新・別行の確定・拒否後の書込み・証跡欠落を許さない。"""
    import json
    import shutil
    from pathlib import Path

    from packages.tools.testing.storage_routes import check_writers, static_summary, validate_receipt
    from packages.tools.testing.storage_trace import checked

    for base in ("packages/backend/src", "packages/database/src"):
        shutil.copytree(base, tmp_path / base, ignore=shutil.ignore_patterns("__pycache__"))
    assert check_writers(tmp_path)
    path = tmp_path / "packages/backend/src/activity.py"
    original = path.read_text()
    path.write_text(original + '\ndef surprise(wiki): wiki.db.put("doc", {"id": "other"})\n')
    with expected_error(ValueError, match="未登録または消失した更新箇所"):
        check_writers(tmp_path)
    path.write_text(original)
    event = ("UPDATE", "doc", "other")
    tx = [("BEGIN", None, None), event, ("COMMIT", None, None)]
    other = {("doc", "other"): (1, {"id": "other"})}
    with expected_error(ValueError, match="許可した更新行"):
        checked([event], tx, other, {("doc", "other"): (2, {"id": "other"})}, set())
    with expected_error(ValueError, match="拒否・障害時"):
        checked([], [("BEGIN", None, None), ("COMMIT", None, None)], other, other, set(), rollback=True)
    with expected_error(ValueError, match="読取りの再開前"):
        checked(
            [event],
            [tx[0], event, ("ROLLBACK", None, None), tx[0], tx[-1]],
            other,
            other,
            set(),
            attempted={("doc", "other")},
            allow_read_renewal=True,
        )
    from packages.tools.testing.storage_routes import row_reference_scope

    baseline = row_reference_scope(tmp_path)
    assert "audit-trace" in baseline and "group" not in baseline
    for expression in (
        "wiki.row(kind, key)",
        'alias.row("audit-trace", key)',
        "read = wiki.row",
        'getattr(wiki, "row")',
    ):
        path.write_text(original + f"\ndef surprise(wiki, key, kind, alias): {expression}\n")
        with expected_error(ValueError, match="Wiki.row"):
            row_reference_scope(tmp_path)
    path.write_text(original + '\ndef surprise(wiki, key): wiki.row("audit-trace", key)\n')
    assert set(row_reference_scope(tmp_path)) == set(baseline) - {"audit-trace"}
    path.write_text(original)
    delegated = tmp_path / "packages/backend/src/wiki.py"
    old = delegated.read_text()
    delegated.write_text(old.replace("result = self.db.get(kind, key)", 'result = self.db.get("doc", key)'))
    with expected_error(ValueError, match="DB委譲"):
        row_reference_scope(tmp_path)
    delegated.write_text(old)

    from packages.tools.testing.storage_inventory import INVARIANTS

    cases = json.loads(Path("packages/tools/testing/storage_route_cases.json").read_text())
    version = "audit-trace" if "audit-trace" in INVARIANTS else "ordinary"
    static = static_summary()
    sites = [
        (f, fn, line, kind, method)
        for kind, _, f, fn, line, method in check_writers()
        if (f, fn, kind, method) != ("activity.py", "bookmark", "hidden-view", "remove")
    ]
    from packages.tools.testing.storage_inventory import sources

    all_sites = sources()
    row_kinds = {kind for kind, op, _, _, _, method in all_sites if op == "R" and method == "row"}
    reads = [
        (f, fn, line, kind, method)
        for kind, op, f, fn, line, method in all_sites
        if op == "R" and ((f, fn, method) != ("wiki.py", "row", "get") or kind in row_kinds)
    ]
    candidate = {
        "routes": cases[version],
        "static": static,
        "observed_sites": sites,
        "observed_reads": reads,
        "called_reads": reads,
    }
    assert validate_receipt(candidate)[0] == static["write_rows"] - 1
    with expected_error(ValueError, match="実測が欠落"):
        validate_receipt(candidate | {"observed_sites": sites[1:]})
    with expected_error(ValueError, match="読取りの呼出し"):
        validate_receipt(candidate | {"called_reads": []})
    if version == "audit-trace":
        with expected_error(ValueError, match="未実測の読取り"):
            validate_receipt(candidate | {"observed_reads": reads[1:], "called_reads": reads[1:]})
    with expected_error(ValueError, match="読取りの実SQL"):
        validate_receipt(candidate | {"observed_reads": []})
    with expected_error(ValueError, match="工程・実行SQL"):
        validate_receipt(candidate | {"routes": {}})
    from packages.tools.testing.storage_evidence import ROUTE_KEY, ROUTE_NODE, direct_assertions, receipt

    values = {ROUTE_KEY: [json.dumps(candidate)], "assertion_line": list(map(str, direct_assertions(ROUTE_NODE)))}
    assert receipt(values, ROUTE_NODE)
    with expected_error(ValueError, match="欠落"):
        receipt({}, ROUTE_NODE)
    with expected_error(ValueError, match="未実行"):
        receipt(values | {"assertion_line": []}, ROUTE_NODE)


def test_storage_record_model_replay(client, monkeypatch):
    """有限保存モデルの再申請履歴・決定理由・二人の個人領域を実HTTPと確定したSQLite行で対応させる。"""
    import hashlib

    from packages.backend.src.api import app, principal
    from packages.tools.testing.storage_trace import Observer, object_snapshot, snapshot

    owner, peer, reader, lead = "owner", "peer", "reader", "lead"
    actor = [owner, False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def login(subject):
        actor[:] = [subject, False, subject == owner]

    def call(method, path, payload=None, status=200):
        response = client.request(method, "/api/" + path, json=payload)
        assert response.status_code == status, (path, response.status_code, response.text)
        return response.json()

    def identity(text):
        return hashlib.sha256(text.encode()).hexdigest()

    person_group = call(
        "POST",
        "groups",
        {"kind": "プロジェクト", "name": "保存形式合成", "leaders": [owner, lead], "members": [peer]},
        201,
    )
    doc = call(
        "POST",
        "documents",
        {
            "project": person_group["id"],
            "request_access": True,
            "access_steps": ["person/" + lead],
        },
        201,
    )
    key = doc["id"]
    path = "documents/" + key
    published = call(
        "POST",
        path + "/revisions",
        {
            "title": "確定原本",
            "sections": [{"heading": "手続", "text": "公開の内容"}],
            "expected": doc["sequence"],
        },
        201,
    )
    revision = published["published"]
    assert revision and published["draft"] is None

    observer = Observer(monkeypatch)

    def rejected(method, resource, data, status):
        before, objects = snapshot(), object_snapshot()
        with observer.capture():
            result = call(method, resource, data, status)
        observer.receipt(before, snapshot(), set(), rollback=True)
        assert object_snapshot() == objects
        return result

    login(reader)
    request = call("POST", path + "/access-requests", status=201)
    request_id = identity(key + "/" + reader)
    access_path = "access-requests/" + request_id
    assert (request["id"], request["status"], request["generation"]) == (request_id, "承認待ち", 1)
    withdrawn = call("POST", access_path + "/withdrawal", {"expected": 1})
    assert withdrawn["generation"] == 2 and withdrawn["status"] == "取下げ"
    previous = snapshot()["access", request_id][1]
    reapplied = call("POST", path + "/access-requests", status=201)
    history_id = request_id + "/2"
    assert snapshot()["access-history", history_id] == (1, previous | {"id": history_id})
    assert reapplied["generation"] == 3 and reapplied["status"] == "承認待ち"
    login(lead)
    returned = call("POST", access_path + "/votes", {"expected": 3, "accept": False, "reason": "要再確認"})
    assert returned["generation"] == 4 and returned["status"] == "差戻し"
    before_return = snapshot()["access", request_id][1]
    login(reader)
    renewed = call("POST", path + "/access-requests", status=201)
    history_id2 = request_id + "/4"
    assert snapshot()["access-history", history_id2] == (1, before_return | {"id": history_id2})
    assert snapshot()["access-history", history_id] == (1, previous | {"id": history_id})
    assert renewed["generation"] == 5 and renewed["status"] == "承認待ち"
    assert rejected("POST", access_path + "/votes", {"expected": 5, "accept": True, "reason": "自己判断"}, 403)
    login(lead)
    approved = call("POST", access_path + "/votes", {"expected": 5, "accept": True, "reason": "妥当な理由"})
    assert approved["generation"] == 6 and approved["status"] == "承認済み"
    assert rejected("POST", access_path + "/votes", {"expected": 5, "accept": False, "reason": "古い判断"}, 409)
    rows = snapshot()
    decisions = {identity: data for (kind, identity), (_, data) in rows.items() if kind == "decision"}
    assert set(decisions) == {"access/" + request_id + "/4", "access/" + request_id + "/6"}
    for generation, event_kind, reason in ((4, "閲覧差戻し", "要再確認"), (6, "閲覧承認", "妥当な理由")):
        decision_key = f"access/{request_id}/{generation}"
        decision = decisions[decision_key]
        event = rows["audit", decision["event"]][1]
        assert (
            decision["id"],
            decision["actor"],
            decision["author"],
            decision["document"],
            decision["revision"],
            decision["result"],
            decision["reason"],
        ) == (
            decision_key,
            lead,
            reader,
            key,
            revision,
            event_kind,
            reason,
        )
        assert (event["actor"], event["document"], event["revision"], event["kind"], event["decision_key"]) == (
            lead,
            key,
            revision,
            event_kind,
            decision_key,
        )
        index = event["trace"].replace("-", "") + "/" + event["id"].removeprefix("y/")
        assert rows["audit-trace", index][1] == {"id": index, "event": event["id"]}

    doc_before = snapshot()["doc", key][1]
    objects_before = object_snapshot()
    draft_path = path + "/personal-draft"
    # The document's sequence is a business value independent of physical fences.
    expected = doc_before["sequence"]
    draft = {"title": "個人用", "text": "## 案\n合成内容", "generation": 0, "expected": expected}
    file = {"name": "確認.txt", "data": "YWJj"}
    login(owner)
    saved = call("PUT", draft_path, draft | {"attachments": [file]})
    assert (saved["generation"], saved["attachments"]) == (1, [file])
    owner_key = identity(owner + "\0" + key)
    peer_key = identity(peer + "\0" + key)
    login(peer)
    other = call("PUT", draft_path, draft | {"title": "別人用", "attachments": []})
    assert (other["generation"], other["attachments"], other["title"]) == (1, [], "別人用")
    peer_row = snapshot()["personal-draft", peer_key]
    login(owner)
    assert rejected("PUT", draft_path, draft | {"attachments": []}, 409)
    slots = snapshot()["personal-draft", owner_key][1]["attachment_slots"]
    assert slots == [owner_key + "/0"]
    assert snapshot()["personal-draft-file", slots[0]][1] == {"id": slots[0], **file}
    cleared = call("PUT", draft_path, draft | {"generation": 1, "attachments": []})
    assert (cleared["generation"], cleared["attachments"]) == (2, [])
    assert snapshot()["personal-draft", owner_key][1]["attachment_slots"] == []
    assert snapshot()["personal-draft-file", slots[0]][1] == {"id": slots[0]}
    assert snapshot()["personal-draft", peer_key] == peer_row
    assert snapshot()["doc", key][1] == doc_before and object_snapshot() == objects_before
    login(peer)
    assert call("GET", draft_path)["draft"] == other

    bookmark = {"action": "追加", "revision": revision}
    shelf = "shelf/" + key
    login(owner)
    assert call("PUT", shelf, bookmark) == {"favorite": True}
    login(peer)
    assert call("PUT", shelf, bookmark) == {"favorite": True}
    favorite_peer = snapshot()["favorite", peer_key]
    login(owner)
    assert call("PUT", shelf, bookmark | {"action": "解除"}) == {"favorite": False}
    assert ("favorite", owner_key) not in snapshot() and snapshot()["favorite", peer_key] == favorite_peer
    assert call("PUT", shelf, bookmark) == {"favorite": True}
    assert call("PUT", shelf, bookmark | {"action": "履歴から削除"}) == {"favorite": True}
    state = snapshot()
    assert state["hidden-view", owner_key][1]["owner"] == owner
    assert ("hidden-view", peer_key) not in state and state["favorite", peer_key] == favorite_peer

    notice = {"target": person_group["id"], "title": "合成通知", "nonce": "storage-records"}
    preview = call("POST", "bulletins", notice)
    sent = call("POST", "bulletins", notice | {"receipt": preview["receipt"]})
    assert sent["sent"] is True
    owner_notice = next(row for row in call("GET", "messages")["items"] if row["title"] == notice["title"])
    call("PUT", "messages/" + owner_notice["id"] + "/read")
    login(peer)
    peer_notice = next(row for row in call("GET", "messages")["items"] if row["title"] == notice["title"])
    assert owner_notice["id"] != peer_notice["id"] and peer_notice["read"] is False
    assert rejected("PUT", "messages/" + owner_notice["id"] + "/read", None, 404)
    call("PUT", "messages/" + peer_notice["id"] + "/read")
    rows = snapshot()
    assert rows["read-receipt", owner_notice["id"]][1] == {"id": owner_notice["id"], "owner": owner}
    assert rows["read-receipt", peer_notice["id"]][1] == {"id": peer_notice["id"], "owner": peer}


def test_paged_candidates_remaining(client, monkeypatch, request):
    """権限で先に候補を絞り、文書・通知・検索の旧応答同値と名簿の各ページの実SQL・読取量を保証する。"""
    import json

    from packages.backend.src.wiki import Wiki
    from tests.paging125 import remaining_measurements
    from tests.test_publication import group

    keys = {actor: [] for actor in ("reader", "outsider")}
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        groups = {actor: group(w, "部署", name="合成 " + actor, members=[actor])["id"] for actor in keys}
        project = group(w)
        subjects = [f"person-{i:04}" for i in range(805)] + ["reader"]
        roster = group(w, "部署", name="合成名簿", members=subjects)
        for subject in [*subjects, "owner"]:
            db.put("profile", dict(id=subject, name="合成 " + subject, display_name=subject))
        # 密な非許可群と、まばらな許可文書を混在させる。二人とも閲覧可能な文書は別々。
        locked = group(w, "部署", name="対象外")
        for i in range(805):
            key, revision = f"{i + 1:032x}", f"{2000 + i:032x}"
            actor = "reader" if i % 9 == 0 else "outsider" if i % 7 == 0 else None
            scope = groups[actor] if actor else locked["id"]
            db.put(
                "doc",
                dict(
                    id=key,
                    owner="owner",
                    sequence=1,
                    project=project["id"],
                    viewers=[scope],
                    published=revision,
                    draft=None,
                    steps=[],
                ),
            )
            db.put("rev", dict(id=revision, document=key, title=f"合成復旧手順 {i}", number=1))
            db.put("notice", dict(id=revision, document=key))
            extra = " 末尾専用語" if i == 804 else ""
            sections = [dict(heading="復旧", text=f"復旧手順 {i}" + extra)]
            w.objects.save(revision, {"sections": sections})
            db.put("index", dict(id=revision, sections=sections))
            if actor:
                keys[actor].append(key)
        plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_SQLITE, ("doc", "", json.dumps([groups["reader"]]), 20)
        ).fetchall()
    assert all(len(values) > 80 for values in keys.values())
    assert any("SEARCH entries USING INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan)
    assert not any("TEMP B-TREE FOR ORDER BY" in row[-1] for row in plan)
    result = remaining_measurements(client, monkeypatch, tuple(keys), {**groups, "roster": roster["id"]}, keys)
    assert len(result) == 18
    request.node.user_properties.append(
        (
            "paging_remaining138",
            json.dumps(
                {
                    "dataset_documents": 805,
                    "dataset_roster": 807,
                    "plan": plan,
                    "measurements": result,
                    "revocation_rechecked": True,
                    "dsql_execution": False,
                },
                sort_keys=True,
            ),
        )
    )


def test_storage_governance_model_replay(client, monkeypatch):
    """設定世代・組織確認票・周知・問い合わせ・規程評価・監査出力の確定記録を実HTTPで照合し拒否時の副作用を防ぐ。"""
    from packages.backend.src.api import app, principal
    from packages.tools.testing.storage_trace import Observer, object_snapshot, snapshot

    actor = ["owner", True, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def login(subject, admin=False, auditor=False):
        actor[:] = [subject, auditor, admin]

    def call(method, path, data=None, status=200, headers=None):
        response = client.request(method, "/api/" + path, json=data, headers=headers)
        assert response.status_code == status, (path, response.status_code, response.text)
        return response.json()

    observer = Observer(monkeypatch)

    def denied(method, path, data, status, attempted=()):
        before, objects = snapshot(), object_snapshot()
        with observer.capture():
            result = call(method, path, data, status)
        observer.receipt(before, snapshot(), set(), rollback=True, attempted=attempted)
        assert object_snapshot() == objects
        return result

    # 業務世代と物理版を区別し、未認可・古い書込みを拒む。
    field = {"label": "分類", "visibility": "全員", "expected": 0}
    saved_field = call("PUT", "metadata/category", field)
    assert snapshot()["field", "category"] == (1, saved_field)
    policy = call("PUT", "approval-policy", {"expected": 0, "steps": [], "access_steps": []})
    assert snapshot()["policy", "workflow"][1]["generation"] == 1 and policy["generation"] == 1
    assert denied("PUT", "approval-policy", {"expected": 0}, 409)
    login("peer")
    assert denied("PUT", "metadata/category", field | {"expected": 1}, 403)
    assert denied("PUT", "approval-policy", {"expected": 1}, 403)
    body = {"name": "同名", "display_name": "別人", "expected": 0}
    peer = call("PUT", "profile", body)
    peer_row = snapshot()["profile", "peer"]
    assert peer_row == (1, peer)
    assert denied("PUT", "profile", body | {"id": "owner"}, 422)
    assert denied("PUT", "profile", body, 409)
    login("owner", True, True)
    own = call("PUT", "profile", body | {"display_name": "本人"})
    assert snapshot()["profile", "owner"] == (1, own)
    assert snapshot()["profile", "peer"] == peer_row

    team = {"kind": "プロジェクト", "name": "合成組織", "leaders": ["owner", "lead"], "members": ["peer"]}
    parent = call("POST", "groups", {"kind": "部署", "name": "上位", "leaders": ["owner"]}, 201)
    project = call("POST", "groups", team | {"parent": parent["id"]}, 201)
    group_path = "groups/" + project["id"]
    group_row = snapshot()["group", project["id"]]
    assert group_row[0] == 1 and group_row[1]["parent"] == parent["id"] and group_row[1]["generation"] == 1
    assert denied("PUT", group_path, team | {"expected": project["generation"]}, 409)
    login("peer")
    assert denied("PUT", group_path, team | {"parent": parent["id"], "expected": 1}, 403)
    login("owner", True, True)
    org_path = "organization-changes"
    command = {"action": "削除", "target": parent["id"]}
    # 参照のない組織だけに対し、確認後の更新で古い票が失効することを検証する。
    unused = call("POST", "groups", team | {"name": "削除対象", "members": []}, 201)
    command = command | {"target": unused["id"]}
    first = call("POST", org_path + "/preview", command)
    changed = call("PUT", "groups/" + unused["id"], team | {"name": "名称変更", "members": [], "expected": 1})
    assert changed["generation"] == 2
    assert denied(
        "POST",
        org_path,
        {"change": command, "receipt": first["receipt"]},
        409,
        attempted={("governance", "administrators")},
    )
    ticket = call("POST", org_path + "/preview", command)
    assert ticket["receipt"] != first["receipt"]
    accepted = call("POST", org_path, {"change": command, "receipt": ticket["receipt"]})
    saved = snapshot()
    assert ("group", unused["id"]) not in saved
    org_row = saved["org-audit", ticket["receipt"]]
    assert org_row == (1, accepted) and accepted["actor"] == "owner"
    assert accepted["command"] == command | {"parent": None} and accepted["impact"] == ticket
    before = snapshot()
    assert call("POST", org_path, {"change": command, "receipt": ticket["receipt"]}) == accepted
    assert snapshot() == before

    bulletin = {"target": project["id"], "title": "合成周知", "nonce": "model139"}
    preview = call("POST", "bulletins", bulletin)
    assert (
        preview["count"] == 3 and preview["sent"] is False and ("bulletin", preview["receipt"]) not in snapshot()
    )
    call("POST", "bulletins", bulletin | {"receipt": preview["receipt"]})
    published_bulletin = snapshot()["bulletin", preview["receipt"]]
    assert published_bulletin[0] == 1 and published_bulletin[1]["people"] == ["lead", "owner", "peer"]
    assert published_bulletin[1]["target"] == project["id"] and published_bulletin[1]["actor"] == "owner"
    call("POST", "bulletins", bulletin | {"receipt": preview["receipt"]})
    assert snapshot()["bulletin", preview["receipt"]] == published_bulletin
    call("PUT", group_path, team | {"parent": parent["id"], "expected": 1, "members": []})
    assert denied("POST", "bulletins", bulletin | {"receipt": preview["receipt"]}, 409)
    login("peer")
    assert call("GET", "messages")["items"] == []

    # 本人の回答受付と担当者交代の世代・監査・通知を、確定済みの物理行で照合する。
    login("reporter")
    answer = call("POST", "answers", {"query": "未登録の合成質問"})
    trace = answer["request_id"]
    entry = call(
        "POST",
        "activity/" + trace + "/inquiries",
        status=200,
        headers={"X-Fumitsugi-Answer": answer["inquiry_proof"]},
    )
    key = entry["id"]
    thread = "inquiry-threads/" + key
    login("owner", True)
    call("POST", thread, {"action": "引受", "expected": 0})
    login("lead", True)
    call("POST", thread, {"action": "引継", "expected": 1})
    login("owner", True)
    assert denied("POST", thread, {"action": "回答", "expected": 2, "answer": "旧担当"}, 403)
    login("lead", True)
    reply = call("POST", thread, {"action": "回答", "expected": 2, "answer": "合成回答"})
    assert reply["generation"] == 3 and reply["status"] == "回答済み"
    answered = snapshot()
    assert answered["inquiry-notice", key][1]["recipient"] == "reporter"
    assert denied("POST", thread, {"action": "回答", "expected": 2, "answer": "重複"}, 409)
    login("reporter")
    assert any(row["kind"] == "問い合わせ回答" for row in call("GET", "messages")["items"])
    call("POST", thread, {"action": "確認", "expected": 3})
    rows = snapshot()
    persisted = rows["inquiry", key][1]
    expected_events = [
        ("reporter", "受付"),
        ("owner", "引受"),
        ("lead", "引継"),
        ("lead", "回答"),
        ("reporter", "確認"),
    ]
    assert persisted["generation"] == 4 and persisted["status"] == "完了" and persisted["trace"] == trace
    assert [(event["actor"], event["operation"]) for event in persisted["history"]] == expected_events
    ids = [key, *(key + "/" + str(generation) for generation in range(1, 5))]
    assert {identifier for kind, identifier in rows if kind == "inquiry-audit"} == set(ids)
    assert [
        (rows["inquiry-audit", identifier][1]["actor"], rows["inquiry-audit", identifier][1]["operation"])
        for identifier in ids
    ] == expected_events
    assert all(rows["inquiry-audit", identifier][1]["trace"] == trace for identifier in ids)
    assert rows["inquiry-notice", key] == answered["inquiry-notice", key]
    assert denied("POST", thread, {"action": "確認", "expected": 3}, 409)

    # 規程の確定主体、評価対象の公開版、拒否時の無更新、取得記録を分ける。
    login("owner", True, True)
    doc = call("POST", "documents", {"project": project["id"]}, 201)
    path = "documents/" + doc["id"]
    content = {
        "title": "合成手順",
        "sections": [{"heading": "復旧", "text": "再開する"}],
        "expected": doc["sequence"],
    }
    version = call("POST", path + "/revisions", content, 201)
    revision = version["published"]
    rule = call("POST", "rules", {"project": project["id"], "title": "復旧規程", "checks": ["復旧"]}, 201)
    rule_path = "rules/" + rule["id"]
    assert snapshot()["rule", rule["id"]] == (1, rule)
    assert denied("POST", rule_path + "/approve", None, 403)
    login("lead", True, True)
    fact = {
        "check": "復旧",
        "document": doc["id"],
        "revision": revision,
        "section": 1,
        "quote": "再開する",
        "holds": True,
    }
    assert denied("POST", rule_path + "/reviews", {"facts": [fact]}, 403)
    approved = call("POST", rule_path + "/approve")
    assert snapshot()["rule", rule["id"]] == (2, approved)
    assert approved["approved_by"] == "lead" and approved["project"] == project["id"]
    assert denied(
        "POST",
        rule_path + "/reviews",
        {"facts": [fact | {"quote": "不一致"}]},
        422,
        attempted={("group", project["id"])},
    )
    review = call("POST", rule_path + "/reviews", {"facts": [fact]}, 201)
    assert snapshot()["review", review["id"]] == (1, review)
    assert review["rule"] == rule["id"] and review["project"] == project["id"] and review["reviewer"] == "lead"
    assert review["trace"][0]["evidence"] == fact | {"heading": "復旧"}
    assert call("GET", "reviews/" + review["id"]) == review
    login("owner", True, True)
    new = call("POST", path + "/revisions", content | {"expected": version["sequence"]}, 201)
    assert new["published"] != revision
    login("lead", True, True)
    assert denied("POST", rule_path + "/reviews", {"facts": [fact]}, 404, attempted={("group", project["id"])})
    assert snapshot()["review", review["id"]] == (1, review)
    # 現行の監査権限がない本人の取得は記録しない。許可された取得は結果数を監査する。
    login("peer")
    assert denied("POST", "audit-export?document=" + doc["id"], None, 403)
    login("owner", True, True)
    output = call("POST", "audit-export?document=" + doc["id"])
    exports = [row for (kind, _), (_, row) in snapshot().items() if kind == "audit-export"]
    assert len(exports) == 1 and exports[0]["actor"] == "owner" and exports[0]["count"] == len(output)
    assert output and all(event["document"] == doc["id"] for event in output)
    assert call("POST", "audit-export?document=" + doc["id"] + "&start=2100-01-01") == []
    exports = [row for (kind, _), (_, row) in snapshot().items() if kind == "audit-export"]
    assert len(exports) == 2 and sorted(row["count"] for row in exports) == [0, len(output)]
    assert all(row["actor"] == "owner" for row in exports)


def test_workspace_metrics_pages(client, request, checked_response, monkeypatch):
    """編集・承認と閲覧状況は現在の権限で絞って件数・順序を維持し、ページの応答だけを返す。"""
    import json

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_http_contracts import db_snapshot
    from tests.test_publication import doc, group, update

    monkeypatch.delenv("QUEUE_URL", raising=False)
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        scope = group(w, "部署", members=["reviewer"])
        hidden = group(w, "部署", name="非表示")
        project = group(w, members=["reviewer"])
        for i in range(27):
            steps = ["person/reviewer"] if i < 13 else []
            if i in (25, 26):
                doc(w, project, viewers=[scope["id"]])
            else:
                item = update(w, doc(w, project, viewers=[scope["id"]], steps=steps))
                if i == 24:
                    db.put("doc", {**item, "paused": True})
        concealed = update(w, doc(w, project, viewers=[hidden["id"]]))
        assert concealed["published"]
    receipt = {}
    before = db_snapshot()
    for actor, auditor, admin in (("reviewer", True, False), ("owner", False, True), ("outsider", False, False)):
        app.dependency_overrides[principal] = lambda a=actor, u=auditor, m=admin: (a, u, m)
        for mode, options in (
            ("enabled", {"params": {"catalog": True}}),
            ("omitted", {}),
            ("disabled", {"params": {"catalog": False}}),
        ):
            expected_result = (
                (actor, True, True, True, True) if mode == "enabled" else (actor, None, None, False, False)
            )
            with checked_response(actor + "-identity-" + mode, "/api/me", **options) as response:
                identity = response.json()
                seen = (
                    identity["subject"],
                    identity.get("catalog_paging"),
                    identity.get("catalog_views"),
                    "catalog_paging" in identity,
                    "catalog_views" in identity,
                )
                assert seen == expected_result
                assert db_snapshot() == before
        former_work = client.get("/api/documents", params={"workspace": True})
        former_public = client.get("/api/documents")
        old_work, old_public = former_work.json(), former_public.json()
        pending = [row for row in old_work if (row.get("progress") or {}).get("can_vote")]
        others = [row for row in old_work if row not in pending]
        measured = [row for row in old_public if row["can_view_metrics"]]
        if actor == "reviewer":
            assert len(pending) == 13 and len(others) == 14 and len(measured) == 11
            assert all(row["id"] != concealed["id"] for row in old_work + old_public)
        elif actor == "outsider":
            assert not old_work and not old_public
        old_sizes = {}
        for view, expected in (("workspace", pending + others), ("metrics", measured)):
            last = max(1, (len(expected) + 9) // 10)
            seen_ids = []
            old_sizes[view] = len((former_work if view == "workspace" else former_public).content)
            pages = []
            for requested in range(1, last + 1):
                options = {"params": {"view": view, "number": requested}}
                if requested == 1:
                    expected_result = (
                        1,
                        len(expected),
                        expected[:10],
                        len(pending) if view == "workspace" else None,
                        view == "workspace",
                    )
                    with checked_response(actor + "-" + view + "-first", "/api/catalog", **options) as response:
                        page = response.json()
                        seen = (
                            page["number"],
                            page["total"],
                            page["rows"],
                            page.get("pending_total"),
                            "pending_total" in page,
                        )
                        assert seen == expected_result
                        assert db_snapshot() == before
                else:
                    response = client.get("/api/catalog", **options)
                assert response.status_code == 200
                page = response.json()
                assert page["number"] == requested and page["total"] == len(expected)
                assert page["rows"] == expected[(requested - 1) * 10 : requested * 10]
                if view == "workspace":
                    assert page["pending_total"] == len(pending)
                else:
                    assert "pending_total" not in page
                seen_ids.extend(row["id"] for row in page["rows"])
                pages.append(len(response.content))
            assert seen_ids == [row["id"] for row in expected] and len(seen_ids) == len(set(seen_ids))
            clamp = client.get("/api/catalog", params={"view": view, "number": 99}).json()
            assert clamp["number"] == last and clamp["rows"] == expected[(last - 1) * 10 :]
            for filter_name in ("space", "metadata"):
                filtered = client.get(
                    "/api/catalog", params={"view": view, "number": 1, filter_name: "不存在"}
                ).json()
                assert (filtered["number"], filtered["total"], filtered["rows"]) == (1, 0, [])
            if len(expected) > 10:
                assert max(pages) < old_sizes[view]
            receipt[actor + "-" + view] = dict(
                total=len(expected), pending=len(pending), page_bytes=pages, former_bytes=old_sizes[view]
            )
        expected_result = (1, False)
        with checked_response(actor + "-public-omitted", "/api/catalog", params={"number": 1}) as response:
            general = response.json()
            seen = general["number"], "pending_total" in general
            assert seen == expected_result
            assert db_snapshot() == before
        expected_result = general
        with checked_response(
            actor + "-public-explicit", "/api/catalog", params={"number": 1, "view": "public"}
        ) as response:
            explicit_public = response.json()
            seen = explicit_public
            assert seen == expected_result
            assert db_snapshot() == before
        assert general == explicit_public and "pending_total" not in general
        if actor == "reviewer":
            key = pending[-1]["id"]
            detail = client.get("/api/documents", params={"workspace": True, "document": key})
            assert detail.status_code == 200 and [row["id"] for row in detail.json()] == [key]
    with store.transaction(True) as db:
        membership = db.get("group", scope["id"])
        db.put("group", {**membership, "members": []})
    app.dependency_overrides[principal] = lambda: ("reviewer", True, False)
    before = db_snapshot()
    expected_result = (1, 0, [])
    for view in ("workspace", "metrics"):
        with checked_response("revoked-" + view, "/api/catalog", params={"view": view, "number": 99}) as response:
            page = response.json()
            seen = page["number"], page["total"], page["rows"]
            assert seen == expected_result
            assert db_snapshot() == before
    denied = client.get("/api/documents", params={"workspace": True, "document": key})
    assert denied.status_code == 200 and denied.json() == []
    request.node.user_properties.append(("workspace_views141", json.dumps(receipt, sort_keys=True)))


def test_archived_document_revoked_during_read(client, monkeypatch, tmp_path, request):
    """公開履歴の旧版読取と監査確定の間で編集資格が失効した場合に、原本を返さず監査を増やさない。"""
    import json
    import sqlite3

    from packages.tools.testing.storage_trace import Observer, changed, object_snapshot, snapshot
    from tests.test_governance import session111

    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    with sqlite3.connect(tmp_path / "wiki.db") as db:
        db.execute("PRAGMA journal_mode=WAL")

    owner, writer = "archive-owner", "archive-writer"
    group = {"kind": "プロジェクト", "name": "旧版確認", "leaders": [owner], "members": [writer]}
    status, created, _ = session111(owner, "/api/groups", method="POST", body=group, admin=True)
    assert status == 201
    project = created["id"]
    status, doc, _ = session111(owner, "/api/documents", method="POST", body={"project": project}, admin=True)
    assert status == 201
    key = doc["id"]
    path = "/api/documents/" + key
    old_content = {"title": "確定旧版", "sections": [{"heading": "手順", "text": "合成原本旧版"}]}
    status, first, _ = session111(
        owner, path + "/revisions", method="POST", body=old_content | {"expected": doc["sequence"]}, admin=True
    )
    assert status == 201 and first["published"]
    revision = first["published"]
    new_content = {"title": "現行版", "sections": [{"heading": "手順", "text": "合成原本新版"}]}
    status, second, _ = session111(
        owner, path + "/revisions", method="POST", body=new_content | {"expected": first["sequence"]}, admin=True
    )
    assert status == 201 and second["published"] != revision
    archive = path + "/versions/" + revision
    observer = Observer(monkeypatch, record_sites=True)
    before, objects = snapshot(), object_snapshot()
    with observer.capture():
        status, result, _ = session111(writer, archive)
    assert status == 200 and result["id"] == revision and result["sections"] == old_content["sections"]
    allowed_status = status
    after = snapshot()
    expected = changed(before, after)
    assert sorted(kind for kind, _ in expected) == ["audit", "audit-trace"]
    # 正常時にも原本読み取り後の再認可へ到達し、SQLを増やさず許可された監査だけを確定する。
    assert ("ROLLBACK", None, None) in observer.native and observer.native.count(("BEGIN", None, None)) == 2, (
        "[archive-refresh] 読み取った版の権限を再確認する"
    )
    accepted = observer.receipt(before, after, expected, allow_read_renewal=True)
    assert accepted["changed"] == 2
    renewed = observer.native.count(("ROLLBACK", None, None))
    [event] = [after[pair][1] for pair in expected if pair[0] == "audit"]
    assert (event["actor"], event["document"], event["revision"], event["kind"]) == (
        writer,
        key,
        revision,
        "公開履歴閲覧",
    )
    index = event["trace"].replace("-", "") + "/" + event["id"].removeprefix("y/")
    assert after["audit-trace", index][1] == {"id": index, "event": event["id"]}
    assert object_snapshot() == objects

    original_read = RevisionObjects.read
    external = []
    external_updates = []

    def revoke_after_read(self, ref):
        result = original_read(self, ref)
        if ref == revision and not external:
            # The separate, authorized HTTP transaction commits while the archive's reader holds a read snapshot.
            observer.active = False
            try:
                before_revoke = snapshot()
                status, updated, _ = session111(
                    owner,
                    "/api/groups/" + project,
                    method="PUT",
                    body=group | {"members": [], "expected": created["generation"]},
                    admin=True,
                )
                after_revoke = snapshot()
                assert status == 200 and updated["members"] == []
                assert changed(before_revoke, after_revoke) == {("group", project)}
                assert after_revoke["group", project][0] == before_revoke["group", project][0] + 1
                external.append(after_revoke)
                external_updates.append(len(changed(before_revoke, after_revoke)))
            finally:
                observer.active = True
        return result

    monkeypatch.setattr(RevisionObjects, "read", revoke_after_read)
    with observer.capture():
        status, rejected, _ = session111(writer, archive)
    assert status == 403 and rejected == {"detail": "公開履歴の閲覧権限がありません。"}
    assert len(external) == 1 and snapshot() == external[0]
    denied = observer.receipt(external[0], snapshot(), set(), rollback=True)
    assert denied["mutations"] == {}
    assert observer.native.count(("ROLLBACK", None, None)) == 2
    assert object_snapshot() == objects
    assert "合成原本旧版" not in str(rejected)

    archive_receipt = {
        "allowed": accepted,
        "denied": denied,
        "allowed_status": allowed_status,
        "denied_status": status,
        "read_renewals": renewed,
        "denied_rollbacks": observer.native.count(("ROLLBACK", None, None)),
        "external_group_updates": external_updates[0],
        "originals_unchanged": object_snapshot() == objects,
    }
    assert archive_receipt == {
        "allowed": {"commit": True, "changed": 2, "mutations": {"INSERT audit": 1, "INSERT audit-trace": 1}},
        "denied": {"commit": False, "changed": 0, "mutations": {}},
        "allowed_status": 200,
        "denied_status": 403,
        "read_renewals": 1,
        "denied_rollbacks": 2,
        "external_group_updates": 1,
        "originals_unchanged": True,
    }
    request.node.user_properties.append(("storage_archive148", json.dumps(archive_receipt, sort_keys=True)))


def test_workspace_metrics_sql_boundaries(client, monkeypatch, request):
    """執筆・審査と利用状況の先頭・中間・末尾で認可済み候補だけをSQLで取得し、旧順序、必須索引、読取行と返却量を検査する。"""
    import json
    from collections import Counter
    from math import ceil
    from time import perf_counter

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_http_contracts import db_snapshot
    from tests.test_publication import doc, group, update

    actor = "reviewer165"
    samples = 11
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        visible_scope = group(w, "部署", members=[actor])
        hidden_scope = group(w, "部署", name="非公開")
        project = group(w, members=[actor])
        visible = []
        for i in range(43):
            pending = i < 13
            item = update(
                w,
                doc(w, project, viewers=[visible_scope["id"]], steps=["person/" + actor] if pending else []),
            )
            assert bool(item["draft"]) == pending
            visible.append(item["id"])
        assert len(set(visible)) == 43
        for i in range(162):
            key, rev = f"{1000 + i:032x}", f"{3000 + i:032x}"
            db.put(
                "doc",
                {
                    "id": key,
                    "project": project["id"],
                    "owner": "owner",
                    "viewers": [hidden_scope["id"]],
                    "published": rev,
                    "draft": None,
                    "sequence": 1,
                    "steps": [],
                },
            )
            db.put("rev", {"id": rev, "document": key, "title": "非公開の合成文書", "number": 1})
        params = ("doc", "", json.dumps([visible_scope["id"], project["id"]]), 100)
        plan = db.conn.execute("EXPLAIN QUERY PLAN " + store.CATALOG_SQLITE, params).fetchall()

    assert any("SEARCH entries USING INDEX" in line[-1] and "kind=? AND id>?" in line[-1] for line in plan)
    assert all("TEMP B-TREE FOR ORDER BY" not in line[-1] for line in plan)
    app.dependency_overrides[principal] = lambda: (actor, True, False)
    before = db_snapshot()
    decode, decode_summary, sql = store.Store.decode, store.Store.decode_summary, store.Store.sql
    reads, decoded, version_reads, version_bytes = Counter(), Counter(), Counter(), Counter()
    query_rows, query_bytes = Counter(), Counter()
    statements = []
    from tests.paging125 import count_versions

    def note_decode(db, kind, row):
        reads[kind] += 1
        decoded[kind] += len(row[2].encode())
        return decode(db, kind, row)

    def note_summary(db, kind, row):
        reads["doc-summary"] += 1
        decoded["doc-summary"] += len(row[2].encode())
        return decode_summary(db, kind, row)

    def note_sql(db, query, args=()):
        statements.append((query, args))
        return count_versions(
            sql(db, query, args), query, args, version_reads, version_bytes, query_rows, query_bytes
        )

    monkeypatch.setattr(store.Store, "decode", note_decode)
    monkeypatch.setattr(store.Store, "decode_summary", note_summary)
    monkeypatch.setattr(store.Store, "sql", note_sql)

    def sample(path, params):
        results, elapsed, bodies = [], [], []
        for _ in range(samples):
            reads.clear()
            decoded.clear()
            statements.clear()
            version_reads.clear()
            version_bytes.clear()
            query_rows.clear()
            query_bytes.clear()
            start = perf_counter()
            response = client.get(path, params=params)
            elapsed.append((perf_counter() - start) * 1000)
            assert response.status_code == 200 and "非公開の合成文書" not in response.text
            assert all(q.startswith("SELECT ") for q, _ in statements)
            results.append(
                {
                    "sql_count": len(statements),
                    "decoded_rows": dict(reads),
                    "decoded_bytes": dict(decoded),
                    "response_bytes": len(response.content),
                    "doc_sql": [q for q, args in statements if args and args[0] == "doc" and "payload" in q],
                    "doc_version_sql": [
                        q for q, args in statements if args and args[0] == "doc" and "payload" not in q
                    ],
                    "query_rows": dict(query_rows),
                    "query_bytes": dict(query_bytes),
                    "aggregation_sql": [
                        q
                        for q, _ in statements
                        if q
                        in (
                            store.CATALOG_COUNTS_SQLITE,
                            store.CATALOG_KEYS_SQLITE,
                            store.CATALOG_REVERSE_KEYS_SQLITE,
                        )
                    ],
                    "version_rows": dict(version_reads),
                    "version_logical_bytes": dict(version_bytes),
                }
            )
            bodies.append(response.json())
        assert all(item == results[0] for item in results) and all(body == bodies[0] for body in bodies)
        return bodies[0], results[0] | {
            "samples": samples,
            "elapsed_ms": elapsed,
            "p95_ms": round(sorted(elapsed)[ceil(samples * 0.95) - 1], 3),
        }

    receipt = {"dataset_documents": 205, "permitted_candidates": 43, "plan": plan, "dsql_execution": False}
    for view in ("workspace", "metrics"):
        old, old_cost = sample("/api/documents", {"workspace": view == "workspace"})
        if view == "workspace":
            pending = [row for row in old if (row.get("progress") or {}).get("can_vote")]
            expected = pending + [row for row in old if row not in pending]
            assert len(pending) == 13 and len(expected) == 43
        else:
            expected = [row for row in old if row["can_view_metrics"]]
            assert len(expected) == 30
        assert old_cost["decoded_rows"]["doc"] == 205
        pages = []
        page_count = ceil(len(expected) / 10)
        for wanted in (1, ceil(page_count / 2), page_count):
            body, cost = sample("/api/catalog", {"view": view, "number": wanted})
            page = expected[(wanted - 1) * 10 : wanted * 10]
            assert (body["number"], body["total"], body["rows"]) == (wanted, len(expected), page)
            if view == "metrics":
                assert cost["decoded_rows"]["doc"] == len(page)
                assert "doc-summary" not in cost["decoded_rows"]
                assert cost["query_rows"] == {"aggregate": 2, "page-key": 20, "group-key": 3}
                expected_key = (
                    store.CATALOG_REVERSE_KEYS_SQLITE if wanted == page_count else store.CATALOG_KEYS_SQLITE
                )
                assert cost["aggregation_sql"] == [store.CATALOG_COUNTS_SQLITE, expected_key] * 2
                assert len(cost["doc_sql"]) == 1 and cost["doc_sql"][-1].startswith(
                    "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ("
                )
            else:
                assert cost["decoded_rows"]["doc"] == len(visible)
                assert "doc-summary" not in cost["decoded_rows"]
                assert cost["doc_sql"] == [store.CATALOG_SQLITE] * 2
            assert (
                cost["decoded_bytes"]["doc"] + cost["decoded_bytes"].get("doc-summary", 0)
                < old_cost["decoded_bytes"]["doc"]
            )
            assert len(cost["doc_version_sql"]) == 1 and cost["doc_version_sql"][0].startswith(
                "SELECT id,version FROM entries WHERE kind=? AND id IN ("
            )
            assert cost["version_rows"]["doc"] == (len(visible) if view == "workspace" else len(page))
            assert old_cost["version_rows"]["doc"] == 205
            assert cost["response_bytes"] < old_cost["response_bytes"]
            if view == "metrics":
                assert cost["decoded_rows"]["rev"] == len(page)
            else:
                # 審査の優先順・正確な総件数を判定するための許可候補の版読取は明示する。
                assert cost["decoded_rows"]["rev"] == len(visible)
                assert body["pending_total"] == 13
            pages.append({"page": wanted, **cost})
        receipt[view] = {"legacy": old_cost, "pages": pages, "all_eligible_revision_reads": view == "workspace"}
    assert db_snapshot() == before
    request.node.user_properties.append(
        ("workspace_sql165", json.dumps(receipt, ensure_ascii=False, sort_keys=True))
    )

    # ページ外の候補でも作業版の所属を照合する。順位を推測して原本取得を遅らせると
    # 先頭ページだけ成功し、旧一覧の404と不一致になる。
    from packages.tools.testing.storage_trace import object_snapshot

    original_objects = object_snapshot()
    first_params = {"view": "workspace", "number": 1}
    last_params = {"view": "workspace", "number": 5}
    first = client.get("/api/catalog", params=first_params)
    last = client.get("/api/catalog", params=last_params)
    assert first.status_code == last.status_code == 200
    outside = last.json()["rows"][-1]["id"]
    assert outside not in {row["id"] for row in first.json()["rows"]}
    with store.transaction(True) as db:
        document = db.get("doc", outside)
        revision = db.get("rev", document["latest"])
        assert revision["document"] == outside
        db.put("rev", {**revision, "document": "0" * 32})
    damaged = db_snapshot()
    for path, params in (
        ("/api/catalog", first_params),
        ("/api/catalog", last_params),
        ("/api/documents", {"workspace": True}),
    ):
        denied = client.get(path, params=params)
        assert denied.status_code == 404
        assert "対象の作業版がありません" in denied.text
        assert db_snapshot() == damaged
        assert object_snapshot() == original_objects
    with store.transaction(True) as db:
        db.get("rev", revision["id"])
        db.put("rev", revision)
    repaired = db_snapshot()
    assert client.get("/api/catalog", params=first_params).content == first.content
    assert client.get("/api/catalog", params=last_params).content == last.content
    assert db_snapshot() == repaired
    assert object_snapshot() == original_objects


def test_storage_write_call_shapes(tmp_path, expected_error):
    """書込み・SQLの未登録別名や動的呼出しを静的台帳から消さず、既存の実参照と正規API定義を維持する。"""
    import shutil

    from packages.tools.testing.storage_inventory import sources
    from packages.tools.testing.storage_routes import check_writers

    for base in ("packages/backend/src", "packages/database/src"):
        shutil.copytree(base, tmp_path / base, ignore=shutil.ignore_patterns("__pycache__"))
    baseline = sources(tmp_path)
    assert baseline == sources() and check_writers(tmp_path) == check_writers()
    target = tmp_path / "packages/backend/src/activity.py"
    original = target.read_text()
    for code in (
        'alias = wiki.db; alias.put("doc", value)',
        'alias = wiki.db; alias.get("doc", "other")',
        'alias, item = (wiki.db, value); alias.get("doc", "other")',
        'getter = wiki.db.get; getter("doc", "other")',
        'getattr(wiki.db, "get")("doc", "other")',
        'wiki.db.get(kind="doc", id="other")',
        'actor.put("doc", value)',
        'writer = wiki.db.put; writer("doc", value)',
        'writer = db.remove; writer("doc", "other")',
        'writer = db.sql; writer("DELETE FROM entries")',
        'writer = conn.execute; writer("DELETE FROM entries")',
        'getattr(wiki.db, "put")("doc", value)',
        'getattr(alias, method)("doc", value)',
        'alias.__getattribute__("put")("doc", value)',
        'wiki.db.put(kind="doc", row=value)',
        'wiki.db.remove(kind="doc", key="other")',
        'wiki.db.sql(query="DELETE FROM entries")',
        'conn.execute(query="DELETE FROM entries")',
        'app.put("doc", value)',
    ):
        target.write_text(original + f"\ndef surprise(wiki, actor, value, db, conn, alias, method, app): {code}\n")
        with expected_error(ValueError, match="未登録"):
            check_writers(tmp_path)
    target.write_text(original + '\ndef surprise(db, value): db.put("doc", value)\n')
    with expected_error(ValueError, match="未登録または消失した更新箇所"):
        check_writers(tmp_path)
    target.write_text(original)
    assert baseline == sources(tmp_path)


def test_catalog_concurrent_snapshot_probe(client, checked_response, monkeypatch, tmp_path, request):
    """ページ取得中の掲載停止・所属取消を最新境界で反映し、再構成中の再競合は全一覧経路で拒否する。"""
    import asyncio
    import json
    import sqlite3
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event
    from urllib.parse import urlencode

    from fastapi import Request

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_governance import session111
    from tests.test_http_contracts import db_snapshot
    from tests.test_publication import doc, group, update

    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        scope = group(w, "部署", name="確認対象", members=["reader"])
        hidden = group(w, "部署", name="非表示")
        project = group(w, members=["reader"])
        visible = []
        for i in range(35):
            viewers = [scope["id"]] if i < 12 else [] if i < 28 else [hidden["id"]]
            w.me = "reader" if i < 28 else "owner"
            w.admin = i >= 28
            item = update(w, doc(w, project, viewers=viewers))
            db.put("notice", {"id": item["published"], "document": item["id"]})
            if i < 28:
                visible.append((item["id"], item["published"], item["sequence"], bool(viewers)))
        visible.sort()
    connection = sqlite3.connect(tmp_path / "wiki.db")
    connection.execute("PRAGMA journal_mode=WAL")
    connection.close()
    stopped = next(item for item in visible if not item[3])
    restricted = next(item for item in visible if item[3])
    query = "/api/catalog?" + urlencode([("number", 1), ("references", stopped[0]), ("references", restricted[0])])
    begin, committed = Event(), Event()
    normal_counts = store.Store.catalog_counts

    def paused_counts(db, kind, *args, **options):
        result = normal_counts(db, kind, *args, **options)
        if kind == "doc" and not begin.is_set():
            begin.set()
            assert committed.wait(5)
        return result

    def threaded(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    def change():
        assert begin.wait(5)
        try:
            status, _, _ = session111(
                "owner",
                "/api/documents/" + stopped[0] + "/publication",
                method="POST",
                body={"action": "掲載停止", "expected": stopped[2]},
                admin=True,
            )
            assert status == 200
            status, _, _ = session111(
                "owner",
                "/api/groups/" + scope["id"],
                method="PUT",
                body={
                    "kind": "部署",
                    "name": scope["name"],
                    "leaders": ["owner"],
                    "members": [],
                    "expected": scope["generation"],
                },
                admin=True,
            )
            assert status == 200
        finally:
            committed.set()

    with monkeypatch.context() as patch:
        patch.setattr(store.Store, "catalog_counts", paused_counts)
        with ThreadPoolExecutor(max_workers=2) as workers:
            reader = workers.submit(threaded, lambda: session111("reader", query))
            writer = workers.submit(threaded, change)
            writer.result()
            status, body, _ = reader.result()
    assert status == 200
    remaining = [
        (identifier, rev) for identifier, rev, _, gated in visible if not gated and identifier != stopped[0]
    ]
    assert body["total"] == len(remaining) == 15
    assert body["permitted"] == []
    assert [(row["id"], row["revision"]) for row in body["rows"]] == remaining[:10]
    status, second_page, _ = session111("reader", "/api/catalog?number=2")
    assert status == 200 and second_page["total"] == 15
    assert [(row["id"], row["revision"]) for row in second_page["rows"]] == remaining[10:]
    status, next_page, _ = session111("reader", query)
    assert status == 200 and next_page == body
    for path in ("/api/documents", "/api/notices"):
        status, first, _ = session111("reader", path + "?limit=10")
        assert status == 200 and [(row["id"], row["revision"]) for row in first] == remaining[:10]
        status, last, _ = session111("reader", path + "?limit=10&after=" + remaining[9][0])
        assert status == 200 and [(row["id"], row["revision"]) for row in last] == remaining[10:]
    for item in (stopped, restricted):
        assert session111("reader", "/api/documents/" + item[0])[0] == 404
    assert session111("reader", "/api/groups/" + scope["id"] + "/members?limit=10")[0] == 404
    status, work, _ = session111("reader", "/api/catalog?view=workspace&number=1")
    assert status == 200 and work["total"] == 16  # 掲載停止は作業版の編集権を奪わない。
    assert restricted[0] not in {row["id"] for row in work["rows"]}
    status, metrics, _ = session111("reader", "/api/catalog?view=metrics&number=1")
    assert status == 200 and metrics["total"] == 15

    # 集約件数が同じでも、ページ外の停止と新しい先頭文書の追加を同時に確定すると頁キーが変わる。
    # 既取得の原本・group世代は変わらないため、集約/頁キーの再実行自体を必要条件にする。
    offpage = remaining[-1][0]
    injected, injected_rev = "0" * 31 + "1", "0" * 31 + "2"
    assert injected < remaining[0][0]
    read_stamp = store.Store.read_stamp

    def race(mutate, expected, reason):
        started, finished = Event(), Event()
        stamps = []
        snapshots = []

        def after_fetch(db):
            stamp = read_stamp(db)
            if not started.is_set():
                assert ("catalog-read", "query") in stamp
                assert ("doc", offpage) not in stamp
                stamps.append(stamp["catalog-read", "query"])
                started.set()
                assert finished.wait(5)
            return stamp

        def writer():
            assert started.wait(5)
            try:
                mutate()
                snapshots.append(db_snapshot())
            finally:
                finished.set()

        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "read_stamp", after_fetch)
            with ThreadPoolExecutor(max_workers=2) as workers:
                reader = workers.submit(threaded, lambda: session111("reader", "/api/catalog?number=1"))
                changed = workers.submit(threaded, writer)
                changed.result()
                status, body, _ = reader.result()
        assert status == 200 and len(stamps) == len(snapshots) == 1
        assert (
            body["total"] == len(expected)
            and [(row["id"], row["revision"]) for row in body["rows"]] == expected[:10]
        )
        assert db_snapshot() == snapshots[0]
        assert session111("reader", "/api/catalog?number=1")[:2] == (200, body)
        if reason == "page-key":
            assert body["total"] == len(remaining)
            assert {row[0] for row in stamps[0]["keys"][1]} != {row["id"] for row in body["rows"]}

    def replace_outside():
        with store.transaction(True) as db:
            original = db.get("doc", offpage)
            old_revision = db.get("rev", original["published"])
            db.put("doc", {**original, "paused": True})
            db.put("doc", {**original, "id": injected, "published": injected_rev})
            db.put("rev", {**old_revision, "id": injected_rev, "document": injected})

    race(replace_outside, [(injected, injected_rev), *remaining[:-1]], "page-key")
    with store.transaction(True) as db:
        db.remove("doc", injected)
        db.remove("rev", injected_rev)
        original = db.get("doc", offpage)
        db.put("doc", {**original, "paused": False})

    # 新しい所属は旧membership引数と旧個別group版にない。所属集合の新旧照合で新公開候補を読み落とさない。
    created_group = []

    def add_membership():
        with store.transaction(True) as db:
            owner = Wiki(db, RevisionObjects(), "owner", admin=True)
            new_group = group(owner, "部署", name="新規範囲", members=["reader"])
            created_group.append(new_group["id"])
            original = db.get("doc", offpage)
            old_revision = db.get("rev", original["published"])
            db.put("doc", {**original, "id": injected, "published": injected_rev, "viewers": [new_group["id"]]})
            db.put("rev", {**old_revision, "id": injected_rev, "document": injected})

    race(add_membership, [(injected, injected_rev), *remaining], "group-set")
    with store.transaction(True) as db:
        db.remove("doc", injected)
        db.remove("rev", injected_rev)
        db.remove("group", created_group[0])
    assert session111("reader", "/api/catalog?number=1")[1]["total"] == len(remaining)

    # 再構成の直後にも別トランザクションで対象の物理世代を変更した場合。
    # テスト用の認証主体は要求自身で固定し、処理を並行させても別主体に変わらない。
    def identity(request_: Request):
        actor = request_.headers.get("authorization", "").removeprefix("Bearer synthetic-account-")
        assert actor in ("reader", "owner")
        return actor, False, actor == "owner"

    app.dependency_overrides[principal] = identity
    profile_generation = 0
    allowed = next(item for item in visible if not item[3] and item[0] != stopped[0])
    sequence = allowed[2]
    group_version = project["generation"]
    report = []
    for name, path, params in (
        ("catalog-recheck", "/api/catalog", {"number": 1}),
        ("documents-recheck", "/api/documents", {"limit": 10}),
        ("notices-recheck", "/api/notices", {"limit": 10}),
        ("messages-recheck", "/api/messages", {}),
        ("shelf-recheck", "/api/shelf", {"kind": "お気に入り"}),
        ("access-tasks-recheck", "/api/access-requests", {}),
        ("groups-recheck", "/api/groups", {}),
        ("roster-recheck", "/api/groups/" + project["id"] + "/members", {"limit": 10}),
        ("profile-recheck", "/api/profile", {}),
    ):
        events = [Event(), Event()]
        finished = [Event(), Event()]
        external = []
        before = db_snapshot()
        count = 0
        read_stamp = store.Store.read_stamp

        def staged_stamp(db):
            nonlocal count
            observed = read_stamp(db)
            index = count
            count += 1
            assert index < 2, "一覧の無制限再照合"
            events[index].set()
            assert finished[index].wait(5)
            return observed

        def writer():
            nonlocal sequence, group_version, profile_generation
            for index in range(2):
                assert events[index].wait(5)
                try:
                    if name in ("groups-recheck", "roster-recheck"):
                        status, changed, _ = session111(
                            "owner",
                            "/api/groups/" + project["id"],
                            method="PUT",
                            admin=True,
                            body={
                                "kind": "プロジェクト",
                                "name": project["name"],
                                "leaders": ["owner"],
                                "members": ["reader", "other"] if index == 0 else ["reader"],
                                "expected": group_version,
                            },
                        )
                        assert status == 200
                        group_version = changed["generation"]
                    elif name == "profile-recheck":
                        status, changed, _ = session111(
                            "reader",
                            "/api/profile",
                            method="PUT",
                            body={"name": "本人", "display_name": f"訂正{index}", "expected": profile_generation},
                        )
                        assert status == 200
                        profile_generation = changed["generation"]
                    else:
                        status, changed, _ = session111(
                            "owner",
                            "/api/documents/" + allowed[0] + "/publication",
                            method="POST",
                            admin=True,
                            body={"action": "掲載停止" if index == 0 else "再公開", "expected": sequence},
                        )
                        assert status == 200
                        sequence = changed["sequence"]
                    external.append(db_snapshot())
                finally:
                    finished[index].set()

        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "read_stamp", staged_stamp)
            with ThreadPoolExecutor(max_workers=1) as workers:
                future = workers.submit(threaded, writer)
                with checked_response(
                    name, path, params=params, headers={"Authorization": "Bearer synthetic-account-reader"}
                ) as response:
                    assert response.json() == {"detail": "一覧の内容が変わりました。再取得してください。"}
                future.result()
        assert count == 2 and len(external) == 2 and external[0] != before
        assert db_snapshot() == external[-1]
        report.append(
            {
                "operation": name,
                "rechecks": count,
                "status": 409,
                "committed_writer_changes": len(external),
                "reader_writes": 0,
            }
        )
    # 認可主体自体が読取中に停止した場合も旧セッションに一覧を返さない。
    app.dependency_overrides.pop(principal, None)
    status, _, _ = session111(
        "reader",
        "/api/profile",
        method="PUT",
        body={"name": "本人", "display_name": "本人", "expected": profile_generation},
    )
    assert status == 200
    route = "/api/organization-changes"
    command = {"action": "利用停止", "target": "reader"}
    status, impact, _ = session111("owner", route + "/preview", method="POST", body=command, admin=True)
    assert status == 200
    begin.clear()
    committed.clear()
    stopped_state = []

    def suspend():
        assert begin.wait(5)
        try:
            status, _, _ = session111(
                "owner",
                route,
                method="POST",
                body={"change": command, "receipt": impact["receipt"]},
                admin=True,
            )
            assert status == 200
            stopped_state.append(db_snapshot())
        finally:
            committed.set()

    with monkeypatch.context() as patch:
        patch.setattr(store.Store, "catalog_counts", paused_counts)
        with ThreadPoolExecutor(max_workers=2) as workers:
            reader = workers.submit(threaded, lambda: session111("reader", query))
            writer = workers.submit(threaded, suspend)
            writer.result()
            status, body, _ = reader.result()
    assert (status, body) == (403, {"detail": "このアカウントの利用は停止されています。"})
    for path in ("/api/catalog", "/api/documents", "/api/notices", "/api/groups/" + project["id"] + "/members"):
        assert session111("reader", path)[:2] == (403, body)
    assert len(stopped_state) == 1 and stopped_state[0] == db_snapshot()

    request.node.user_properties.append(("paging_freshness202", json.dumps(report, ensure_ascii=False)))


def test_native_storage_replay_boundaries(client, monkeypatch, request):
    """表計算の下書き再送・拒否と索引異常・中断・再配送の実SQLを公開版・確定行・原本から独立に照合する。"""
    import hashlib
    import json

    from packages.tools.testing.storage_trace import Observer, object_snapshot, snapshot
    from tests.test_native_spreadsheets import create, login, managed_workbook, payload

    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    doc = create(client, approval=False)
    identifier = doc["id"]
    path = f"/api/documents/{identifier}"
    book = managed_workbook(identifier)
    data = payload(doc, book)
    response = client.post(path + "/revisions", json=data)
    assert response.status_code == 201, response.text
    doc = response.json()
    revision = doc["published"]
    keep = object_snapshot()
    body = json.loads(keep[revision])
    assert body["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] == 2000
    assert ("outbox", revision) in snapshot()
    observer = Observer(monkeypatch, record_sites=True)
    receipts = {}
    draft_id = hashlib.sha256(("owner\0" + identifier).encode()).hexdigest()
    slot = draft_id + "/0"
    draft_body = {
        "title": "合成再送",
        "text": "## 明細\n" + data["sections"][0]["text"],
        "expected": doc["sequence"],
        "generation": 0,
        "retry_id": "a" * 32,
        "spreadsheet": book,
        "attachments": [{"name": "synthetic.txt", "data": "eA=="}],
    }
    targets = {
        ("doc", identifier),
        ("group", doc["project"]),
        ("policy", "workflow"),
        ("personal-draft", draft_id),
        ("personal-draft-file", slot),
    }

    def draft(label, submitted, status, keys=()):
        before = snapshot()
        with observer.capture():
            response = client.put(path + "/personal-draft", json=submitted)
        assert response.status_code == status, response.text
        receipts[label] = {"status": status, **observer.receipt(before, snapshot(), keys, rollback=status >= 400)}
        assert object_snapshot() == keep
        return response.json()

    saved = draft("draft-write", draft_body, 200, targets)
    prior = snapshot()
    assert saved["generation"] == 1 and prior["personal-draft", draft_id][1]["retry_id"] == "a" * 32
    assert prior["doc", identifier][1]["published"] == revision
    assert prior["personal-draft-file", slot][1]["data"] == "eA=="
    assert draft("draft-replay", draft_body, 200) == saved
    assert draft("draft-changed", draft_body | {"title": "別の内容"}, 409)["detail"]
    assert draft("draft-stale", draft_body | {"retry_id": "b" * 32}, 409)["detail"]
    login("reader")
    assert draft("draft-denied", draft_body, 403)["detail"]
    assert snapshot() == prior
    login("owner")

    def deliver(label, failure, keys=(), attempted=()):
        before = snapshot()
        with observer.capture():
            result = worker.consume({"Records": [{"body": revision, "messageId": "native-fixture"}]}, None)
        assert result == {"batchItemFailures": [{"itemIdentifier": "native-fixture"}] if failure else []}
        receipts[label] = {
            "status": 500 if failure else 200,
            **observer.receipt(before, snapshot(), keys, rollback=failure, attempted=attempted),
        }
        assert object_snapshot() == keep

    original_read = RevisionObjects.read

    def corrupt(objects, key):
        original = original_read(objects, key)
        if key == revision:
            original["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] = 9000
        return original

    # 読み取り境界への破損注入は不変の原本を書き換えず、実ワーカーの整合性検査を通す。
    with monkeypatch.context() as patch:
        patch.setattr(RevisionObjects, "read", corrupt)
        deliver("native-mismatch", True)
    assert snapshot() == prior

    original_put = store.Store.put

    def interrupt(db, kind, row):
        value = original_put(db, kind, row)
        if (kind, row["id"]) == ("notice", revision):
            raise RuntimeError("synthetic interruption after notice SQL")
        return value

    with monkeypatch.context() as patch:
        patch.setattr(store.Store, "put", interrupt)
        deliver("native-interrupt", True, attempted={("index", revision), ("notice", revision)})
    assert snapshot() == prior
    deliver("native-retry", False, {("outbox", revision), ("index", revision), ("notice", revision)})
    indexed = snapshot()
    assert indexed["index", revision][1]["native_source"] == indexed["rev", revision][1]["native_derivation"]
    assert indexed["index", revision][1]["native_projection"]["count"] > 3
    assert indexed["notice", revision][1]["document"] == identifier
    assert indexed["personal-draft", draft_id] == prior["personal-draft", draft_id]
    deliver("native-duplicate", False)
    assert snapshot() == indexed
    expected = {
        "draft-write": {
            "status": 200,
            "commit": True,
            "changed": 5,
            "mutations": {
                "INSERT personal-draft": 1,
                "INSERT personal-draft-file": 1,
                "UPDATE doc": 1,
                "UPDATE group": 1,
                "UPDATE policy": 1,
            },
        },
        "draft-replay": {"status": 200, "commit": True, "changed": 0, "mutations": {}},
        "draft-changed": {"status": 409, "commit": False, "changed": 0, "mutations": {}},
        "draft-stale": {"status": 409, "commit": False, "changed": 0, "mutations": {}},
        "draft-denied": {"status": 403, "commit": False, "changed": 0, "mutations": {}},
        "native-mismatch": {"status": 500, "commit": False, "changed": 0, "mutations": {}},
        "native-interrupt": {
            "status": 500,
            "commit": False,
            "changed": 0,
            "mutations": {"INSERT index": 1, "INSERT notice": 1},
        },
        "native-retry": {
            "status": 200,
            "commit": True,
            "changed": 3,
            "mutations": {"DELETE outbox": 1, "INSERT index": 1, "INSERT notice": 1},
        },
        "native-duplicate": {"status": 200, "commit": True, "changed": 0, "mutations": {}},
    }
    assert receipts == expected
    request.node.user_properties.append(("storage_native212", json.dumps(receipts, sort_keys=True)))


def test_audit_index_and_legacy_binding(client, expected_error, caplog):
    """要求ID索引と原本の矛盾や旧判断の別版混線を拒み、正しい旧形式を保持する。"""
    import json
    from urllib.parse import urlencode
    from uuid import UUID

    from tests.test_governance import session111

    trace, other = str(UUID(int=238)), str(UUID(int=239))
    moment = "2026-12-01T15:00:00+00:00"

    def event(key, document="allowed", **extra):
        return {
            "id": key,
            "trace": trace,
            "actor": "reviewer",
            "document": document,
            "revision": "original",
            "kind": "閲覧",
            "time": moment,
            **extra,
        }

    old = event("old-legacy")
    rejected = event("z/allowed/rejected", kind="差戻し")
    wrong = event("z/allowed/wrong", kind="差戻し", revision="another", decision_key="publication/original")
    current = event("y/allowed/current")
    hidden = event("y/hidden/current", "hidden")
    with store.transaction(True) as db:
        for name, people in (("ours", ["auditor"]), ("theirs", ["other"])):
            db.put("group", {"id": name, "members": people, "leaders": [], "parent": None})
        for document, group in (("allowed", "ours"), ("hidden", "theirs")):
            db.put("doc", {"id": document, "project": group, "owner": "owner"})
        for row in (old, rejected, wrong):
            db.put("audit", row)
        for row in (current, hidden):
            db.record_audit(row)
        db.put(
            "decision",
            {
                "id": "publication/original",
                "actor": "reviewer",
                "author": "applicant",
                "time": moment,
                "reason": "合成監査秘密",
            },
        )
    prefix = trace.replace("-", "") + "/"

    def call(path, **params):
        return session111("auditor", path + "?" + urlencode(params), admin=True)

    status, initial, _ = call("/api/audit-records", trace=trace, limit=2)
    assert status == 200 and initial["total"] == 4
    query = {"trace": trace, "as_of": initial["as_of"], "snapshot": initial["snapshot"]}
    code, second, _ = call("/api/audit-records", **query, limit=2, page=2)
    assert code == 200
    rows = initial["rows"] + second["rows"]
    assert [row["id"] for row in rows] == [
        "z/allowed/wrong",
        "z/allowed/rejected",
        "y/allowed/current",
        "old-legacy",
    ]
    assert rows[0]["decision"] is None and rows[0]["reason_recorded"] is None
    assert rows[1]["decision"] == {
        "id": "publication/original",
        "actor": "reviewer",
        "time": moment,
        "result": "差戻し",
        "reason_recorded": True,
    }

    def exported():
        return session111("auditor", "/api/audit-export?" + urlencode(query), method="POST", admin=True)

    assert exported()[:2] == (200, rows)
    with store.transaction() as db:
        baseline = db.rows("audit-export")
        assert len(baseline) == 1 and baseline[0]["count"] == 4

    with store.transaction(True) as db:
        decision = db.get("decision", "publication/original")
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?",
            (json.dumps(decision | {"id": "publication/some-other"}), "decision", decision["id"]),
        )
    status, changed, _ = call("/api/audit-records", trace=trace)
    assert status == 200 and all(row["decision"] is None for row in changed["rows"])
    assert exported()[0] == 409
    with store.transaction(True) as db:
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?",
            (json.dumps(decision), "decision", decision["id"]),
        )
        assert db.rows("audit-export") == baseline

    with expected_error(ValueError, match="監査索引のキー"), store.transaction(True) as db:
        db.record_audit(event("y/hidden/wrong-document"))
    # 正しい索引と無関係な同じ要求IDの旧行・別名・欠落・別要求IDを混入する。
    for bad in (
        {"id": prefix + "legacy-alias", "event": old["id"]},
        {"id": prefix + "alias", "event": current["id"]},
        {"id": prefix + "allowed/missing", "event": "y/allowed/missing"},
    ):
        with store.transaction(True) as db:
            db.put("audit-trace", bad)
        status, body, _ = call("/api/audit-records", **query, limit=2, page=2)
        assert (status, body) == (500, {"detail": "処理中に障害が発生しました。"})
        assert exported()[:2] == (500, body)
        with store.transaction(True) as db:
            assert db.rows("audit-export") == baseline
            db.remove("audit-trace", bad["id"])

    # SQL原本キーとpayloadのIDが一致しない場合も別の原本へ結合しない。
    index_key = prefix + current["id"][2:]
    with store.transaction(True) as db:
        index_original = db.get("audit-trace", index_key)
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?",
            (json.dumps(index_original | {"id": prefix + "alias"}), "audit-trace", index_key),
        )
    assert call("/api/audit-records", trace=trace)[0] == 500 and exported()[0] == 500
    with store.transaction(True) as db:
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?",
            (json.dumps(index_original), "audit-trace", index_key),
        )
        original = db.get("audit", current["id"])
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?",
            (json.dumps(original | {"id": "y/hidden/foreign"}), "audit", current["id"]),
        )
    assert call("/api/audit-records", trace=trace)[0] == 500 and exported()[0] == 500
    assert call("/api/documents/allowed/audit")[0] == 500
    with store.transaction(True) as db:
        db.sql(
            "UPDATE entries SET payload=? WHERE kind=? AND id=?", (json.dumps(original), "audit", current["id"])
        )
        db.get("audit", current["id"])
        db.put("audit", original | {"trace": other})
    assert call("/api/audit-records", trace=trace)[0] == 500
    assert exported()[0] == 500
    with store.transaction(True) as db:
        db.get("audit", current["id"])
        db.put("audit", original | {"document": "hidden"})
    assert call("/api/audit-records", trace=trace)[0] == 500
    assert call("/api/documents/allowed/audit")[0] == 500
    with store.transaction(True) as db:
        db.get("audit", current["id"])
        db.put("audit", original)
        assert db.rows("audit-export") == baseline
        assert list(db.indexed_audit(trace))
        plan = db.sql("EXPLAIN QUERY PLAN " + store.TRACE_RANGE, (prefix, prefix[:-1] + "0")).fetchall()
        assert any("INDEX" in item[-1] and "kind=? AND id>?" in item[-1] for item in plan)
    assert exported()[:2] == (200, rows)
    with store.transaction() as db:
        assert len(db.rows("audit-export")) == 2
        assert db.get("audit", rejected["id"]) == rejected
        assert db.get("audit", wrong["id"]) == wrong
        assert db.get("audit", hidden["id"]) == hidden
    assert "合成監査秘密" not in repr(rows) + caplog.text


def test_storage_sql_full_statement_boundaries(client, monkeypatch, tmp_path, expected_error):
    """実行SQL全体と固定のSQL・DDLを照合し、未登録の結合・別種別・直接更新を拒否する。"""
    import shutil

    from packages.tools.testing import storage_inventory, storage_trace

    # 合成DBのレコード識別子と実SQLを観測し、本文を検査器の証跡へ持ち込まない。
    with store.transaction(True) as db:
        db.put("doc", {"id": "public", "text": "公開合成"})
        db.put("profile", {"id": "private", "secret": "非公開合成"})
        db.record_audit({"id": "y/public/one", "document": "public", "trace": "a" * 32})
    before = storage_trace.snapshot()
    observer = storage_trace.Observer(monkeypatch)
    with observer.capture(), store.transaction() as db:
        assert [row["id"] for row in db.rows("doc")] == ["public"]
        assert len(list(db.indexed_audit("a" * 32))) == 1
        assert [row["id"] for row in db.window("doc", "", 1, memberships=[])] == ["public"]
    assert observer.receipt(before, storage_trace.snapshot(), set()) == {
        "commit": True,
        "changed": 0,
        "mutations": {},
    }
    assert ("SELECT", "audit-trace", None) in observer.native
    for sql, args in (
        ("SELECT id,version,payload FROM entries WHERE kind=? OR kind=?", ("doc", "profile")),
        (
            "SELECT id,version,payload FROM entries WHERE kind=? UNION "
            "SELECT id,version,payload FROM entries WHERE kind=?",
            ("doc", "profile"),
        ),
        (
            "SELECT id,version,payload FROM entries WHERE kind=? AND id IN (SELECT id FROM entries WHERE kind=?)",
            ("doc", "profile"),
        ),
    ):
        with observer.capture(), store.transaction() as db:
            # SQLiteが実際に解釈した文を受領する。Storeの入口だけ見ればいずれもdoc読取り。
            db.sql(sql, args).fetchall()
        assert observer.events == [("SELECT", "doc", None)]
        assert ("UNREGISTERED", None, None) in observer.native
        with expected_error(ValueError, match="未登録の直接SQL"):
            observer.receipt(before, storage_trace.snapshot(), set())
    # 実行された直接SQLを観測し、確定差分がゼロでも共通Storeと食い違えば拒否する。
    with observer.capture(), store.transaction() as db:
        db.conn.execute("SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id", ("profile",)).fetchall()
    assert ("SELECT", "profile", None) in observer.native and observer.events == []
    with expected_error(ValueError, match="共通Store"):
        observer.receipt(before, storage_trace.snapshot(), set())
    for sql in ("SAVEPOINT hidden", "ROLLBACK TO hidden", "BEGIN EXCLUSIVE", "COMMIT /* extra */"):
        assert storage_trace.native_operation(sql) == ("UNREGISTERED", None, None)
    assert storage_trace.snapshot() == before
    assert "非公開合成" not in repr(observer.events) + repr(observer.native)

    # 実コードのSQLと全登録を読む。定数の名前だけ残して本文やDDLを変える欠陥を拒否する。
    candidate = tmp_path / "candidate"
    for base in ("packages/backend/src", "packages/database/src"):
        shutil.copytree(base, candidate / base, ignore=shutil.ignore_patterns("__pycache__"))
    expected = storage_inventory.sources()
    assert storage_inventory.sources(candidate) == expected
    src = candidate / "packages/database/src/store.py"
    original = src.read_text()
    for old, new, error in (
        (
            storage_inventory.SQL_CONSTANTS["TRACE_RANGE"],
            storage_inventory.SQL_CONSTANTS["TRACE_RANGE"] + " OR 1=1",
            "SQL定数",
        ),
        (
            storage_inventory.SQL_CONSTANTS["AUDIT_RANGE"],
            storage_inventory.SQL_CONSTANTS["AUDIT_RANGE"] + " OR 1=1",
            "SQL定数",
        ),
        ("PRIMARY KEY (kind, id)", "PRIMARY KEY (id)", "物理表の定義か主キー"),
        ("version bigint NOT NULL", "version bigint NOT NULL CHECK(version > 0)", "物理表の定義か主キー"),
    ):
        assert original.count(old) >= 1
        src.write_text(original.replace(old, new, 1))
        with expected_error(ValueError, match=error):
            storage_inventory.sources(candidate)
    src.write_text(original + "\ndef shadow():\n    TRACE_RANGE = 'SELECT 1'\n")
    with expected_error(ValueError, match="SQL定数"):
        storage_inventory.sources(candidate)
    src.write_text(original)
    activity = candidate / "packages/backend/src/activity.py"
    body = activity.read_text()
    for code in (
        """wiki.db.conn.executemany("DELETE FROM entries", [()])""",
        """wiki.db.conn.executescript("DELETE FROM entries;")""",
        """writer = wiki.db.conn.executemany""",
        """getattr(wiki.db.conn, "executescript")""",
    ):
        activity.write_text(body + f"\ndef surprise(wiki): {code}\n")
        with expected_error(ValueError, match="未登録"):
            storage_inventory.sources(candidate)
    activity.write_text(body)
    assert storage_inventory.sources(candidate) == expected


def test_grant_revocation_paged_and_message_handoff(client, monkeypatch, tmp_path, request, expected_error):
    """閲覧権取消が頁・引用候補・本人通知の読取り中に確定した場合も最新の許可範囲に絞る。"""
    import asyncio
    import json
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event
    from urllib.parse import urlencode

    from packages.backend.src import messages
    from packages.backend.src.wiki import Wiki
    from tests.test_governance import session111
    from tests.test_http_contracts import db_snapshot
    from tests.test_publication import doc, group, update

    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        tag = group(w, "部署", name="合成タグ", members=["reader"])["id"]
        hidden = group(w, "部署", name="合成非公開")["id"]
        project = group(w)
        allowed, forbidden = [], []
        for i in range(37):
            item = update(w, doc(w, project, viewers=[] if i < 25 else [hidden]))
            revision = db.get("rev", item["published"])
            db.put("rev", revision | {"metadata": [tag]})
            db.put("notice", {"id": item["published"], "document": item["id"]})
            (allowed if i < 25 else forbidden).append((item["id"], item["published"]))
        allowed.sort()
        target, target_revision = allowed[0]
        chosen = db.get("doc", target)
        w.document(
            {
                "project": project["id"],
                "expected": chosen["sequence"],
                "steps": [],
                "viewers": [],
                "request_access": True,
                "access_steps": ["person/owner"],
            },
            target,
        )
    remaining = allowed[1:]
    with store.connect() as db:
        assert db.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
    db.close()

    def call(actor, path, params=(), **options):
        return session111(
            actor, path + ("?" + urlencode(params) if params else ""), admin=actor == "owner", **options
        )

    def grant():
        status, row, _ = call("reader", "/api/documents/" + target + "/access-requests", method="POST", body={})
        assert status == 201 and row["status"] == "承認待ち"
        status, row, _ = call(
            "owner",
            "/api/access-requests/" + row["id"] + "/votes",
            method="POST",
            body={"expected": row["generation"], "accept": True},
        )
        assert status == 200 and row["status"] == "承認済み"
        return row

    def pairs(rows):
        return [(row["id"], row["revision"]) for row in rows]

    def expected(name, body, live):
        candidates = allowed if live else remaining
        if name == "catalog":
            assert body["number"] == 1 and body["total"] == len(candidates)
            assert pairs(body["rows"]) == candidates[:10]
            assert [(row["id"], row["revision"]) for row in body["permitted"]] == (
                [(target, target_revision)] if live else []
            )
        elif name in ("documents", "notices"):
            assert pairs(body) == candidates[:10]
        elif name == "reference":
            assert len(body) == 1 and body[0]["id"] == target
            assert (body[0]["revision"], body[0]["requires_request"]) == (
                (target_revision, False) if live else (None, True)
            )
            if not live:
                assert body[0]["metadata"] == {}
        else:
            assert body["unread"] == len(candidates) and body["pending"] == 0
            assert len(body["items"]) == len({row["id"] for row in body["items"]}) == len(candidates)
            assert {row["target"] for row in body["items"]} == {key for key, _ in candidates}
        assert not (
            {key for key, _ in forbidden}
            & {row.get("id") for row in (body if isinstance(body, list) else body.get("rows", []))}
        )

    def threaded(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    evidence = []
    cases = (
        ("catalog", "/api/catalog", [("number", 1), ("metadata", tag), ("references", target)]),
        ("documents", "/api/documents", [("limit", 10), ("metadata", tag)]),
        ("notices", "/api/notices", [("limit", 10)]),
        ("reference", "/api/documents", [("document", target)]),
        ("messages", "/api/messages", []),
    )
    for name, path, params in cases:
        access = grant()
        code, initial, _ = call("reader", path, params)
        assert code == 200
        expected(name, initial, True)
        begin, committed = Event(), Event()
        sql = store.Store.sql
        read_stamp = store.Store.read_stamp
        feed = messages.feed
        connections = []
        sql_calls = []
        stamps = []
        after_writer = []

        def observe(db, statement, args=()):
            sql_calls.append((db.conn, statement, args))
            return sql(db, statement, args)

        def wait(conn):
            if not begin.is_set():
                connections.append(conn)
                begin.set()
                assert committed.wait(5)

        def after_fetch(db):
            observed = read_stamp(db)
            if name != "messages":
                wait(db.conn)
            stamps.append(db.conn)
            return observed

        def old_feed(wiki, mark=None):
            result = feed(wiki, mark)
            if wiki.me == "reader" and mark is None:
                wait(wiki.db.conn)
            return result

        def revoke():
            assert begin.wait(5)
            try:
                code_, revoked, _ = call(
                    "owner",
                    "/api/access-requests/" + access["id"] + "/revocation",
                    method="POST",
                    body={"expected": access["generation"]},
                )
                assert code_ == 200 and revoked["status"] == "取消済み"
                after_writer.append(db_snapshot())
            finally:
                committed.set()

        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "sql", observe)
            patch.setattr(store.Store, "read_stamp", after_fetch)
            if name == "messages":
                patch.setattr(messages, "feed", old_feed)
            with ThreadPoolExecutor(max_workers=2) as workers:
                reader = workers.submit(threaded, lambda: call("reader", path, params))
                writer = workers.submit(threaded, revoke)
                writer.result()
                code, result, _ = reader.result()
        assert code == 200 and len(after_writer) == len(connections) == 1
        expected(name, result, False)
        assert db_snapshot() == after_writer[0]
        reader_sql = [statement for conn, statement, _ in sql_calls if conn is connections[0]]
        assert reader_sql and all(statement.startswith("SELECT ") for statement in reader_sql)
        assert len(stamps) == 2 and all(conn is connections[0] for conn in stamps)
        assert call("reader", path, params)[:2] == (200, result)
        assert call("reader", "/api/documents/" + target)[0] == 404
        assert call("reader", "/api/documents", [("document", target), ("metadata", tag)])[:2] == (200, [])
        if name == "messages":
            old_item = next(row["id"] for row in initial["items"] if row["target"] == target)
            before = db_snapshot()
            assert call("reader", "/api/messages/" + old_item + "/read", method="PUT")[0] == 404
            assert db_snapshot() == before
        if name in ("catalog", "documents", "notices"):
            payload_sql = [
                statement
                for conn, statement, args in sql_calls
                if conn is connections[0] and args and args[0] == "doc" and "payload" in statement
            ]
            assert payload_sql and all(statement == store.CATALOG_SQLITE for statement in payload_sql)
        evidence.append(
            {
                "endpoint": name,
                "status": code,
                "snapshot_checks": len(stamps),
                "sql": len(reader_sql),
                "reader_writes": 0,
            }
        )
    # 一覧に残す申請対象の題名と、引用できる公開版・通知を区別したまま、全ページを再取得する。
    for number in (1, 2, 3, 99):
        code, body, _ = call("reader", "/api/catalog", [("number", number), ("metadata", tag)])
        page = min(number, 3)
        assert code == 200 and body["number"] == page and body["total"] == 24
        assert pairs(body["rows"]) == remaining[(page - 1) * 10 : page * 10]
    status, public, _ = call("reader", "/api/catalog", [("number", 1), ("references", target)])
    assert status == 200 and public["total"] == 25 and public["permitted"] == []
    assert (public["rows"][0]["id"], public["rows"][0]["revision"], public["rows"][0]["requires_request"]) == (
        target,
        None,
        True,
    )
    # 追加した409公開応答も、定義・独立台帳・受領証跡から消してはいけない。
    from copy import deepcopy

    from packages.backend.src.api import app
    from packages.tools.testing.http_contracts import missing_negative_receipts, negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, PAGE_FRESHNESS_CONTRACT

    spec = app.openapi()
    required = negative_operations(spec)
    route = ("GET", "/api/messages", 409)
    measurement = (PAGE_FRESHNESS_CONTRACT, "messages-recheck")
    assert required[route] == {measurement}
    broken = deepcopy(required)
    broken[route].remove(measurement)
    assert missing_negative_receipts(required, broken) == [
        f"GET /api/messages → 409: 操作別の拒否・境界検査が未実行（messages-recheck：{PAGE_FRESHNESS_CONTRACT}）"
    ]
    wrong = deepcopy(spec)
    wrong["paths"]["/api/messages"]["get"]["responses"].pop("409")
    with expected_error(ValueError, match="OpenAPIに拒否応答がありません: GET /api/messages → 409"):
        negative_operations(wrong)
    with monkeypatch.context() as patch:
        patch.setitem(
            CASE_OPERATIONS,
            PAGE_FRESHNESS_CONTRACT,
            {
                key: operation
                for key, operation in CASE_OPERATIONS[PAGE_FRESHNESS_CONTRACT].items()
                if key != "messages-recheck"
            },
        )
        with expected_error(ValueError, match="一覧の最新読取境界"):
            negative_operations(spec)
    assert len(evidence) == 5
    request.node.user_properties.append(("paging_grant262", json.dumps(evidence, sort_keys=True)))


@pytest.mark.parametrize("mode", ["listing", "index"])
def test_public_reference_and_indexed_citation_binding(client, monkeypatch, tmp_path, record_property, mode):
    """文書一覧の他文書版混入と索引由来の本文偽引用を拒み、原本照合後の失効も確認する。"""
    import copy
    import hashlib
    import json
    from uuid import UUID

    from packages.backend.src import activity
    from tests.test_http_contracts import db_snapshot
    from tests.test_native_spreadsheets import create, login, payload, submit

    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(worker, "vectors", lambda texts, prefix: [])
    login("owner")

    def publish(name, text, hidden=False):
        doc = create(client, approval=False)
        if hidden:
            viewer = client.post(
                "/api/groups",
                json={
                    "kind": "部署",
                    "name": "限定部署",
                    "leaders": ["owner"],
                    "members": [],
                },
            )
            assert viewer.status_code == 201
            updated = client.put(
                "/api/documents/" + doc["id"] + "/settings",
                json={
                    "project": doc["project"],
                    "steps": [],
                    "expected": doc["sequence"],
                    "viewers": [viewer.json()["id"]],
                },
            )
            assert updated.status_code == 200
            doc = updated.json()
        data = payload(doc) | {"title": name, "sections": [{"heading": "支給額", "text": text}]}
        result = submit(client, doc, data)
        assert result.status_code == 201, result.text
        record = result.json()
        worker.process(record["published"])
        return record

    first = publish("閲覧可能な出張精算", "出張精算 支給額 3500円")
    other = publish("限定部署の出張精算", "出張精算 支給額 9876円", hidden=True)
    fid, rid, hidden_id, hidden_revision = first["id"], first["published"], other["id"], other["published"]
    query = {"query": "出張精算 支給額", "document": fid}
    login("reader")
    result = client.post("/api/answers", json=query)
    assert result.status_code == 200 and result.json()["answer"] == "出張精算 支給額 3500円"
    assert client.get("/api/documents/" + hidden_id).status_code == 404
    assert all(row["id"] != hidden_id for row in client.get("/api/documents").json())
    with store.transaction() as db:
        original_doc = db.get("doc", fid)
        original_index = db.get("index", rid)

    def snapshot():
        return db_snapshot(), {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (tmp_path / "objects").iterdir()
            if p.is_file()
        }

    receipt = {"mode": mode, "revision": rid, "refusals": []}
    if mode == "listing":
        for case, ref in (("foreign", hidden_revision), ("missing", "0" * 32)):
            with store.transaction(True) as db:
                db.get("doc", fid)
                db.put("doc", {**original_doc, "published": ref})
            before = snapshot()
            for route, params in (
                ("/api/documents", {"limit": 10}),
                ("/api/documents", {"document": fid}),
                ("/api/catalog", {"number": 1}),
                ("/api/catalog", {"references": [fid]}),
                ("/api/messages", {}),
                ("/api/shelf", {"kind": "最近"}),
            ):
                rejected = client.get(route, params=params)
                assert rejected.status_code == 404, (case, route, rejected.status_code, rejected.text)
                assert "限定部署" not in rejected.text and "9876" not in rejected.text
                assert snapshot() == before
                receipt["refusals"].append([case, route, 404])
            if case == "foreign":
                notice = client.get("/api/notices", params={"limit": 10})
                assert notice.status_code == 404 and "限定部署" not in notice.text
                assert snapshot() == before
                receipt["refusals"].append([case, "/api/notices", 404])
            with store.transaction(True) as db:
                db.get("doc", fid)
                db.put("doc", original_doc)
        assert any(row["id"] == fid and row["revision"] == rid for row in client.get("/api/documents").json())
        assert client.get("/api/catalog", params={"references": [fid]}).json()["permitted"][0]["revision"] == rid
    else:

        def insufficient(trace):
            return {
                "request_id": str(UUID(trace, version=4)),
                "inquiry_proof": activity.answer_proof("reader", trace),
                "answer": "閲覧できる公開文書から回答の根拠を確認できませんでした。",
                "citations": [],
                "status": "根拠不足",
            }

        # 同一索引キー・正常次元でも、原本にない文言を引用することはできない。
        with store.transaction(True) as db:
            source = db.get("index", rid)
            wrong = copy.deepcopy(source)
            wrong["sections"][0]["text"] = "出張精算 支給額 9876円"
            db.put("index", wrong)
        before = snapshot()
        answer = client.post("/api/answers", json=query)
        assert answer.status_code == 200 and answer.json()["status"] == "根拠不足", answer.json()
        assert answer.json() == insufficient(answer.json()["request_id"])
        search = client.post("/api/search", json={"query": query["query"]})
        assert search.status_code == 200 and search.json() == []
        assert snapshot() == before
        receipt["refusals"].append(["forged-index-text", 200, 200])
        with store.transaction(True) as db:
            polluted = db.get("index", rid)
            polluted["sections"][0].update(
                {
                    "_indexed_text": False,
                    "document": fid,
                    "revision": rid,
                    "title": "限定部署の出張精算",
                    "section": 1,
                }
            )
            db.put("index", polluted)
        before = snapshot()
        answer = client.post("/api/answers", json=query)
        assert answer.status_code == 200 and answer.json() == insufficient(answer.json()["request_id"])
        search = client.post("/api/search", json={"query": query["query"]})
        assert search.status_code == 200 and search.json() == [] and snapshot() == before
        receipt["refusals"].append(["forged-origin-flag", 200, 200])
        with store.transaction(True) as db:
            db.get("index", rid)
            db.put("index", original_index)
        assert client.post("/api/answers", json=query).json()["answer"] == result.json()["answer"]

        conn = store.connect()
        assert conn.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
        conn.close()
        original_read = RevisionObjects.read
        trace = "00000000-3500-4000-9876-000000000001"
        calls = []

        def revoke_after_read(objects, key):
            body = original_read(objects, key)
            if key == rid:
                calls.append(key)
                with store.transaction(True) as db:
                    doc = db.get("doc", fid)
                    db.put("doc", {**doc, "paused": True})
            return body

        for route in ("search", "answers"):
            calls.clear()
            with monkeypatch.context() as patch:
                patch.setattr(RevisionObjects, "read", revoke_after_read)
                patch.setattr(activity, "uuid4", lambda: UUID(trace))
                response = client.post(
                    "/api/" + route, json=query if route == "answers" else {"query": query["query"]}
                )
            assert response.status_code == 200 and calls == [rid]
            assert (response.json()["citations"] if route == "answers" else response.json()) == []
            assert response.json() == (insufficient(trace) if route == "answers" else [])
            receipt["refusals"].append(["after-body-read", route, 200])
            with store.transaction(True) as db:
                db.get("doc", fid)
                db.put("doc", original_doc)
        assert client.post("/api/answers", json=query).json()["answer"] == result.json()["answer"]

        login("owner")
        many = create(client, approval=False)
        published = submit(
            client,
            many,
            payload(many)
            | {
                "title": "同版の複数根拠",
                "sections": [
                    {"heading": "旅備品台帳", "text": "貸与備品管理 一覧甲"},
                    {"heading": "旅備品台帳", "text": "貸与備品管理 一覧乙"},
                ],
            },
        )
        assert published.status_code == 201
        ref = published.json()["published"]
        worker.process(ref)
        login("reader")
        reads = []

        def count_body(objects, key):
            reads.append(key)
            return original_read(objects, key)

        with monkeypatch.context() as patch:
            patch.setattr(RevisionObjects, "read", count_body)
            multiple = client.post("/api/search", json={"query": "貸与備品管理 旅備品台帳"})
        assert multiple.status_code == 200
        hits = [row for row in multiple.json() if row["revision"] == ref]
        assert {row["section"] for row in hits} == {1, 2} and reads == [ref]
        assert all("_indexed_text" not in row for row in hits)
        receipt["same_revision_reads"] = len(reads)
    record_property("public_reference296", json.dumps(receipt, ensure_ascii=False, sort_keys=True))


@pytest.mark.parametrize("mode", ["membership", "administrator", "visibility", "disabled"])
def test_group_menu_read_current_authorization(client, monkeypatch, tmp_path, request, mode):
    """メニュー取得中の所属・管理権限・利用資格の取消を確定した後に旧属性を返さない。"""
    import asyncio
    import json
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    from packages.backend.src.governance import Governance
    from packages.backend.src.wiki import Wiki
    from tests.test_governance import session111
    from tests.test_http_contracts import db_snapshot
    from tests.test_publication import group

    with store.transaction(True) as db:
        wiki = Wiki(db, RevisionObjects(), "owner", admin=True)
        db.put("profile", {"id": "reader", "name": "合成利用者", "display_name": "合成利用者"})
        # 機密のプロジェクトは参加者と管理者以外に見せず、公開部署は残す。
        kind = "プロジェクト"
        if mode == "visibility":
            kind = "qa374tag"
            wiki.configure("field", kind, {"label": "合成分類", "visibility": "全員", "expected": 0})
        private = group(
            wiki,
            kind,
            name="合成の限定プロジェクト",
            leaders=["owner"] if mode in ("administrator", "visibility") else ["owner", "reader"],
            members=["other"],
        )
        public = group(wiki, "部署", name="合成の公開部署")
    with store.connect() as db:
        assert db.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
    db.close()

    def read():
        return session111("reader", "/api/groups", admin=mode == "administrator")

    code, initial, _ = read()
    assert code == 200
    initial_private = next(row for row in initial if row["id"] == private["id"])
    assert initial_private["name"] == "合成の限定プロジェクト"
    if mode == "visibility":
        assert initial_private.get("members") is None
    else:
        assert "other" in initial_private["members"]
    assert next(row for row in initial if row["id"] == public["id"])

    if mode in ("administrator", "disabled"):
        command = {"action": "剥奪" if mode == "administrator" else "利用停止", "target": "reader"}
        status, preview, _ = session111(
            "owner", "/api/organization-changes/preview", method="POST", body=command, admin=True
        )
        assert status == 200, preview

    entered, committed = Event(), Event()
    groups = Governance.groups
    sql = store.Store.sql
    read_conn = []
    read_calls = []
    writer_state = []

    def after_fetch(wiki):
        result = groups(wiki)
        if wiki.me == "reader" and not entered.is_set():
            assert any(row["id"] == private["id"] for row in result)
            read_conn.append(wiki.db.conn)
            entered.set()
            assert committed.wait(5)
        return result

    all_sql = []

    def observe(db, statement, args=()):
        all_sql.append((db.conn, statement, args))
        return sql(db, statement, args)

    def run(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    def remove():
        assert entered.wait(5)
        try:
            if mode == "membership":
                status, changed, _ = session111(
                    "owner",
                    "/api/groups/" + private["id"],
                    method="PUT",
                    body={
                        "name": private["name"],
                        "kind": "プロジェクト",
                        "leaders": ["owner"],
                        "members": ["other"],
                        "expected": private["generation"],
                    },
                    admin=True,
                )
                assert status == 200 and "reader" not in changed["leaders"], changed
            elif mode == "visibility":
                status, changed, _ = session111(
                    "owner",
                    "/api/metadata/qa374tag",
                    method="PUT",
                    body={"label": "合成分類", "visibility": "所属者", "expected": 1},
                    admin=True,
                )
                assert status == 200 and changed["visibility"] == "所属者", changed
            else:
                status, changed, _ = session111(
                    "owner",
                    "/api/organization-changes",
                    method="POST",
                    body={"change": command, "receipt": preview["receipt"]},
                    admin=True,
                )
                assert status == 200, changed
            writer_state.append(db_snapshot())
        finally:
            committed.set()

    with monkeypatch.context() as patch:
        patch.setattr(Governance, "groups", after_fetch)
        patch.setattr(store.Store, "sql", observe)
        with ThreadPoolExecutor(max_workers=2) as executor:
            reader = executor.submit(run, read)
            writer = executor.submit(run, remove)
            writer.result()
            status, body, _ = reader.result()
    read_calls = [(query, args) for conn, query, args in all_sql if conn is read_conn[0]]
    assert read_calls and all(query.startswith("SELECT ") for query, _ in read_calls)
    assert db_snapshot() == writer_state[0]
    all_sql.clear()
    with monkeypatch.context() as patch:
        patch.setattr(store.Store, "sql", observe)
        normal_status, normal_body, _ = read()
    normal_calls = [(query, args) for _, query, args in all_sql]
    assert db_snapshot() == writer_state[0]
    assert normal_calls and all(query.startswith("SELECT ") for query, _ in normal_calls)
    # 通常の成功時にはメニュー用本文を二度読まず、変更確認は物理世代だけを主キーで取得。
    payload_group_reads = [
        query for query, args in normal_calls if args and args[0] == "group" and "payload" in query
    ]
    version_checks = [
        (query, args) for query, args in normal_calls if query.startswith("SELECT id,version FROM entries")
    ]
    plans = []
    with store.transaction() as db:
        for query, args in version_checks:
            plans.extend(row[-1] for row in db.sql("EXPLAIN QUERY PLAN " + query, args).fetchall())
    if mode != "disabled":
        assert len(payload_group_reads) == 1 and version_checks
        assert all("INDEX" in plan and "kind=? AND id=?" in plan for plan in plans), plans
    else:
        assert not payload_group_reads and not version_checks
    evidence = {
        "mode": mode,
        "status": status,
        "private_returned": isinstance(body, list) and any(row["id"] == private["id"] for row in body),
        "fresh_status": normal_status,
        "reader_writes": 0,
        "sql": len(read_calls),
        "normal_sql": len(normal_calls),
        "normal_group_payload_reads": len(payload_group_reads),
        "normal_version_checks": len(version_checks),
        "normal_version_plans": plans,
    }
    request.node.user_properties.append(("menu_freshness374", json.dumps(evidence, ensure_ascii=False)))
    assert (status, body) == (normal_status, normal_body), evidence
    if mode == "disabled":
        assert (status, body) == (403, {"detail": "このアカウントの利用は停止されています。"})
    else:
        assert status == 200 and private["id"] not in {row["id"] for row in body}
        assert next(row for row in body if row["id"] == public["id"])["name"] == "合成の公開部署"


def test_storage_duplicate_call_sites(tmp_path, expected_error):
    """同一行の二重更新と同じSQL文の追加実行を、既存登録への重複吸収として見逃さない。"""
    import shutil

    from packages.tools.testing.storage_inventory import sources
    from packages.tools.testing.storage_routes import check_writers, static_summary

    for base in ("packages/backend/src", "packages/database/src"):
        shutil.copytree(base, tmp_path / base, ignore=shutil.ignore_patterns("__pycache__"))
    baseline = sources()
    writes = check_writers()
    summary = static_summary()
    assert sources(tmp_path) == baseline and check_writers(tmp_path) == writes
    assert static_summary(tmp_path) == summary
    directory = tmp_path / "packages/backend/src/directory.py"
    original = directory.read_text()
    write = 'w.db.put("profile", {**old, **current})'
    assert original.count(write) == 1
    directory.write_text(original.replace(write, write + "; " + write))
    with expected_error(ValueError, match="重複"):
        check_writers(tmp_path)
    directory.write_text(original)
    store = tmp_path / "packages/database/src/store.py"
    original = store.read_text()
    for statement in (
        "conn.execute(SCHEMA)",
        'self.sql("DELETE FROM entries WHERE kind=? AND id=?", (kind, key))',
    ):
        assert original.count(statement) == 1
        store.write_text(original.replace(statement, statement + "; " + statement))
        with expected_error(ValueError, match="重複"):
            sources(tmp_path)
    store.write_text(original)
    assert sources(tmp_path) == baseline and check_writers(tmp_path) == writes
    assert static_summary(tmp_path) == summary

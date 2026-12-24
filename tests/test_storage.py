import io
from unittest.mock import MagicMock

from packages.backend.src import worker
from packages.database.src import store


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
    repo = store.Objects()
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


def test_worker_retries(monkeypatch):
    """索引に失敗したメッセージだけを再配信する。"""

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
        wiki.db.put("rev", {"id": f"r{i}", "title": f"手順{i}", "number": 1})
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
    objects = store.Objects()
    objects.save("one", {"title": "本文"})
    assert objects.read("one") == {"title": "本文"}


def test_lifecycle_cleanup(wiki, expected_error):
    """後片付けは実行名・所有者・閲覧範囲を検証し、別グループと通常の文書を保持する。"""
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


def test_lifecycle_verdict(expected_error):
    """本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。"""
    from packages.tools.ci.lifecycle import verify

    sha = "a" * 40
    checks = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    assert verify({"sha": sha, "checks": checks}, sha) == sha
    for changed in ({"sha": "b" * 40, "checks": checks}, {"sha": sha, "checks": checks[:-1]}):
        with expected_error(ValueError):
            verify(changed, sha)


def test_wiki_scale_distribution_and_budget():
    """同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。"""
    import pytest

    from packages.tools.testing.wiki_scale import enforce, workload

    first = workload(2, 2)
    second = workload(2, 2)
    assert first["dataset_sha256"] == second["dataset_sha256"]
    assert first["authorized"] == 36 and first["audit_events"] == 576
    for metric, budget in first["budgets"].items():
        with pytest.raises(ValueError, match=metric):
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
    objects = store.Objects()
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

    objects = store.Objects()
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
        w = Wiki(db, store.Objects(), "owner")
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


def test_audit_trace_lookup(wiki):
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
    import pytest

    with pytest.raises(ValueError, match="索引のキー"):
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
    with pytest.raises(Conflict), transaction(True) as batch:
        batch.record_audit(collision)
    with transaction() as read:
        assert read.get("audit", collision["id"]) is None
        assert read.get("audit-trace", index["id"]) == index


def test_catalog_pages(checked_response, monkeypatch):
    """所属・停止・メタデータを適用した文書だけを件数とページに含め、版の読取と返却量をページに限定する。"""
    from collections import Counter

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from tests.test_publication import doc, group, update

    visible, scoped, tags = [], [], []
    tag_id = None
    with store.transaction(True) as db:
        w = Wiki(db, store.Objects(), "owner", admin=True)
        scope = group(w, "部署", members=["reader"])
        hidden = group(w, "部署", name="非表示範囲")
        project = group(w, members=["reader"])
        tag_id = scope["id"]
        for i in range(215):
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
                "rev", dict(id=revision, title=f"合成文書 {i}", number=1, metadata=[tag_id] if i % 3 == 0 else [])
            )
            if allowed and not paused:
                visible.append((key, revision))
                if document["viewers"]:
                    scoped.append((key, revision))
                if i % 3 == 0:
                    tags.append((key, revision))
        plan = db.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?",
            ("doc", visible[90][0], 100),
        ).fetchall()
    assert any("INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan)
    assert len(visible) == 110
    reads = Counter()
    statements = []
    decode, sql = store.Store.decode, store.Store.sql

    def count_decode(db, kind, row):
        reads[kind] += 1
        return decode(db, kind, row)

    def count_sql(db, statement, args=()):
        statements.append((statement, args))
        return sql(db, statement, args)

    monkeypatch.setattr(store.Store, "decode", count_decode)
    monkeypatch.setattr(store.Store, "sql", count_sql)
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    with checked_response("capability", "/api/me", params={"catalog": True}) as response:
        assert response.json() == {"subject": "reader", "auditor": False, "admin": False, "catalog_paging": True}
    reads.clear()
    statements.clear()
    with checked_response("legacy", "/api/documents") as response:
        assert [(row["id"], row["revision"]) for row in response.json()] == visible
        legacy_size = len(response.content)
    assert reads["rev"] == len(visible) + 2  # Legacy listing reads paused revisions before excluding them.
    for name, requested in (("first", 1), ("middle", 6), ("last", 11), ("clamp", 99)):
        reads.clear()
        statements.clear()
        actual = min(requested, 11)
        with checked_response(name, "/api/catalog", params={"number": requested}) as response:
            body = response.json()
            seen = body["number"], body["total"], [(row["id"], row["revision"]) for row in body["rows"]]
            assert seen == (actual, len(visible), visible[(actual - 1) * 10 : actual * 10])
        assert reads["rev"] == 10 and reads["doc"] == 215
        assert len(response.content) * 5 < legacy_size
        assert all("LIMIT" in statement for statement, args in statements if args and args[0] == "doc")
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
        w = Wiki(db, store.Objects(), "owner", admin=True)
        w.configure("field", "プロジェクト", {"label": "プロジェクト", "visibility": "全員", "expected": 0})
        restricted = group(w, name="閲覧申請対象")
        locked = update(w, doc(w, restricted, request_access=True, access_steps=["person/owner"]))
        group(w, "部署", name="審査担当の所属", members=["reviewer"])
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
    app.dependency_overrides[principal] = lambda: ("reviewer", False, False)
    with checked_response("outside-reviewer", "/api/catalog") as response:
        body = response.json()
        assert body["work"] is True and body["rows"] == []

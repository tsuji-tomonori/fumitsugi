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


def test_aws_adapters(monkeypatch):
    """本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。"""
    import boto3
    import psycopg

    cloud = MagicMock()
    monkeypatch.setattr(boto3, "client", lambda service: cloud)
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
    store.Store(conn).sql("select x where id=?", ("x",))
    conn.execute.assert_called_once_with("select x where id=%s", ("x",))


def test_migration(monkeypatch, expected_error):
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


def test_worker_retries(monkeypatch):
    """索引に失敗したメッセージだけを再配信する。"""

    def process(key):
        if key == "unavailable":
            raise OSError()

    monkeypatch.setattr(worker, "process", process)
    response = worker.consume({"Records": [{"messageId": x, "body": x} for x in ["ok", "unavailable"]]}, None)
    assert response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}]

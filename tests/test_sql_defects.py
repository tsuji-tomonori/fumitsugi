"""既存の永続化契約と将来形式の隔離実験を同じ固定行で検証する。"""

import json
import sqlite3
from contextlib import closing

import pytest

from packages.database.src import store
from packages.tools.testing import migration_lab

SEEDS = (
    ("doc", "a", 3, {"id": "a", "project": "p", "owner": "actor", "published": "one", "viewers": ["red"]}),
    (
        "doc",
        "b",
        8,
        {"id": "b", "project": "p", "owner": "actor", "published": "two", "viewers": [], "access_epoch": 5},
    ),
    ("profile", "a", 2, {"id": "a", "name": "person"}),
)
OPEN = sqlite3.connect


class Interrupted(Exception):
    pass


def snapshot(path):
    with closing(OPEN(path.as_uri() + "?mode=ro", uri=True)) as db:
        return {
            "rows": [list(row) for row in db.execute("SELECT * FROM entries ORDER BY kind,id,version")],
            "floor": db.execute("PRAGMA user_version").fetchone()[0],
        }


@pytest.fixture
def sample(tmp_path, monkeypatch, request):
    path = tmp_path / "defects.sqlite"
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.setenv("WIKI_DB", str(path))
    trace = []

    def connect(*args, **options):
        connection = OPEN(*args, **options)
        connection.set_trace_callback(trace.append)
        return connection

    monkeypatch.setattr(store.sqlite3, "connect", connect)
    with closing(store.connect()) as db, db:
        db.executemany(
            "INSERT INTO entries(kind,id,version,payload) VALUES (?,?,?,?)",
            [(kind, key, version, json.dumps(payload, sort_keys=True)) for kind, key, version, payload in SEEDS],
        )
    before = snapshot(path)
    begin = len(trace)

    def record(observed):
        after = snapshot(path)
        result = dict(setup=trace[:begin], sql=trace[begin:], before=before, after=after, observed=observed)
        request.node.user_properties.append(("sql_execution", json.dumps(result, sort_keys=True)))
        return after

    return path, before, record


def try_insert(version, data):
    try:
        with store.transaction(write=True) as db:
            db.conn.execute(
                "INSERT INTO entries VALUES ('doc',?,?,?)", ("a" if version == 4 else "c", version, data)
            )
    except store.Conflict:
        return "conflict"
    return "inserted"


def test_sql_primary_key(sample):
    """永続化担当者は同じ種別とIDを重複登録できず、別種別の同一IDを維持する。"""
    _, before, record = sample
    result = try_insert(4, "{}")
    after = record(result)
    assert (result, after) == ("conflict", before), "[sql-primary-key] 同じ種別とIDの重複を拒否する"


def test_sql_payload_not_null(sample):
    """永続化担当者は内容がNULLの行を確定できない。"""
    _, before, record = sample
    result = try_insert(1, None)
    after = record(result)
    assert (result, after) == ("conflict", before), "[sql-not-null] 内容のNULLを拒否する"


def test_sql_stale_version(sample):
    """同じ物理版を読んだ後発の接続は先発の確定行を上書きできない。"""
    path, _, record = sample
    with closing(store.connect()) as old:
        stale = store.Store(old)
        row = stale.get("doc", "a")
        with store.transaction(write=True) as other:
            other.put("doc", other.get("doc", "a") | {"published": "next"})
        committed = snapshot(path)
        try:
            with old:
                stale.put("doc", row | {"published": "lost"})
        except store.Conflict:
            result = "conflict"
        else:
            result = "overwritten"
    after = record(result)
    assert (result, after) == ("conflict", committed), "[sql-stale] 旧物理版の上書きを拒否する"


def test_sql_next_version(sample):
    """保存者は内容更新と同時に対象行の物理版だけを一つ進める。"""
    _, before, record = sample
    with store.transaction(write=True) as db:
        db.put("doc", db.get("doc", "a") | {"published": "next"})
    after = record("updated")
    assert [row[2] for row in after["rows"]] == [before["rows"][0][2] + 1, 8, 2], (
        "[sql-version] 更新した行の物理版を進める"
    )


def test_sql_record_kind(sample):
    """利用者は同じIDの文書と個人情報を取り違えない。"""
    _, before, record = sample
    with store.transaction() as db:
        profile = db.get("profile", "a")
    after = record(profile)
    assert (profile, after) == ({"id": "a", "name": "person"}, before), "[sql-kind] 種別の違う同一IDを返さない"


def test_sql_audience(sample):
    """一覧を読む人は現在所属しない公開先の文書をページに含めない。"""
    _, before, record = sample
    with store.transaction() as db:
        keys = db.catalog_keys("doc", ["p"], "actor", [], ["blue"], 10, 0, record=False)
    after = record(keys)
    assert (keys, after) == ((("b", 8),), before), "[sql-audience] 未所属の文書を一覧から除く"


def test_sql_rollback(sample):
    """処理が途中で止まれば削除済みの行も他の接続から元のまま見える。"""
    _, before, record = sample
    try:
        with store.transaction(write=True) as db:
            db.remove("profile", "a")
            raise Interrupted
    except Interrupted:
        after = record("interrupted")
    assert after == before, "[sql-rollback] 未確定の削除を取り消す"


def test_sql_migration_rollback(sample):
    """移行担当者は閲覧世代補填の直後に停止しても旧形式のまま再開できる。"""
    path, before, record = sample

    def stop(point):
        if point == "after-backfill":
            raise Interrupted

    try:
        migration_lab.migrate(path, stop)
    except Interrupted:
        after = record("interrupted")
    assert after == before, "[sql-partial] 移行途中の補填を確定しない"


def test_sql_epoch_default(sample):
    """旧文書の閲覧世代だけを既存の読み取り規則の初期値で補う。"""
    path, _, record = sample
    migration_lab.migrate(path, lambda _: None)
    after = record("migrated")
    assert json.loads(after["rows"][0][3]).get("access_epoch") == 0, "[sql-default] 不在の閲覧世代をゼロに補う"


def test_sql_epoch_preserved(sample):
    """移行担当者は既存の閲覧世代と文書以外の行を一切書き換えない。"""
    path, before, record = sample
    migration_lab.migrate(path, lambda _: None)
    after = record("migrated")
    assert after["rows"][1:] == before["rows"][1:], "[sql-overwrite] 既存の閲覧世代を上書きしない"

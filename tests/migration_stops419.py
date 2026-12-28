"""実DDL・模擬権限と、隔離した論理形式の停止と再開。"""

import json
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from threading import Event

from packages.database.src import store
from packages.tools.testing import migration_lab as lab

ROLES = ("arn:aws:iam::111111111111:role/Application", "arn:aws:iam::111111111111:role/Cleanup")
TABLE = "GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app"
ROLE = "CREATE ROLE fumitsugi_app WITH LOGIN"
FIND = "SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'"
BINDINGS = tuple(f"AWS IAM GRANT fumitsugi_app TO '{r}'" for r in ROLES)
STATEMENTS = (store.SCHEMA, FIND, ROLE, *BINDINGS, TABLE)
BASE = (
    ("access", "x", 5, '{"id":"x","epoch":0}'),
    ("doc", "a", 7, '{"id":"a"}'),
    ("doc", "b", 9, '{"id":"b","access_epoch":6}'),
)


class Stop(Exception):
    pass


def prepare(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(store.SCHEMA)
        db.executemany("INSERT INTO entries VALUES(?,?,?,?)", BASE)


def snapshot(path):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        floor = db.execute("PRAGMA user_version").fetchone()[0]
        rows = db.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
        schema = list(db.execute("PRAGMA table_info(entries)"))
        return floor, rows, schema


class Permissions:
    def __init__(self, path):
        self.path = path
        self.execute_at = lambda point: None
        self.calls = []

    @property
    def rights(self):
        with closing(sqlite3.connect(self.path)) as conn:
            return sorted(r[0] for r in conn.execute("SELECT statement FROM grants"))

    def connect(self, admin):
        if not admin:
            raise ValueError("管理用の別接続が必要です。")
        return Admin(self)


class Admin:
    def __init__(self, role):
        self.role = role
        self.autocommit = False

    def __enter__(self):
        self.db = sqlite3.connect(self.role.path, autocommit=True)
        self.db.execute("CREATE TABLE IF NOT EXISTS grants(statement TEXT PRIMARY KEY)")
        return self

    def __exit__(self, *args):
        self.db.close()

    def execute(self, sql):
        if not self.autocommit or sql not in STATEMENTS:
            raise ValueError("未登録の権限操作または確定方式です。")
        index = STATEMENTS.index(sql)
        self.role.execute_at(("before", index))
        if sql == store.SCHEMA:
            result = self.db.execute(sql)
        elif sql == FIND:
            result = self.db.execute("SELECT 1 FROM grants WHERE statement=?", (ROLE,))
        elif sql == ROLE:
            result = self.db.execute("INSERT INTO grants VALUES(?)", (ROLE,))
        else:
            if ROLE not in self.role.rights:
                raise ValueError("対象の利用ロールがありません。")
            result = self.db.execute("INSERT OR IGNORE INTO grants VALUES(?)", (sql,))
        self.role.calls.append(index)
        self.role.execute_at(("after", index))
        return result


def setup_role(path, monkeypatch):
    prepare(path)
    role = Permissions(path)
    monkeypatch.setenv("APP_ROLE", ROLES[0])
    monkeypatch.setenv("CLEANUP_ROLE", ROLES[1])
    monkeypatch.setattr(store, "connect", role.connect)
    return role


def logical_race(path):
    preparing = Event()
    waiting = Event()

    def checkpoint(step):
        if step == "before-backfill":
            preparing.set()
            if not waiting.wait(10):
                raise TimeoutError("別接続が待機に入りません。")

    def trace(query):
        if query == "BEGIN IMMEDIATE":
            waiting.set()

    with ThreadPoolExecutor(2) as pool:
        first = pool.submit(lab.migrate, path, checkpoint)
        if not preparing.wait(10):
            raise TimeoutError("補填の開始を観測できません。")
        second = pool.submit(lab.migrate, path, lambda step: None, trace)
        first.result(timeout=15)
        second.result(timeout=15)
    return snapshot(path)


def document_legacy(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(
            "UPDATE entries SET payload=json_set(json_remove(payload,'$.access_epoch'),'$.viewers',json_array(json_extract(payload,'$.project'))) WHERE kind='doc'"
        )


def business(path):
    floor, rows, _ = snapshot(path)
    data = {(kind, key): (version, json.loads(payload)) for kind, key, version, payload in rows}
    return floor, data


def stable_state(folder):
    floor, data = business(folder / "db.sqlite")
    business_rows = {k: v for k, v in data.items() if k[0] not in {"audit", "audit-trace"}}
    events = {k: v for k, v in data.items() if k[0] == "audit"}
    indexes = {k: v for k, v in data.items() if k[0] == "audit-trace"}
    objects = {p.name: p.read_bytes() for p in (folder / "objects").iterdir() if p.is_file()}
    return floor, business_rows, events, indexes, objects

"""合成の同じ初期行から実ドライバー、独立例、SQL解釈を照合する。"""

import json
import os
import sqlite3
import subprocess
import tempfile
from contextlib import closing, contextmanager
from pathlib import Path

import psycopg

from packages.database.src import store
from packages.tools.ci.obligation_scope import digest
from packages.tools.testing import sql_meaning as model

# 一覧の候補選択であり、本文を返す最終認可は別に検証する。
SAMPLES = {
    "a": {},
    "b": {"viewers": None},
    "c": {"viewers": []},
    "d": {"viewers": ["team", "team"]},
    "e": {"viewers": ["elsewhere"]},
    "f": {"viewers": "team"},
    "g": {"viewers": ["elsewhere", "team"]},
    "h'": {"viewers": ["another"]},
}
CASES = {
    "specific": ("point", ["doc", "d"], ["d"]),
    "index": ("point", ["index", "d"], ["d"]),
    "absent": ("point", ["index", "a"], []),
    "literal": ("point", ["doc", "h'"], ["h'"]),
    "no-membership": ("candidates", ["doc", "", [], 10], ["a", "b", "c", "f"]),
    "duplicate": ("candidates", ["doc", "", ["team", "team"], 10], ["a", "b", "c", "d", "f", "g"]),
    "after": ("candidates", ["doc", "d", ["team"], 1], ["f"]),
    "other-group": ("candidates", ["doc", "b", ["elsewhere"], 10], ["c", "e", "f", "g"]),
    "limit-zero": ("candidates", ["doc", "", ["team"], 0], []),
    "end": ("candidates", ["doc", "h'", ["another"], 9], []),
    "same-id": ("createEntry", ["index", "a"], "ok"),
    "already": ("createEntry", ["doc", "a"], "duplicate"),
    "null": ("createEntry", ["doc", "i"], "null"),
    "current": ("replaceEntry", ["doc", "d", 4], "ok"),
    "stale": ("replaceEntry", ["doc", "d", 3], "conflict"),
    "future": ("replaceEntry", ["doc", "d", 5], "conflict"),
    "missing": ("replaceEntry", ["index", "a", 4], "conflict"),
    "delete": ("eraseEntry", ["doc", "d"], 1),
    "missing-delete": ("eraseEntry", ["index", "e"], 0),
}


def initial():
    return [dict(kind="doc", key=k, version=4, payload={"id": k, **body}) for k, body in SAMPLES.items()] + [
        dict(kind="index", key="d", version=4, payload={"id": "d", "value": "twin"})
    ]


def value(key):
    return {"id": key, "value": "変更"}


def expected(name):
    operation, params, answer = CASES[name]
    kind, key = params[:2]
    before = initial()
    if isinstance(answer, list):
        selection = [r for r in before if r["kind"] == kind and r["key"] in answer]
        if [r["key"] for r in selection] != answer:
            raise ValueError("独立例が初期行と不整合です。")
        return dict(status="ok", rows=before, count=len(answer), selection=selection)
    if operation == "eraseEntry":
        rest = [r for r in before if (r["kind"], r["key"]) != (kind, key)]
        return dict(status="ok", rows=rest, count=answer)
    if answer != "ok":
        return dict(status=answer, rows=before, count=0)
    if operation == "createEntry":
        before.insert(len(SAMPLES), dict(kind="index", key="a", version=1, payload=value("a")))
    else:
        before[list(SAMPLES).index("d")].update(version=5, payload=value("d"))
    return dict(status="ok", rows=before, count=1)


def parameters(name):
    op, params, _ = CASES[name]
    kind, key = params[:2]
    data = json.dumps(value(key), ensure_ascii=False, separators=(",", ":"))
    if op == "createEntry":
        return [kind, key, None if name == "null" else data]
    if op == "replaceEntry":
        return [data, *params]
    if op == "candidates":
        return [kind, key, json.dumps(params[2]), params[3]]
    return params


@contextmanager
def postgres(binary):
    with tempfile.TemporaryDirectory(prefix="fumitsugi-sql-") as temp:
        data = Path(temp) / "data"
        env = {k: v for k, v in os.environ.items() if not k.startswith(("PG", "AWS_"))}

        def run(program, *args):
            subprocess.run(
                [str(binary / program), "-D", str(data), *args],
                check=True,
                env=env,
                timeout=90,
                capture_output=True,
                text=True,
            )

        run("initdb", "-A", "trust", "-U", "tester", "--no-locale", "--encoding=UTF8", "--auth-host=reject")
        flags = f"-k {temp} -c listen_addresses='' -c unix_socket_permissions=0700"
        run("pg_ctl", "-l", str(Path(temp) / "postgres.log"), "-o", flags, "-w", "start")
        try:
            with closing(
                psycopg.connect(host=temp, user="tester", dbname="postgres", connect_timeout=5, autocommit=True)
            ) as db:
                yield db
        finally:
            run("pg_ctl", "-m", "fast", "-w", "stop")


class Observe:
    def __init__(self, connection, inject_null):
        self.raw = connection
        self.inject_null = inject_null
        self.entries = []

    def execute(self, sql, args):
        params = list(args)
        if self.inject_null:
            params[-1] = None
        self.entries.append((sql, params))
        self.cursor = self.raw.execute(sql, params)
        return self.cursor


def perform(db, op, params):
    kind, key = params[:2]
    if op == "point":
        item = db.get(kind, key)
        return [] if item is None else [item]
    if op == "candidates":
        return db.window(kind, key, params[3], memberships=params[2])
    if op == "eraseEntry":
        db.remove(kind, key)
    else:
        if op == "replaceEntry":
            db.versions[kind, key] = params[2]
        db.put(kind, value(key))


def execute(conn, name):
    op, params, _ = CASES[name]
    conn.execute("DELETE FROM entries")
    for row in initial():
        slots = "?,?,?,?" if isinstance(conn, sqlite3.Connection) else "%s,%s,%s,%s"
        conn.execute(
            f"INSERT INTO entries VALUES ({slots})",
            (row["kind"], row["key"], row["version"], json.dumps(row["payload"])),
        )
    db = store.Store(conn)
    db.conn = observer = Observe(conn, name == "null")
    effect = dict(status="ok", count=0)
    try:
        data = perform(db, op, params)
    except store.Conflict:
        effect["status"] = "conflict"
    except (sqlite3.IntegrityError, psycopg.IntegrityError) as error:
        codes = {
            "SQLITE_CONSTRAINT_PRIMARYKEY": "duplicate",
            "23505": "duplicate",
            "SQLITE_CONSTRAINT_NOTNULL": "null",
            "23502": "null",
        }
        effect["status"] = codes[getattr(error, "sqlite_errorname", None) or error.sqlstate]
    else:
        if data is not None:
            kind = params[0]
            effect.update(
                selection=[
                    dict(kind=kind, key=d["id"], version=db.versions[kind, d["id"]], payload=d) for d in data
                ],
                count=len(data),
            )
        else:
            effect["count"] = observer.cursor.rowcount
    effect["rows"] = [
        dict(kind=k, key=i, version=v, payload=json.loads(body))
        for k, i, v, body in conn.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id")
    ]
    [(sql, args)] = observer.entries
    return dict(name=name, sql=sql, args=args, actual=effect)


def compare(rows, dialect):
    shapes = {}
    for name, item in zip(CASES, rows, strict=True):
        query = model.parse(item["sql"], dialect)
        op = CASES[name][0]
        if name != item["name"] or query["name"] != op or parameters(name) != item["args"]:
            raise ValueError(f"操作・引数の取違えです。{name}")
        interpretation = model.evaluate(query, item["args"], initial())
        baseline = expected(name)
        if digest(interpretation) != digest(baseline) or digest(item["actual"]) != digest(baseline):
            raise ValueError(f"実DB・SQL変換・独立例が不一致です。{name}")
        entry = {"sql": item["sql"], "model": query}
        if shapes.setdefault(op, entry) != entry:
            raise ValueError(f"同じ操作に異なる発行文があります。{op}")
    if list(shapes) != list(model.SLOTS):
        raise ValueError("対象SQLの分母が一致しません。")
    return shapes


def physical(conn, dialect):
    if dialect == "sqlite":
        columns = list(conn.execute("PRAGMA table_info(entries)"))
        [primary] = [row[1] for row in conn.execute("PRAGMA index_list(entries)") if row[2:4] == (1, "pk")]
        keys = [r[2] for r in conn.execute("SELECT * FROM pragma_index_info(?) ORDER BY seqno", (primary,))]
        required = [row[1] for row in columns if row[3]]
    else:
        keys = [
            row[0]
            for row in conn.execute("""SELECT key.column_name FROM information_schema.key_column_usage AS key
          JOIN information_schema.table_constraints AS c USING (table_schema, table_name, constraint_name)
          WHERE key.table_schema=current_schema() AND key.table_name='entries' AND c.constraint_type='PRIMARY KEY'
          ORDER BY key.ordinal_position""")
        ]
        required = [
            row[0]
            for row in conn.execute("""SELECT column_name FROM information_schema.columns
          WHERE table_schema=current_schema() AND table_name='entries' AND is_nullable='NO'
          ORDER BY ordinal_position""")
        ]
    return dict(primary=keys, non_null=required)


def replay(conn, dialect):
    conn.execute(store.SCHEMA)
    rows = [execute(conn, name) for name in CASES]
    index = physical(conn, dialect)
    if index != model.schema(store.SCHEMA):
        raise ValueError("実DBの主キーまたはNULL制約が異なります。")
    return dict(rows=rows, statements=compare(rows, dialect), index=index)


def sqlite():
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as conn:
        return replay(conn, "sqlite")

"""合成SQLiteの実行SQLと、別接続から読み直した確定行を照合する。"""

import inspect
import json
import os
import re
import sqlite3
from collections import Counter
from contextlib import closing, contextmanager
from pathlib import Path

from packages.database.src import store
from packages.tools.testing.storage_inventory import INVARIANTS, SQL_CONSTANTS


def snapshot():
    if os.getenv("DSQL_HOST") or os.getenv("BODY_BUCKET"):
        raise ValueError("合成SQLite専用の検査です。")
    path = Path(os.environ["WIKI_DB"]).resolve(strict=True)
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        rows = db.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
    return {(kind, key): (version, json.loads(data)) for kind, key, version, data in rows}


def object_snapshot():
    root = Path(os.environ["WIKI_OBJECTS"])
    return {p.name: p.read_bytes() for p in root.glob("*") if p.is_file()}


def changed(before, after):
    return {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}


def operation(statement, args):
    if not re.search(r"\bentries\b", statement):
        raise ValueError("未登録の物理表にアクセスしています。")
    verb = statement.split()[0].upper()
    if verb == "SELECT":
        literal = re.search(r"kind='([a-z-]+)'", statement)
        kind = literal.group(1) if literal else args[0]
        key = None
    elif verb == "UPDATE":
        kind, key = args[1:3]
    elif verb in {"INSERT", "DELETE"}:
        kind, key = args[:2]
    else:
        raise ValueError("未登録のSQLです。")
    if kind not in INVARIANTS:
        raise ValueError("未登録のレコード種別にアクセスしています。")
    return verb, kind, key


def native_operation(statement):
    """SQLiteの実際に実行したSQLから、業務データ本文を残さず対象キーを抽出する。"""
    literal = r"'((?:[^']|'')*)'"
    quoted = r"'(?:[^']|'')*'"
    verb = statement.split()[0].upper()
    if statement in {"BEGIN", "BEGIN IMMEDIATE", "COMMIT", "ROLLBACK"}:
        return verb, None, None
    if verb == "SELECT":
        select = r"SELECT id,version,payload FROM entries WHERE kind=" + literal
        in_list = r" AND id IN \(" + quoted + r"(?:," + quoted + r")*\)"
        range_clause = r" AND id>=" + quoted + r" AND id<" + quoted
        catalogs = [
            re.escape(SQL_CONSTANTS[name])
            .replace(r"\?", literal, 1)
            .replace(r"\?", quoted, 2)
            .replace(r"\?", r"[0-9]+")
            for name in ("CATALOG_SQLITE", "CATALOG_SUMMARY_SQLITE")
        ]
        counts = re.escape(SQL_CONSTANTS["CATALOG_COUNTS_SQLITE"]).replace(r"\?", quoted, 3)
        counts = counts.replace(re.escape("kind='doc'"), "kind='(doc)'")
        page_keys = re.escape(SQL_CONSTANTS["CATALOG_KEYS_SQLITE"]).replace(r"\?", quoted, 4)
        page_keys = page_keys.replace(r"\?", r"[0-9]+")
        page_keys = page_keys.replace(re.escape("kind='doc'"), "kind='(doc)'")
        reference_keys = re.escape(SQL_CONSTANTS["CATALOG_REFERENCE_KEYS_SQLITE"]).replace(r"\?", quoted, 3)
        reference_keys = reference_keys.replace(re.escape("kind='doc'"), "kind='(doc)'")
        metadata = re.escape(SQL_CONSTANTS["CATALOG_METADATA_SQLITE"]).replace(r"\?", quoted, 2)
        metadata = metadata.replace(re.escape("kind='rev'"), "kind='(rev)'")
        patterns = (
            metadata,
            reference_keys,
            counts,
            page_keys,
            page_keys.replace(re.escape("ORDER BY id LIMIT"), re.escape("ORDER BY id DESC LIMIT")),
            r"SELECT id,version FROM entries WHERE kind='(group)' ORDER BY id",
            select + r" AND id=" + quoted,
            select + in_list,
            select + r" ORDER BY id",
            select + r" AND id>" + quoted + r" ORDER BY id LIMIT [0-9]+",
            r"SELECT id,version FROM entries WHERE kind=" + literal + in_list,
            r"SELECT payload FROM entries WHERE kind='(audit)'" + range_clause,
            r"SELECT payload FROM entries WHERE kind='(audit)' AND id(?:<|>=)" + quoted,
            r"SELECT id,payload FROM entries WHERE kind='(audit-trace)'" + range_clause,
            *catalogs,
        )
    else:
        patterns = (
            {
                "INSERT": r"INSERT INTO entries\(kind,id,version,payload\) VALUES\("
                + literal
                + ","
                + literal
                + r",1,'(?:[^']|'')*'\)",
                "UPDATE": r"UPDATE entries SET version=version\+1,payload='(?:[^']|'')*' WHERE kind="
                + literal
                + " AND id="
                + literal
                + r" AND version=\d+",
                "DELETE": r"DELETE FROM entries WHERE kind=" + literal + " AND id=" + literal,
            }.get(verb, r"(?!)"),
        )
    match = next((found for pattern in patterns if (found := re.fullmatch(pattern, statement))), None)
    if not match:
        return "UNREGISTERED", None, None
    keys = [value.replace("''", "'") for value in match.groups()]
    return verb, keys[0], keys[1] if len(keys) == 2 else None


class Observer:
    """SQLiteのトレースは値を残さずSQL種別とトランザクションだけを観測する。"""

    def __init__(self, monkeypatch, *, record_sites=False):
        self.active = False
        self.events = []
        self.native = []
        self.sites = set()
        self.calls = set()
        self.record_sites = record_sites
        connect = store.connect
        sql = store.Store.sql

        def open_db(admin=False):
            conn = connect(admin)
            conn.set_trace_callback(self.trace)
            return conn

        def capture_stack(target, kind, verb):
            frame = inspect.currentframe()
            try:
                while frame:
                    filename = Path(frame.f_code.co_filename)
                    if "/packages/backend/src/" in str(filename) or "/packages/database/src/" in str(filename):
                        names = frame.f_code.co_qualname.split(".<locals>.")
                        # 台帳はクラス名を除き、入れ子の関数名は保持している。
                        function = ".".join([names[0].rsplit(".", 1)[-1], *names[1:]])
                        target.add((filename.name, function, frame.f_lineno, kind, verb))
                    frame = frame.f_back
            finally:
                del frame

        def sql_record(db, statement, args=()):
            if self.active:
                event = operation(statement, args)
                self.events.append(event)
                if self.record_sites:
                    capture_stack(self.sites, event[1], event[0])
            return sql(db, statement, args)

        monkeypatch.setattr(store, "connect", open_db)
        monkeypatch.setattr(store.Store, "sql", sql_record)
        if record_sites:

            def wrapped(method, original):
                def read(db, *args, **kwargs):
                    if self.active:
                        kinds = (
                            (args[0],)
                            if method not in ("document_audit", "indexed_audit")
                            else (("audit", "audit-trace") if method == "indexed_audit" else ("audit",))
                        )
                        for kind in kinds:
                            capture_stack(self.calls, kind, "CALL")
                    return original(db, *args, **kwargs)

                return read

            for method in (
                "get",
                "rows",
                "window",
                "catalog_counts",
                "catalog_keys",
                "catalog_reference_keys",
                "catalog_metadata",
                "prefetch",
                "document_audit",
                "indexed_audit",
            ):
                if hasattr(store.Store, method):
                    monkeypatch.setattr(store.Store, method, wrapped(method, getattr(store.Store, method)))

    def trace(self, statement):
        if self.active:
            self.native.append(native_operation(statement))

    @contextmanager
    def capture(self):
        self.events.clear()
        self.native.clear()
        self.sites.clear()
        self.calls.clear()
        self.active = True
        try:
            yield
        finally:
            self.active = False

    def receipt(self, before, after, expected, *, rollback=False, attempted=(), allow_read_renewal=False):
        return checked(
            self.events,
            self.native,
            before,
            after,
            expected,
            rollback=rollback,
            attempted=attempted,
            allow_read_renewal=allow_read_renewal,
        )


def checked(events, native, before, after, expected, *, rollback=False, attempted=(), allow_read_renewal=False):
    """別接続の行差分、SQL対象キー、物理版とCOMMIT/ROLLBACKを独立の期待値と比較する。"""
    crud = {"SELECT", "INSERT", "UPDATE", "DELETE"}
    verbs = [event[0] for event in native]
    if any(verb not in crud | {"BEGIN", "COMMIT", "ROLLBACK"} for verb in verbs):
        raise ValueError("未登録の直接SQLが実行されました。")
    if [event for event in native if event[0] in crud] != events:
        raise ValueError("実行したSQLite SQLと共通Storeの観測が一致しません。")
    mutations = [(verb, kind, key) for verb, kind, key in events if verb != "SELECT"]
    targets = {(kind, key) for _, kind, key in mutations}
    if not set(attempted) <= targets:
        raise ValueError("検査対象のSQLまで到達していません。")
    if changed(before, after) != set(expected) or not targets <= (set(expected) | set(attempted)):
        raise ValueError("許可した更新行と実測の差分またはSQL対象が一致しません。")
    if rollback:
        if before != after or "ROLLBACK" not in verbs or "COMMIT" in verbs:
            raise ValueError("拒否・障害時に確定行が変わりました。")
    else:
        if allow_read_renewal:
            wrote = False
            for verb in verbs:
                if verb in {"INSERT", "UPDATE", "DELETE"}:
                    wrote = True
                elif verb == "ROLLBACK" and wrote:
                    raise ValueError("読取りの再開前に未確定更新があります。")
                elif verb in {"COMMIT", "ROLLBACK"}:
                    wrote = False
        if "COMMIT" not in verbs or ("ROLLBACK" in verbs and not allow_read_renewal) or targets != set(expected):
            raise ValueError("成功時に確定していない更新があります。")
        versions = {row: value[0] for row, value in before.items()}
        for verb, kind, key in mutations:
            row = (kind, key)
            if verb == "INSERT" and row not in versions:
                versions[row] = 1
            elif verb == "UPDATE" and row in versions:
                versions[row] += 1
            elif verb == "DELETE" and row in versions:
                versions.pop(row)
            else:
                raise ValueError("物理版の遷移がSQLと一致しません。")
        if versions != {row: value[0] for row, value in after.items()}:
            raise ValueError("確定した物理版がSQLの遷移と一致しません。")
    # 受入証跡には件数と種別のみを残す。識別子や本文は含めない。
    return {
        "commit": not rollback,
        "changed": len(expected),
        "mutations": dict(sorted(Counter(f"{verb} {kind}" for verb, kind, _ in mutations).items())),
    }

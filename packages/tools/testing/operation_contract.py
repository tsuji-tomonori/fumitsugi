"""要求区間で読んだSQLの列と行、書き込んだ項目、実際の返却先を照合する。"""

import json
import sqlite3
from collections import Counter
from contextlib import closing
from pathlib import Path

from packages.database.src import store
from packages.tools.ci.obligation_scope import digest, load
from packages.tools.testing import record_fields
from packages.tools.testing.storage_trace import changed, operation

SPEC = Path(__file__).with_name("operation_contract.json")
WRITES = Path(__file__).with_name("storage_route_cases.json")
ARCHIVE = {
    "archive-current": ("graph-doc", "native-graph-new"),
    "archive-old": ("graph-doc", "native-old"),
    "office-original": ("office-document", "office-release"),
}


class Cursor:
    def __init__(self, cursor):
        self.cursor = cursor
        self.rows = []
        self.columns = [column[0] for column in cursor.description]

    def __iter__(self):
        for row in self.cursor:
            self.rows.append(row)
            yield row

    def fetchone(self):
        row = self.cursor.fetchone()
        if row is not None:
            self.rows.append(row)
        return row

    def fetchall(self):
        return list(self)


def compare_read(label, cursor, rows, columns, origins):
    if cursor.columns != columns:
        raise ValueError(f"読取列が一致しません。{label}")
    if label in ARCHIVE and columns == ["payload"] and rows:
        # 履歴は公開証人までの走査で終了する。UUID順に依存する走査件数は固定しない。
        if not cursor.rows or cursor.rows != rows[: len(cursor.rows)]:
            raise ValueError("監査読取の範囲が一致しません。")
        history = [json.loads(payload) for (payload,) in cursor.rows]
        document, revision = ARCHIVE[label]
        matches = [row["kind"] == "公開" and origins[row["revision"]] == revision for row in history]
        if any(origins[row["document"]] != document for row in history) or not matches[-1] or any(matches[:-1]):
            raise ValueError("対象版の公開まで監査を照合していません。")
        return ["公開照合"]
    if Counter(cursor.rows) != Counter(rows):
        raise ValueError(f"読取行の欠落・過剰・重複です。{label}")
    ids = []
    for row in rows:
        key = json.loads(row[0])["id"] if columns[0] == "payload" else row[0]
        if key not in origins:
            raise ValueError(f"準備または業務操作で生じていない読取対象です。{label}")
        ids.append(origins[key])
    return ids


def replay(label, statements, before, origins, layouts):
    selects = set()
    reads = Counter()
    seen = Counter()
    with closing(sqlite3.connect(":memory:")) as mirror:
        mirror.execute(store.SCHEMA)
        mirror.executemany(
            "INSERT INTO entries(kind,id,version,payload) VALUES (?,?,?,?)",
            [
                (kind, key, version, json.dumps(row, ensure_ascii=False, separators=(",", ":")))
                for (kind, key), (version, row) in before.items()
            ],
        )
        for statement, args, cursor in statements:
            verb, kind, _ = operation(statement, args)
            actual = mirror.execute(statement, args)
            if verb != "SELECT":
                continue
            columns = [col[0] for col in actual.description]
            shape = ",".join(columns)
            selects.add(kind + " " + layouts.get(shape, shape))
            reads[kind] += 1
            for who in compare_read(label, cursor, actual.fetchall(), columns, origins):
                seen[kind + "/" + who] += 1
    return {"reads": dict(reads), "selects": sorted(selects), "selected": dict(seen)}


def inventory(spec, writes):
    labels = spec["cases"]
    if (
        not labels
        or labels.keys() != writes.keys()
        or {row["response"] for row in labels.values()} != spec["projections"].keys()
    ):
        raise ValueError("読取、更新、返却の対象工程が一致しません。")
    return {
        label: record | {"fields": spec["projections"][record["response"]], "write": writes[label]}
        for label, record in labels.items()
    }


class Contract:
    def __init__(self):
        spec = load(SPEC)
        self.layouts = {columns: name for name, columns in spec["columns"].items()}
        self.cases = inventory(spec, load(WRITES)["audit-trace"])
        self.statements = []
        self.origins = {}
        self.receipts = {}

    def install(self, monkeypatch, observer):
        previous = store.Store.sql

        def observed(db, query, args=()):
            cursor = previous(db, query, args)
            if not observer.active:
                return cursor
            if cursor.description:
                cursor = Cursor(cursor)
            self.statements.append((query, args, cursor))
            return cursor

        monkeypatch.setattr(store.Store, "sql", observed)

    def verify(self, label, before, after, response, receipt):
        if label in self.receipts or label not in self.cases or not self.statements:
            raise ValueError(f"実行原本の重複・欠落・未登録です。{label}")
        expected = self.cases[label]
        pairs = changed(before, after)
        for _, key in sorted(pairs):
            self.origins.setdefault(key, label)
        measured = replay(label, self.statements, before, self.origins, self.layouts)
        fields, refs = record_fields.projection(response, self.origins)
        measured.update(
            changes=record_fields.modified(before, after, pairs),
            fields=fields,
            refs=refs,
            response=expected["response"],
            write=receipt,
        )
        self.statements.clear()
        for key, value in expected.items():
            if digest(value) != digest(measured[key]):
                raise ValueError(f"操作別CRUD・返却の不一致です。{label} {key}")
        self.receipts[label] = digest(measured)

    def result(self):
        if self.receipts.keys() != self.cases.keys() or self.statements:
            raise ValueError("未観測の工程または帰属しないSQLがあります。")
        return self.receipts

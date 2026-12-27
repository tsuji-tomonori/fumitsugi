"""文書別の監査照会をSQLiteで実測する。"""

import argparse
import json
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path
from time import perf_counter

from packages.database.src.store import AUDIT_RANGE, LEGACY_AUDIT, SCHEMA, Store


def measure(count):
    with tempfile.TemporaryDirectory() as work, closing(sqlite3.connect(Path(work) / "scale.db")) as conn:
        conn.execute(SCHEMA)
        insert = """WITH RECURSIVE seq(n) AS (
          VALUES(?) UNION ALL SELECT n+1 FROM seq WHERE n+1 < ?
        ) INSERT INTO entries SELECT 'audit', 'z/other/' || printf('%09d', n), 1,
          json_object('id', 'z/other/' || printf('%09d', n), 'document', 'other') FROM seq"""
        for start in range(0, count, 100000):
            conn.execute(insert, (start, min(start + 100000, count)))
        conn.executemany(
            "INSERT INTO entries VALUES ('audit', ?, 1, ?)",
            [
                ("a" * 32, json.dumps({"id": "a" * 32, "document": "target", "kind": "旧形式"})),
                ("b" * 32, json.dumps({"id": "b" * 32, "document": "other", "kind": "旧形式"})),
                ("z/target/1", json.dumps({"id": "z/target/1", "document": "target", "kind": "現形式"})),
            ],
        )
        conn.commit()
        plans = [
            p[-1]
            for query, args in ((AUDIT_RANGE, ("z/target/", "z/target0")), (LEGACY_AUDIT, ("z/",)))
            for p in conn.execute("EXPLAIN QUERY PLAN " + query, args)
        ]
        progress = 0

        def checkpoint():
            nonlocal progress
            progress += 1
            return 0

        conn.set_progress_handler(checkpoint, 100)
        start = perf_counter()
        rows = list(Store(conn).document_audit("target"))
        elapsed = (perf_counter() - start) * 1000
        conn.set_progress_handler(None, 0)
        if (
            sorted(row["kind"] for row in rows) != ["旧形式", "現形式"]
            or not all("SEARCH" in p and "INDEX" in p for p in plans)
            or progress > 5
        ):
            raise ValueError(f"文書別の索引照会を確認できません。{plans} {progress=}")
        return {
            "engine": "SQLite",
            "history_rows": count + 3,
            "returned": len(rows),
            "elapsed_ms": round(elapsed, 3),
            "vm_steps_under": (progress + 1) * 100,
            "plans": plans,
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=2_304)
    args = parser.parse_args()
    if args.rows < 1:
        parser.error("履歴件数は正の整数で指定してください。")
    print(json.dumps(measure(args.rows), ensure_ascii=False, indent=2))

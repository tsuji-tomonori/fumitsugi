"""旧文書の省略可能な閲覧世代を補う隔離SQLite用の移行実験。"""

import sqlite3
from contextlib import closing

from packages.database.src.store import SCHEMA

STEPS = (
    ("schema", SCHEMA),
    (
        "backfill",
        "UPDATE entries SET version=version+1, payload=json_set(payload,'$.access_epoch',0) "
        "WHERE kind='doc' AND json_type(payload,'$.access_epoch') IS NULL",
    ),
    ("floor", "PRAGMA user_version=1"),
)
POINTS = (
    *[f"{side}-{step}" for step, _ in STEPS for side in ("before", "after")],
    "before-commit",
    "after-commit",
)


def migrate(path, checkpoint, trace=None):
    with closing(sqlite3.connect(path, timeout=5)) as db, db:
        if trace is not None:
            db.set_trace_callback(trace)
        db.execute("BEGIN IMMEDIATE")
        floor = db.execute("PRAGMA user_version").fetchone()[0]
        if floor not in (0, 1):
            raise ValueError("この実験で読めない形式です。")
        for step, statement in STEPS:
            checkpoint("before-" + step)
            db.execute(statement)
            checkpoint("after-" + step)
        checkpoint("before-commit")
        db.commit()
        checkpoint("after-commit")

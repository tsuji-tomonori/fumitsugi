"""合成ブラウザー試験専用。承認済みの行を照合し、前後比較用のダイジェストだけを返す。"""

import hashlib
import json
import os
import sqlite3
import sys
from pathlib import Path


def fingerprint(key, revision, sequence):
    path = Path(os.environ.get("WIKI_DB", "fumitsugi.db")).resolve(strict=True)
    if os.getenv("DSQL_HOST"):
        raise ValueError("合成テストのSQLiteだけを読み取ります。")
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        db.execute("BEGIN")
        records = db.execute("SELECT kind, id, version, payload FROM entries ORDER BY kind, id").fetchall()
    digest = hashlib.sha256()
    facts = {}
    votes = []
    for kind, row, version, value in records:
        digest.update(json.dumps([kind, row, version, value]).encode())
        if (kind, row) in (("doc", key), ("rev", revision)):
            facts[kind] = json.loads(value)
        if kind == "audit" and row.startswith(("y/" + key + "/", "z/" + key + "/")):
            event = json.loads(value)
            if event["kind"] == "承認":
                votes.append((event["actor"], event["revision"]))
    doc, rev = facts["doc"], facts["rev"]
    if (
        doc["owner"] != "writer"
        or doc["sequence"] != sequence
        or doc["published"] != revision
        or doc["draft"] is not None
        or rev["status"] != "公開済み"
        or rev["votes"] != ["reader"]
        or votes != [("reader", revision)]
    ):
        raise ValueError("合成版の承認・監査結果が期待と異なります。")
    return digest.hexdigest()


if __name__ == "__main__":
    print(fingerprint(sys.argv[1], sys.argv[2], int(sys.argv[3])))

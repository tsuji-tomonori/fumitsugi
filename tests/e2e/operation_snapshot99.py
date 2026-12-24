"""合成文書の確定状態をローカルSQLiteと本文オブジェクトで照合する。"""

import hashlib
import json
import os
import re
import sqlite3
import sys
from pathlib import Path


def snapshot(key):
    if os.getenv("DSQL_HOST") or os.getenv("BODY_BUCKET") or not re.fullmatch(r"[a-f0-9]{32}", key):
        raise ValueError("合成試験の保存先だけを検査します。")
    db_path = Path(os.environ.get("WIKI_DB", "fumitsugi.db")).resolve(strict=True)
    objects = Path(os.environ.get("WIKI_OBJECTS", "build/objects"))
    identity = hashlib.sha256(("writer\0" + key).encode()).hexdigest()
    with sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True) as db:
        db.execute("BEGIN")
        records = db.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
    result = {"doc": None, "draft": None, "files": [], "revs": []}
    for kind, row, version, value in records:
        payload = json.loads(value)
        if kind == "doc" and row == key:
            result["doc"] = payload
            result["doc_version"] = version
        elif kind == "personal-draft" and row == identity:
            result["draft"] = payload
        elif kind == "personal-draft-file" and row.startswith(identity + "/"):
            result["files"].append(payload)
        elif kind == "rev" and payload.get("document") == key:
            result["revs"].append({"record": payload, "body": json.loads((objects / row).read_bytes())})
    if result["doc"] is None or result["doc"]["owner"] != "writer":
        raise ValueError("合成執筆者の文書を確認できません。")
    return result


if __name__ == "__main__":
    print(json.dumps(snapshot(sys.argv[1]), ensure_ascii=False))

"""合成読者の棚原本を独立した読取り専用SQLite接続で照合する。"""

import hashlib
import json
import os
import sqlite3
from pathlib import Path

from tests.e2e.trace99_snapshot import snapshot


def read():
    state = snapshot()
    db_path = Path(os.environ.get("WIKI_DB", "fumitsugi.db")).resolve(strict=True)
    with sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True) as db:
        rows = db.execute("SELECT id,version,payload FROM entries WHERE kind='favorite' ORDER BY id").fetchall()
    state["favorites"] = {}
    for key, version, payload in rows:
        row = json.loads(payload)
        if row.get("owner") == "reader":
            if state["rows"]["favorite/" + key] != [version, hashlib.sha256(payload.encode()).hexdigest()]:
                raise ValueError("棚の原本・物理版が一致しません。")
            state["favorites"][key] = row
    return state


if __name__ == "__main__":
    print(json.dumps(read(), ensure_ascii=False, sort_keys=True))

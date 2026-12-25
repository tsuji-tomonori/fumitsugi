"""合成執筆文書の版・個人下書き・判断・閲覧申請原本を照合する。"""

import hashlib
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

from tests.e2e.trace99_snapshot import snapshot


def read(key):
    if not re.fullmatch(r"[a-f0-9]{32}", key):
        raise ValueError("合成文書IDだけを検査します。")
    state = snapshot()
    path = Path(os.environ.get("WIKI_DB", "fumitsugi.db")).resolve(strict=True)
    personal = hashlib.sha256(("writer\0" + key).encode()).hexdigest()
    objects = Path(os.environ.get("WIKI_OBJECTS", "build/objects"))
    if state["rows"].get("doc/" + key, [None, {}])[1].get("owner") != "writer":
        raise ValueError("合成執筆者の文書だけを照合します。")
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        rows = db.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
    state.update(selected={}, bodies={})
    for kind, row, version, payload in rows:
        value = json.loads(payload)
        if (kind in {"rev", "decision", "access", "outbox"} and value.get("document") == key) or (
            kind == "personal-draft" and row == personal
        ):
            recorded = state["rows"][kind + "/" + row]
            independent = value if isinstance(recorded[1], dict) else hashlib.sha256(payload.encode()).hexdigest()
            if recorded != [version, independent]:
                raise ValueError("原本・物理版が一致しません。")
            state["selected"][kind + "/" + row] = value
            if kind == "rev":
                body = (objects / row).read_bytes()
                if hashlib.sha256(body).hexdigest() != state["objects"][row]:
                    raise ValueError("本文原本が一致しません。")
                state["bodies"][row] = json.loads(body)
    return state


if __name__ == "__main__":
    print(json.dumps(read(sys.argv[1]), ensure_ascii=False, sort_keys=True))

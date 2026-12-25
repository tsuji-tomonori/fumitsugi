"""合成DBの確定物理行と本文オブジェクトの読取り専用スナップショット。"""

import hashlib
import json
import os
import sqlite3
from pathlib import Path


def snapshot():
    if any(os.getenv(name) for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER")):
        raise ValueError("合成記録以外の保存先を使用できません。")
    db_path = Path(os.getenv("WIKI_DB", "fumitsugi.db")).resolve(strict=True)
    objects = Path(os.getenv("WIKI_OBJECTS", "build/objects"))
    with sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True) as db:
        rows = db.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
    invite_log = db_path.with_suffix(".trace99-invite.jsonl")
    exposed = {
        "group",
        "doc",
        "policy",
        "audit",
        "audit-trace",
        "audit-export",
        "bulletin",
        "profile",
        "read-receipt",
        "access",
        "access-history",
        "decision",
        "field",
        "governance",
        "org-audit",
    }
    return {
        "rows": {
            kind + "/" + key: [
                version,
                json.loads(payload) if kind in exposed else hashlib.sha256(payload.encode()).hexdigest(),
            ]
            for kind, key, version, payload in rows
        },
        "objects": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(objects.iterdir()) if p.is_file()
        },
        "invocations": [json.loads(line) for line in invite_log.read_text().splitlines()]
        if invite_log.exists()
        else [],
    }


if __name__ == "__main__":
    print(json.dumps(snapshot(), ensure_ascii=False, sort_keys=True))

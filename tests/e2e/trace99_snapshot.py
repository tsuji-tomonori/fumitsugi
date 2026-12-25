"""合成DBの確定物理行と本文オブジェクトの読取り専用スナップショット。"""

import hashlib
import json
import os
import sqlite3
import sys
from pathlib import Path


def snapshot(review=False, inquiry=False, dashboard=False):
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
    if review:
        exposed.update(("rule", "review"))
    if inquiry:
        exposed.update(("inquiry", "inquiry-audit", "inquiry-notice"))
    if dashboard:
        exposed.update(("notice", "rev"))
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
    if sys.argv[1:] not in ([], ["--review"], ["--inquiry"], ["--dashboard"]):
        raise ValueError("未登録の合成スナップショットです。")
    print(
        json.dumps(
            snapshot(
                review=sys.argv[1:] == ["--review"],
                inquiry=sys.argv[1:] == ["--inquiry"],
                dashboard=sys.argv[1:] == ["--dashboard"],
            ),
            ensure_ascii=False,
            sort_keys=True,
        )
    )

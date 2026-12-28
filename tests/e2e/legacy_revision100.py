"""合成ローカルDBだけで旧保存形式を作り、改訂後に不変であることを検査する。"""

import hashlib
import json
import os
import re
import sys
from pathlib import Path

from packages.database.src.objects import Objects
from packages.database.src.store import transaction


def legacy(action, document, revision):
    if os.getenv("DSQL_HOST") or os.getenv("BODY_BUCKET"):
        raise ValueError("合成データのみ")
    if not os.getenv("FUMITSUGI_TEST_PORT") or not re.fullmatch(r"[0-9a-f]{32}", revision):
        raise ValueError("合成ブラウザー工程の版だけを扱います。")
    stored = Path(os.environ.get("WIKI_OBJECTS", "build/objects")) / revision
    raw = json.dumps({"sections": [{"heading": "旧版", "text": "従来の本文"}]}).encode()
    with transaction(write=action == "prepare") as db:
        doc = db.get("doc", document)
        version = db.get("rev", revision)
        if (
            doc["owner"] != "writer"
            or version["document"] != document
            or type(version["number"]) is not int
            or version["number"] < 1
        ):
            raise ValueError("指定された合成旧版ではありません。")
        if action == "prepare":
            if (
                doc["published"] != revision
                or doc["draft"]
                or sum(row["document"] == document for row in db.rows("rev")) != 1
                or Objects().read(revision)["sections"] != [{"heading": "旧版", "text": "従来の本文"}]
            ):
                raise ValueError("合成初版のみ旧形式に変更できます。")
            stored.write_bytes(raw)
            version.pop("metadata", None)
            db.put("rev", version)
        elif action != "verify" or doc["published"] == revision:
            raise ValueError("新版の公開が必要です。")
        if stored.read_bytes() != raw or "metadata" in version:
            raise ValueError("旧形式の版が変更されました。")
        return f"{version['number']}:{hashlib.sha256(raw).hexdigest()}"


if __name__ == "__main__":
    print(legacy(*sys.argv[1:]))

"""専用隔離ブラウザー試験で実オブジェクト保存直後の中断だけを一度起こす。"""

import hashlib
import json
import os
import re
import sys
from pathlib import Path
from threading import Lock

from packages.database.src.objects import Objects
from packages.database.src.store import transaction

HEADING = "合成・表保存中断100"
TEXT = "障害対象の版"


def require_isolation():
    if (
        os.getenv("FUMITSUGI_NATIVE_GUIDE_ATOMIC") != "1"
        or os.getenv("FUMITSUGI_NATIVE_SPREADSHEETS") != "1"
        or not os.getenv("FUMITSUGI_TEST_PORT")
        or not os.getenv("WIKI_DB")
        or not os.getenv("WIKI_OBJECTS")
        or any(os.getenv(key) for key in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"))
    ):
        raise ValueError("表保存の合成中断試験は隔離SQLiteと合成オブジェクトに限ります。")


def install():
    require_isolation()
    original = Objects.save
    interrupted = set()
    lock = Lock()

    def once(objects, revision, payload):
        original(objects, revision, payload)
        spreadsheet = payload.get("spreadsheet") or {}
        target = spreadsheet.get("document")
        if (
            target
            and not objects.bucket
            and any(
                (section["heading"] == HEADING and TEXT in section["text"])
                for section in payload.get("sections", [])
            )
        ):
            with lock:
                if target not in interrupted:
                    interrupted.add(target)
                    raise TimeoutError("合成オブジェクト保存直後の中断")

    Objects.save = once


def legacy(action, document, revision):
    """隔離初版の同じ式の旧形式だけを合成し、新規公開の検査は回避しない。"""
    require_isolation()
    from packages.backend.src.spreadsheet import digest

    if action not in {"prepare", "verify"} or not all(
        re.fullmatch(r"[0-9a-f]{32}", key) for key in (document, revision)
    ):
        raise ValueError("指定できるのは隔離試験の文書・版だけです。")
    path = Path(os.environ["WIKI_OBJECTS"]) / revision
    with transaction(write=action == "prepare") as db:
        doc = db.get("doc", document)
        version = db.get("rev", revision)
        body = json.loads(path.read_bytes())
        book = body["spreadsheet"]
        sheet = book["tables"][0]["sheets"][0]
        if (
            doc["owner"] != "browser-user"
            or doc["published"] != revision
            or doc["draft"]
            or version["document"] != document
            or version["number"] != doc["sequence"]
            or sum(row["document"] == document for row in db.rows("rev")) != 1
            or version["title"] != "合成・旧数式100"
            or book["document"] != document
            or len(book["tables"]) != 1
            or len(book["tables"][0]["sheets"]) != 1
            or len(sheet["cells"]) != 2
            or sheet["cells"][1]["formula"] != "=1+2"
            or sheet["cells"][1]["result"] != {"kind": "number", "value": 3}
            or version["spreadsheet_digest"] != digest(book)
        ):
            raise ValueError("隔離された既知の合成初版ではありません。")
        if action == "prepare":
            if (
                sheet.get("calculation_version") != 1
                or not version.get("native_derivation")
                or version.get("native_derivation") != body.get("native_derivation")
            ):
                raise ValueError("現行形式の正しい合成初版からのみ準備できます。")
            sheet.pop("calculation_version")
            body.pop("native_derivation")
            version.pop("native_derivation")
            version["spreadsheet_digest"] = digest(book)
            path.write_bytes(json.dumps(body, ensure_ascii=False).encode())
            db.put("rev", version)
        elif "calculation_version" in sheet or "native_derivation" in version or "native_derivation" in body:
            raise ValueError("旧式の式と派生情報を変更してはいけません。")
    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    print(legacy(*sys.argv[1:]))

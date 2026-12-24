"""専用隔離ブラウザー試験で実オブジェクト保存直後の中断だけを一度起こす。"""

import os
from threading import Lock

from packages.database.src.store import Objects

HEADING = "合成・表保存中断100"
TEXT = "障害対象の版"


def install():
    if (
        os.getenv("FUMITSUGI_NATIVE_GUIDE_ATOMIC") != "1"
        or os.getenv("FUMITSUGI_NATIVE_SPREADSHEETS") != "1"
        or not os.getenv("FUMITSUGI_TEST_PORT")
        or not os.getenv("WIKI_DB")
        or not os.getenv("WIKI_OBJECTS")
        or any(os.getenv(key) for key in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"))
    ):
        raise ValueError("表保存の合成中断試験は隔離SQLiteと合成オブジェクトに限ります。")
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

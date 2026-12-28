"""非同期処理と移行。

入出力：キューのイベントまたは移行要求を受け取り、処理結果を返す。
副作用：処理済みの送信待ちレコードを削除し、移行時にはデータベースを初期化する。
"""

import os

from packages.agent.src.embeddings import model_used, vectors
from packages.backend.src import native_evidence
from packages.backend.src.errors import require
from packages.backend.src.event_log import Failure, Operation, emit, scope
from packages.database.src.objects import Objects
from packages.database.src.store import transaction


def process(key):
    with transaction(write=True) as db:
        job = db.get("outbox", key)
        if not job:
            return
        doc = db.get("doc", job["document"])
        if doc and doc["published"] == key:
            rev = db.get("rev", key)
            require(native_evidence.fixed_publication(doc, rev), 409, "索引対象の公開版を再取得してください。")
            body, book = native_evidence.book_for(Objects(), rev)
            sections = native_evidence.public_text(body["sections"])
            native_source = {}
            if rev.get("spreadsheet_digest"):
                native_source = {
                    "native_source": rev.get("native_derivation"),
                    "native_projection": native_evidence.index_receipt(list(native_evidence.projections(book))),
                }
            embeddings = vectors([s["heading"] + " " + s["text"] for s in sections], "検索文書: ")
            db.put(
                "index",
                {
                    "id": key,
                    "sections": sections,
                    "model_embeddings": embeddings,
                    "encoder": model_used.get(),
                    **native_source,
                },
            )
            db.put("notice", {"id": key, "document": doc["id"]})
        db.remove("outbox", key)


def consume(event, context):
    failed = []
    for record in event["Records"]:
        trace = record.get("messageAttributes", {}).get("trace", {}).get("stringValue")
        with scope(context, trace=trace):
            try:
                process(record["body"])
            except Exception:
                emit(Operation.INDEX, 500, Failure.ASYNC)
                failed.append({"itemIdentifier": record["messageId"]})
            else:
                emit(Operation.INDEX, 200)
    return {"batchItemFailures": failed}


def migrate(event, context):
    import re

    from packages.database.src.store import SCHEMA, connect

    role = os.environ["APP_ROLE"]
    roles = [role, *([os.environ["CLEANUP_ROLE"]] if os.environ.get("CLEANUP_ROLE") else [])]
    if not all(re.fullmatch(r"arn:[a-z-]+:iam::[0-9]{12}:role/[A-Za-z0-9/+=,.@_-]+", arn) for arn in roles):
        raise ValueError("IAMロールARNが不正です。")
    with connect(admin=True) as conn:
        conn.autocommit = True
        conn.execute(SCHEMA)
        if not conn.execute("SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'").fetchone():
            conn.execute("CREATE ROLE fumitsugi_app WITH LOGIN")
        for role in roles:
            conn.execute(f"AWS IAM GRANT fumitsugi_app TO '{role}'")
        conn.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app")
    return {"migrated": True}

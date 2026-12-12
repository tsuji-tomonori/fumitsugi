"""確定した公開版だけを索引キューへ送る。"""

import os
import time

from packages.backend.src.event_log import Failure, Operation, emit
from packages.database.src.store import transaction


def dispatch(jobs):
    if not (url := os.environ.get("QUEUE_URL")):
        return
    import boto3
    from botocore.config import Config

    for job in jobs:
        try:
            client = boto3.client(
                "sqs", config=Config(connect_timeout=1, read_timeout=2, retries={"total_max_attempts": 1})
            )
            client.send_message(
                QueueUrl=url,
                DelaySeconds=60,
                MessageBody=job["id"],
                MessageAttributes={"trace": {"DataType": "String", "StringValue": job["trace"]}},
            )
        except Exception:
            emit(Operation.PUBLICATION, 503, Failure.ASYNC)


def recover():
    if not os.environ.get("QUEUE_URL"):
        return
    try:
        now = int(time.time())
        with transaction(write=True) as db:
            jobs = [j for j in db.rows("outbox") if j.get("retry_at", 0) <= now]
            if not jobs:
                return
            job = min(jobs, key=lambda j: (j.get("retry_at", 0), j["id"]))
            db.put("outbox", {**job, "retry_at": now + 300})
        dispatch([job])
    except Exception:
        emit(Operation.PUBLICATION, 503, Failure.ASYNC)


def unreferenced(db, revisions):
    """保存を終えた候補のうち、現時点でDB参照がないものを報告する。削除には使わない。"""
    candidates = set(revisions)
    for kind in ("rev", "index", "outbox", "notice"):
        candidates.difference_update(row["id"] for row in db.rows(kind))
    for doc in db.rows("doc"):
        candidates.difference_update(doc.get(key) for key in ("draft", "published", "latest"))
    return candidates

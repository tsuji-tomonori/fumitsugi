"""本人・組織の監査を現在の権限で投影し、問い合わせには要求IDだけを引き渡す。"""

import hashlib
import hmac
import os
from uuid import uuid4

from packages.backend.src.errors import now, require


def organizational(wiki, doc):
    return bool((wiki.admin or wiki.auditor) and any(wiki.member(group) for group in wiki.scopes(doc)))


def history(wiki, scope, trace=None):
    if scope == "organization":
        require(wiki.admin or wiki.auditor)
    result = []
    for event in wiki.db.rows("audit"):
        if trace and event.get("trace") != trace:
            continue
        if scope == "self":
            if event["actor"] != wiki.me:
                continue
        else:
            doc = wiki.db.get("doc", event["document"])
            if not doc or not organizational(wiki, doc):
                continue
        result.append({"time": event["time"], "kind": event["kind"], "trace": event.get("trace")})
    if trace:
        require(bool(result), 404, "履歴が見つかりません。")
    return sorted(result, key=lambda r: (r["time"], r["kind"]), reverse=True)


def answer_proof(subject, trace):
    message = ("answer-inquiry\0" + subject + "\0" + trace).encode()
    return hmac.digest(os.environ["ORIGIN_SECRET"].encode(), message, "sha256").hex()


def answer_receipt(wiki):
    trace = str(uuid4())
    return {"request_id": trace, "inquiry_proof": answer_proof(wiki.me, trace)}


def inquire(wiki, trace, scope, proof=None):
    if proof is not None:
        require(
            scope == "self" and proof.isascii() and hmac.compare_digest(answer_proof(wiki.me, trace), proof),
            404,
            "履歴が見つかりません。",
        )
    else:
        history(wiki, scope, trace)
    key = hashlib.sha256((wiki.me + "\0" + trace).encode()).hexdigest()
    existing = wiki.db.get("inquiry", key)
    if existing:
        return existing
    saved = wiki.db.put(
        "inquiry", {"id": key, "reporter": wiki.me, "trace": trace, "time": now(), "status": "受付"}
    )
    wiki.db.put(
        "inquiry-audit", {"id": key, "actor": wiki.me, "trace": trace, "time": saved["time"], "operation": "受付"}
    )
    return saved


def inbox(wiki):
    require(wiki.admin)
    return sorted(wiki.db.rows("inquiry"), key=lambda r: (r["time"], r["id"]), reverse=True)

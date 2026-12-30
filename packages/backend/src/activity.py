"""本人・組織の監査を現在の権限で投影し、問い合わせには要求IDだけを引き渡す。"""

import hashlib
import hmac
import os
from datetime import date, datetime, timedelta, timezone
from uuid import uuid4

from packages.backend.src.errors import now, require
from packages.backend.src.governance import BUILTINS


def organizational(wiki, doc):
    return bool((wiki.admin or wiki.auditor) and any(wiki.member(group) for group in wiki.scopes(doc)))


def audit_documents(wiki, events=None):
    if events is None:
        documents = wiki.db.rows("doc")
    else:
        keys = sorted({row["document"] for row in events})
        wiki.db.prefetch("doc", keys)
        documents = []
        for key in keys:
            if doc := wiki.db.get("doc", key):
                documents.append(doc)
    return {doc["id"] for doc in documents if doc and organizational(wiki, doc)}


def history(wiki, scope, trace=None):
    if scope == "organization":
        require(wiki.admin or wiki.auditor)
    events = list(wiki.db.indexed_audit(trace)) if trace else wiki.db.rows("audit")
    allowed = audit_documents(wiki, events if trace else None) if scope == "organization" else set()
    result = [
        event
        for event in events
        if (event["actor"] == wiki.me if scope == "self" else event["document"] in allowed)
    ]
    if trace:
        require(bool(result), 404, "履歴が見つかりません。")
    return [
        {"time": event["time"], "kind": event["kind"], "trace": event.get("trace")}
        for event in sorted(
            result, key=lambda row: (datetime.fromisoformat(row["time"]), row["kind"], row["id"]), reverse=True
        )
    ]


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
        return summary(existing)
    saved = wiki.db.put(
        "inquiry", {"id": key, "reporter": wiki.me, "trace": trace, "time": now(), "status": "受付"}
    )
    wiki.db.put(
        "inquiry-audit", {"id": key, "actor": wiki.me, "trace": trace, "time": saved["time"], "operation": "受付"}
    )
    return saved


def inbox(wiki):
    require(wiki.admin)
    return sorted((summary(r) for r in wiki.db.rows("inquiry")), key=lambda r: (r["time"], r["id"]), reverse=True)


def summary(row):
    return {name: row[name] for name in ("id", "reporter", "time", "trace", "status")}


def presentation(wiki, row):
    own = row["reporter"] == wiki.me
    assigned = wiki.admin and row.get("assignee") == wiki.me
    actions = []
    if own and row["status"] == "回答済み":
        actions = ["確認"]
    if wiki.admin and not own and row["status"] in ("受付", "対応中"):
        actions = ["引受"] if not row.get("assignee") else ["回答"] if assigned else ["引継"]
    private = own or assigned
    return {
        **row,
        "generation": row.get("generation", 0),
        "assignee": row.get("assignee"),
        "answer": row.get("answer") if private else None,
        "history": row.get("history", []) if private else [],
        "actions": actions,
    }


def threads(wiki):
    rows = [presentation(wiki, r) for r in wiki.db.rows("inquiry") if wiki.admin or r["reporter"] == wiki.me]
    return sorted(rows, key=lambda row: (row["time"], row["id"]), reverse=True)


def transition(wiki, key, command):
    row = wiki.row("inquiry", key)
    require(wiki.admin or row["reporter"] == wiki.me, 404, "受付がありません。")
    current = presentation(wiki, row)
    require(command.expected == current["generation"], 409, "別の操作が確定しました。一覧を更新してください。")
    require(command.action in current["actions"])
    generation = command.expected + 1
    if command.action in ("引受", "引継"):
        row.update(assignee=wiki.me, status="対応中")
    elif command.action == "回答":
        row.update(answer=command.answer, status="回答済み")
        wiki.db.put("inquiry-notice", {"id": key, "recipient": row["reporter"], "time": now()})
    else:
        row["status"] = "完了"
    event = {"actor": wiki.me, "operation": command.action, "time": now()}
    history = row.get("history", [{"actor": row["reporter"], "operation": "受付", "time": row["time"]}])
    row.update(history=[*history, event], generation=generation)
    wiki.db.put("inquiry-audit", {"id": f"{key}/{generation}", "trace": row["trace"], **event})
    return presentation(wiki, wiki.db.put("inquiry", row))


def personal_key(wiki, key):
    return hashlib.sha256((wiki.me + "\0" + key).encode()).hexdigest()


def shelf(wiki, kind):
    if kind == "お気に入り":
        keys = {r["document"]: r["time"] for r in wiki.db.rows("favorite") if r["owner"] == wiki.me}
    else:
        keys = {}
        for item in wiki.db.rows("audit"):
            if item["actor"] == wiki.me and item["kind"] == "閲覧":
                key = item["document"]
                keys[key] = max(item["time"], keys.get(key, ""))
        for hidden in wiki.db.rows("hidden-view"):
            if hidden["owner"] == wiki.me and hidden["time"] >= keys.get(hidden["document"], ""):
                keys.pop(hidden["document"], None)
    return sorted(
        (r for r in wiki.listing() if r["id"] in keys and not r["requires_request"]),
        key=lambda r: (keys[r["id"]], r["id"]),
        reverse=True,
    )


def bookmark(wiki, key, command):
    doc, rev = wiki.readable_revision(key, False)
    require(command.revision == rev["id"], 409, "公開版が変わりました。")
    wiki.fence(doc)
    wiki.db.put("doc", doc)
    identifier = personal_key(wiki, key)
    kind = "hidden-view" if command.action == "履歴から削除" else "favorite"
    old = wiki.db.get(kind, identifier)
    if command.action == "解除":
        if old:
            wiki.db.remove(kind, identifier)
    elif kind == "hidden-view" or not old:
        wiki.db.put(kind, {"id": identifier, "owner": wiki.me, "document": key, "time": now()})
    return {"favorite": bool(wiki.db.get("favorite", identifier))}


def metrics(wiki, key, detail=False, *, start: date | None = None, end: date | None = None, by_group=False):
    doc = wiki.row("doc", key)
    require(organizational(wiki, doc) if detail else organizational(wiki, doc) or wiki.me == doc["owner"])
    rows = wiki.db.document_audit(key)
    require(not (start and end and start > end), 422, "開始日は終了日以前にしてください。")
    if start or end:
        local = timezone(timedelta(hours=9))

        def in_period(row):
            day = datetime.fromisoformat(row["time"]).astimezone(local).date()
            return (start is None or start <= day) and (end is None or day <= end)

        rows = [r for r in rows if in_period(r)]
    if detail:
        return sorted(rows, key=lambda r: (r["time"], r["id"]), reverse=True)
    rows = list(rows)
    views = [r for r in rows if r["kind"] == "閲覧"]
    result = {
        "views": len(views),
        "readers": len({r["actor"] for r in views}),
        "citations": sum(r["kind"] == "回答参照" for r in rows),
    }
    if by_group:
        counts: dict[str, int] = {}
        for row in views:
            actor = row["actor"]
            counts[actor] = counts.get(actor, 0) + 1
        by_department = []
        for group in wiki.groups():
            if group["kind"] in BUILTINS and "members" in group:
                readers = counts.keys() & set(group["members"] + group["leaders"])
                by_department.append(
                    {
                        "name": group["name"],
                        "kind": group["kind"],
                        "readers": len(readers),
                        "views": sum(counts[r] for r in readers),
                    }
                )
        return result | {"by_group": by_department}
    return result

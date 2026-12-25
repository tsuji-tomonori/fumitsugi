"""集計と監査出力を閲覧時の権限と日本時間の日付で絞り込む。"""

import hashlib
import json
from datetime import datetime, timedelta, timezone

from packages.backend.src.activity import audit_documents, organizational
from packages.backend.src.errors import now, require
from packages.backend.src.wiki import Wiki
from packages.database.src.store import uid


def during(row, start, end):
    day = datetime.fromisoformat(row["time"]).astimezone(timezone(timedelta(hours=9))).date()
    return (not start or start <= day) and (not end or day <= end)


def report(w, start, end):
    require(not (start and end and start > end), 422, "期間を確認してください。")
    documents = {
        d["id"]: d
        for d in w.db.rows("doc")
        if d["published"] and w.visible(d) and (d["owner"] == w.me or organizational(w, d))
    }
    actors = {
        person
        for group in w.db.rows("group")
        if group["kind"] in ("プロジェクト", "部署")
        for person in group["members"] + group["leaders"]
    }
    actors.update(r["id"] for r in w.db.rows("profile") if not r.get("disabled"))
    from packages.backend.src.organization_changes import administrators

    actors.difference_update(administrators(w.db).get("disabled", []))
    totals = {}
    candidates = {p: Wiki(w.db, w.objects, p) for p in actors}
    w.db.prefetch("rev", (d["published"] for d in documents.values()))
    for key, d in documents.items():
        if w.requires_access(d):
            w.db.prefetch("access", (person.access_id(d) for person in candidates.values()))
        eligible = {p for p, person in candidates.items() if person.visible(d)}
        totals[key] = (
            eligible,
            set(),
            dict(
                document=key,
                title=w.publication_record(d)["title"],
                audience=len(eligible),
                views=0,
                citations=0,
                arrivals=0,
            ),
        )
    for row in w.db.rows("audit"):
        if row["document"] not in totals or not during(row, start, end):
            continue
        eligible, readers, counts = totals[row["document"]]
        if row["actor"] not in eligible:
            continue
        if row["kind"] == "閲覧":
            readers.add(row["actor"])
            counts["views"] += 1
            counts["arrivals"] += int(row.get("source") == "検索")
        elif row["kind"] == "回答参照":
            counts["citations"] += 1
    return [counts | dict(readers=len(readers)) for _, readers, counts in totals.values()]


def audit_decision_key(row):
    if row["kind"] not in ("承認", "差戻し", "閲覧承認", "閲覧差戻し"):
        return None
    if row.get("decision_key"):
        return row["decision_key"]
    if row["kind"] == "差戻し" and row.get("revision"):
        return "publication/" + row["revision"]
    return None


def audit_decision(row, decision):
    if not decision or decision["actor"] != row["actor"] or decision["id"] != audit_decision_key(row):
        return None
    if row["kind"] in ("閲覧承認", "閲覧差戻し") and decision["author"] != row.get("applicant"):
        return None
    if "event" not in decision:
        if row["kind"] in ("承認", "閲覧承認"):
            return None
        if row["kind"] == "差戻し" and (
            not row.get("revision") or decision["id"] != "publication/" + row["revision"]
        ):
            return None
    if "event" in decision and (
        decision["event"] != row["id"]
        or decision.get("document") != row["document"]
        or decision.get("revision") != row.get("revision")
        or decision.get("result") != row["kind"]
    ):
        return None
    recorded = decision.get("reason_recorded", decision.get("reason") not in (None, "", "理由の記入なし"))
    return {
        "id": decision["id"],
        "actor": decision["actor"],
        "time": decision["time"],
        "result": row["kind"],
        "reason_recorded": recorded,
    }


def audit_rows(w, start, end, trace, document, operation, as_of=None):
    require(w.auditor or w.admin)
    require(not (start and end and start > end), 422, "期間を確認してください。")
    if document:
        target = w.db.get("doc", document)
        docs = {document} if target and organizational(w, target) else set()
        events = (w.db.indexed_audit(str(trace)) if trace else w.db.document_audit(document)) if docs else ()
    elif trace:
        events = list(w.db.indexed_audit(str(trace)))
        docs = audit_documents(w, events)
    else:
        docs = audit_documents(w)
        events = w.db.rows("audit")
    selected = [
        row
        for row in events
        if row["document"] in docs
        and during(row, start, end)
        and (not trace or row.get("trace") == str(trace))
        and (not operation or row["kind"] == operation)
        and (not as_of or datetime.fromisoformat(row["time"]) < as_of)
    ]
    w.db.prefetch("decision", (audit_decision_key(row) for row in selected))
    output = []
    for row in selected:
        value = {k: row.get(k) for k in ("id", "trace", "time", "actor", "document", "revision", "kind")}
        decision_key = audit_decision_key(row)
        if decision_key:
            if decision := audit_decision(row, w.db.get("decision", decision_key)):
                value["reason_recorded"] = decision["reason_recorded"]
                value["decision"] = decision
        elif row["kind"] in ("承認", "閲覧承認") and row.get("reason_recorded") is False:
            value["reason_recorded"] = False
        output.append(value)
    return sorted(output, key=lambda r: (datetime.fromisoformat(r["time"]), r["id"]), reverse=True)


def audit_snapshot(w, start, end, trace, document, operation, as_of, snapshot):
    require(as_of is None or as_of.tzinfo is not None, 422, "検索時点にタイムゾーンを指定してください。")
    require(not snapshot or as_of is not None, 422, "検索時点を指定してください。")
    observed = as_of or datetime.fromisoformat(now())
    require(observed <= datetime.fromisoformat(now()), 422, "未来の検索時点は指定できません。")
    output = audit_rows(w, start, end, trace, document, operation, observed)
    fingerprint = hashlib.sha256(
        json.dumps(
            [w.me, str(start), str(end), str(trace), document, operation, observed.isoformat(), output],
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode()
    ).hexdigest()
    require(
        not snapshot or snapshot == fingerprint, 409, "監査範囲または記録が変わりました。検索し直してください。"
    )
    return output, observed, fingerprint


def audit_page(w, start, end, trace, document, operation, as_of, snapshot, page, limit):
    require(page == 1 or bool(snapshot), 422, "検索時点を指定してください。")
    output, observed, fingerprint = audit_snapshot(w, start, end, trace, document, operation, as_of, snapshot)
    pages = max(1, (len(output) + limit - 1) // limit)
    require(page <= pages, 422, "存在するページを指定してください。")
    return {
        "rows": output[(page - 1) * limit : page * limit],
        "total": len(output),
        "page": page,
        "pages": pages,
        "as_of": observed.isoformat(),
        "snapshot": fingerprint,
    }


def export(w, start, end, trace, document, operation, as_of=None, snapshot=None):
    from uuid import uuid4

    from packages.backend.src.event_log import active

    output, observed, fingerprint = audit_snapshot(w, start, end, trace, document, operation, as_of, snapshot)
    context = active.get()
    w.db.put(
        "audit-export",
        dict(
            id=uid(),
            time=now(),
            actor=w.me,
            trace=str(context.trace if context else uuid4()),
            count=len(output),
            as_of=observed.isoformat(),
            snapshot=fingerprint,
        ),
    )
    return output

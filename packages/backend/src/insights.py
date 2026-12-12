"""集計と監査出力を閲覧時の権限と日本時間の日付で絞り込む。"""

from datetime import datetime, timedelta, timezone

from packages.backend.src.activity import organizational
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
                title=w.row("rev", d["published"])["title"],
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


def export(w, start, end, trace, document, operation):
    require(w.auditor or w.admin)
    require(not (start and end and start > end), 422, "期間を確認してください。")
    docs = {d["id"]: d for d in w.db.rows("doc") if (not document or d["id"] == document) and organizational(w, d)}
    events = w.db.document_audit(document) if document and document in docs else w.db.rows("audit")
    output = []
    for row in events:
        if (
            row["document"] not in docs
            or not during(row, start, end)
            or (trace and row.get("trace") != str(trace))
            or (operation and row["kind"] != operation)
        ):
            continue
        value = {k: row.get(k) for k in ("id", "trace", "time", "actor", "document", "revision", "kind")}
        if row["kind"] == "差戻し" and row["revision"]:
            decision = w.db.get("decision", "publication/" + row["revision"])
            value["reason_recorded"] = bool(decision and decision.get("reason"))
        output.append(value)
    w.db.put("audit-export", dict(id=uid(), time=now(), actor=w.me, count=len(output)))
    return sorted(output, key=lambda r: (r["time"], r["id"]), reverse=True)

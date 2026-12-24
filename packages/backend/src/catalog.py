"""現在の閲覧範囲で一覧の総件数と指定ページを返す。"""

from packages.backend.src.activity import organizational


def spaces_for(group_id, groups):
    seen = set()
    while group_id in groups and group_id not in seen:
        seen.add(group_id)
        yield group_id
        group_id = groups[group_id].get("parent")


def page(wiki, number, metadata, space, references):
    displayed = wiki.groups()
    organizations = {g["id"]: g for g in displayed if g["kind"] in ("部署", "プロジェクト")}
    labels = {g["id"]: g["name"] for g in displayed}
    can_work = any(g["kind"] == "プロジェクト" and g["is_member"] for g in displayed)
    can_metrics = wiki.auditor
    active_spaces = set()
    selected, last_page = [], []
    total = 0
    permits = []
    reference_ids = set(references)
    after = ""
    while docs := wiki.db.window("doc", after, 100):
        after = docs[-1]["id"]
        docs = [doc for doc in docs if wiki.audience(doc)]
        if not can_work:
            drafts = [doc for doc in docs if doc["draft"]]
            wiki.db.prefetch("rev", (doc.get("latest") or doc["draft"] for doc in drafts))
            can_work = any(wiki.work_revision(doc) is not None for doc in drafts)
        public = [doc for doc in docs if doc["published"] and not doc.get("paused")]
        filtered = []
        for doc in public:
            scopes = set(spaces_for(doc["project"], organizations))
            active_spaces.update(scopes)
            can_metrics = can_metrics or wiki.me == doc["owner"] or organizational(wiki, doc)
            if doc["id"] in reference_ids and wiki.visible(doc):
                rev = wiki.row("rev", doc["published"])
                permits.append(
                    {
                        "id": doc["id"],
                        "revision": doc["published"],
                        "project": doc["project"] if doc["project"] in labels else None,
                        "metadata": [key for key in rev.get("metadata", []) if key in labels],
                    }
                )
            if number and (not space or space in scopes):
                filtered.append(doc)
        if metadata:
            wiki.db.prefetch("rev", (doc["published"] for doc in filtered))
            wiki.db.prefetch("access", (wiki.access_id(doc) for doc in filtered if wiki.requires_access(doc)))
            filtered = [
                doc
                for doc in filtered
                if wiki.visible(doc)
                and metadata in labels
                and metadata in wiki.row("rev", doc["published"]).get("metadata", [])
            ]
        for doc in filtered:
            if total % 10 == 0:
                last_page = []
            last_page.append(doc)
            if (number - 1) * 10 <= total < number * 10:
                selected.append(doc)
            total += 1
    actual = min(number, max(1, (total + 9) // 10)) if number else 0
    # Only the selected ten records need the full summary and revision payload in the usual unfiltered case.
    rows = wiki.listing(source=last_page if actual < number else selected, labels=labels) if number else []
    return dict(
        number=actual,
        total=total,
        rows=rows,
        spaces=sorted(active_spaces),
        work=can_work,
        metrics=can_metrics,
        permitted=permits,
    )

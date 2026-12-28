"""現在の閲覧範囲で一覧の総件数と指定ページを返す。"""

from packages.backend.src.activity import organizational
from packages.backend.src.errors import require
from packages.backend.src.native_evidence import fixed_publication


def stable_read(wiki, fetch):
    result = fetch()
    if wiki.refresh is None:
        return result
    observed = wiki.db.read_stamp()
    wiki.refresh()
    if wiki.db.same_read_stamp(observed):
        return result
    # 取消が確定した最新snapshotで件数・ページ・紐付けを再構成する。無制限に繰り返さない。
    result = fetch()
    observed = wiki.db.read_stamp()
    wiki.refresh()
    require(wiki.db.same_read_stamp(observed), 409, "一覧の内容が変わりました。再取得してください。")
    return result


def spaces_for(group_id, groups):
    seen = set()
    while group_id in groups and group_id not in seen:
        seen.add(group_id)
        yield group_id
        group_id = groups[group_id].get("parent")


def full_documents(wiki, documents):
    wiki.db.prefetch("doc", (doc["id"] for doc in documents))
    result = []
    for doc in documents:
        current = wiki.db.get("doc", doc["id"])
        require(
            current is not None and all(current.get(key) == value for key, value in doc.items()),
            409,
            "一覧の内容が変わりました。再取得してください。",
        )
        result.append(current)
    return result


def metadata_candidates(wiki, docs, tag):
    if any(not isinstance(doc["published"], str) for doc in docs):
        return docs  # 旧原本の型異常はSQLの型変換で別の版に結び付けない。
    revisions = wiki.db.catalog_metadata("rev", (doc["published"] for doc in docs), tag)
    # 正常な公開版で分類不一致の場合だけ除外する。欠落・破損は従来の正本照合で拒否する。
    return [
        doc
        for doc in docs
        if (row := revisions.get(doc["published"])) is None or row["candidate"] or not fixed_publication(doc, row)
    ]


def window_page(wiki, number, metadata, space, references, *, view="public", projection=True):
    displayed = wiki.groups()
    organizations = {g["id"]: g for g in displayed if g["kind"] in ("部署", "プロジェクト")}
    labels = {g["id"]: g["name"] for g in displayed}
    memberships = sorted(g["id"] for g in displayed if g["is_member"])
    can_work = any(g["kind"] == "プロジェクト" and g["is_member"] for g in displayed)
    can_metrics = wiki.auditor
    active_spaces = set()
    selected, last_page = [], []
    pending, others = [], []
    total = 0
    permits = []
    reference_ids = set(references)
    after = ""
    summary = projection and view != "workspace" and not metadata
    while docs := wiki.db.window("doc", after, 100, memberships=memberships, summary=summary):
        after = docs[-1]["id"]
        docs = [doc for doc in docs if wiki.audience(doc)]
        if not can_work:
            drafts = [doc for doc in docs if doc["draft"]]
            if summary and drafts:
                drafts = full_documents(wiki, drafts)
            wiki.db.prefetch("rev", (doc.get("latest") or doc["draft"] for doc in drafts))
            can_work = any(wiki.work_revision(doc) is not None for doc in drafts)
        public = [doc for doc in docs if doc["published"] and not doc.get("paused")]
        filtered = []
        for doc in public:
            scopes = set(spaces_for(doc["project"], organizations))
            active_spaces.update(scopes)
            can_metrics = can_metrics or wiki.me == doc["owner"] or organizational(wiki, doc)
            if doc["id"] in reference_ids:
                current = full_documents(wiki, [doc])[0] if summary else doc
                if wiki.visible(current):
                    rev = wiki.publication_record(current)
                    permits.append(
                        {
                            "id": doc["id"],
                            "revision": doc["published"],
                            "project": doc["project"] if doc["project"] in labels else None,
                            "metadata": [key for key in rev.get("metadata", []) if key in labels],
                        }
                    )
            if number and view != "workspace" and (not space or space in scopes):
                if view != "metrics" or wiki.me == doc["owner"] or organizational(wiki, doc):
                    filtered.append(doc)
        if number and view == "workspace":
            scoped = [doc for doc in docs if not space or space in spaces_for(doc["project"], organizations)]
            for row in wiki.listing(workspace=True, metadata=metadata, source=scoped, labels=labels):
                target = pending if (row.get("progress") or {}).get("can_vote") else others
                target.append(row)
        if metadata:
            candidates = (
                metadata_candidates(wiki, filtered, metadata) if projection and view != "workspace" else filtered
            )
            candidate_ids = {doc["id"] for doc in candidates}
            wiki.db.prefetch("rev", (doc["published"] for doc in candidates))
            wiki.db.prefetch("access", (wiki.access_id(doc) for doc in filtered if wiki.requires_access(doc)))
            filtered = [
                doc
                for doc in filtered
                if wiki.visible(doc)
                and metadata in labels
                and doc["id"] in candidate_ids
                and metadata in wiki.publication_record(doc).get("metadata", [])
            ]
        for doc in filtered:
            if total % 10 == 0:
                last_page = []
            last_page.append(doc)
            if (number - 1) * 10 <= total < number * 10:
                selected.append(doc)
            total += 1
    if view == "workspace":
        ordered = pending + others
        total = len(ordered)
    actual = min(number, max(1, (total + 9) // 10)) if number else 0
    if view == "workspace":
        rows = ordered[(actual - 1) * 10 : actual * 10] if actual else []
    else:
        # Only the selected ten records need the full summary and revision payload in the usual unfiltered case.
        documents = last_page if actual < number else selected
        if summary and documents:
            documents = full_documents(wiki, documents)
        rows = wiki.listing(source=documents, labels=labels) if number else []
    return dict(
        number=actual,
        total=total,
        rows=rows,
        spaces=sorted(active_spaces),
        work=can_work,
        metrics=can_metrics,
        permitted=permits,
        **({"pending_total": len(pending)} if view == "workspace" else {}),
    )


def allowed_projects(wiki, groups):
    by_id = {group["id"]: group for group in groups}
    for group in groups:
        seen = set()
        current = group
        while current:
            require(
                current["id"] not in seen
                and isinstance(current["viewers"], list)
                and all(key in by_id for key in current["viewers"]),
                409,
                "一覧の所属設定が不正です。",
            )
            seen.add(current["id"])
            parent = current["parent"]
            require(not parent or parent in by_id, 409, "一覧の所属設定が不正です。")
            current = by_id[parent] if parent else None
    return {group["id"] for group in groups if wiki.audience({"project": group["id"], "viewers": []})}


def aggregate_page(wiki, number, space, references, view):
    groups = wiki.db.rows("group")
    allowed = allowed_projects(wiki, groups)
    displayed = wiki.groups(groups)
    organizations = {g["id"]: g for g in displayed if g["kind"] in ("部署", "プロジェクト")}
    labels = {g["id"]: g["name"] for g in displayed}
    memberships = sorted(g["id"] for g in displayed if g["is_member"])
    known = {g["id"] for g in groups}
    counts = wiki.db.catalog_counts("doc", wiki.me, sorted(known), memberships)
    if any(project not in known or invalid for project, _, _, _, invalid in counts):
        wiki.db.catalog_discard()
        return None
    can_work = any(g["kind"] == "プロジェクト" and g["is_member"] for g in displayed)
    if not can_work and any(drafts and project in allowed for project, _, _, drafts, _ in counts):
        # 独立した現行の審査・委任判定を利用する。未確認の権限規則を集約SQLで代用しない。
        wiki.db.catalog_discard()
        return None

    active_spaces = set()
    eligible, managed = [], []
    total = 0
    can_metrics = wiki.auditor
    for project, count, own, _, _ in counts:
        if project not in allowed or not count:
            continue
        scopes = set(spaces_for(project, organizations))
        active_spaces.update(scopes)
        organizational_access = organizational(wiki, {"project": project})
        can_metrics = can_metrics or bool(own) or organizational_access
        if number and (not space or space in scopes):
            eligible.append(project)
            if view == "public" or organizational_access:
                managed.append(project)
                total += count
            else:
                total += own
    actual = min(number, max(1, (total + 9) // 10)) if number else 0
    rows = []
    if number and total:
        offset = (actual - 1) * 10
        size = min(10, total - offset)
        tail_offset = total - offset - size
        reverse = tail_offset < offset
        keys = wiki.db.catalog_keys(
            "doc",
            sorted(eligible),
            wiki.me,
            sorted(managed),
            memberships,
            size,
            tail_offset if reverse else offset,
            reverse,
        )
        require(len(keys) == size, 409, "一覧の内容が変わりました。再取得してください。")
        docs = full_documents(wiki, [{"id": key} for key, _ in keys])
        require(
            all(
                doc["project"] in eligible
                and wiki.audience(doc)
                and doc["published"]
                and not doc.get("paused")
                and (doc["project"] in managed or doc["owner"] == wiki.me)
                for doc in docs
            ),
            409,
            "一覧の内容が変わりました。再取得してください。",
        )
        rows = wiki.listing(source=docs, labels=labels)
        require(len(rows) == len(keys), 409, "一覧の内容が変わりました。再取得してください。")

    permits = []
    if references:
        keys = wiki.db.catalog_reference_keys("doc", sorted(set(references)), sorted(allowed), memberships)
        for doc in full_documents(wiki, [{"id": key} for key, _ in keys]):
            if doc["published"] and not doc.get("paused") and wiki.visible(doc):
                rev = wiki.publication_record(doc)
                permits.append(
                    {
                        "id": doc["id"],
                        "revision": doc["published"],
                        "project": doc["project"] if doc["project"] in labels else None,
                        "metadata": [key for key in rev.get("metadata", []) if key in labels],
                    }
                )
    return dict(
        number=actual,
        total=total,
        rows=rows,
        spaces=sorted(active_spaces),
        work=can_work,
        metrics=can_metrics,
        permitted=permits,
    )


def page(wiki, number, metadata, space, references, *, view="public"):
    if view != "workspace" and not metadata:
        result = aggregate_page(wiki, number, space, references, view)
        if result is not None:
            return result
    return window_page(wiki, number, metadata, space, references, view=view)

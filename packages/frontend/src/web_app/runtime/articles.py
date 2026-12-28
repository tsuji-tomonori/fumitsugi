"""実効権限に対応する操作・記事の選択。

入出力：画面の許可集合、操作手順と検索語から記事と関連手順を選ぶ。
副作用：なし。
"""

START = {
    "閲覧する人": ("search", "question", "access-pending"),
    "執筆する人": ("title", "preview", "100-publish-confirm"),
    "承認する人": ("approval", "access-vote"),
    "監査担当": ("100-activity-org", "100-audit-snapshot", "100-audit-export"),
    "管理者": ("group", "metadata", "org-transfer"),
}


def screen_names(sections: object) -> tuple[str, ...]:
    if not isinstance(sections, dict) or not all(isinstance(pages, list) for pages in sections.values()):
        raise ValueError("メニューの区分が不正です。")
    names = tuple(page for pages in sections.values() for page in pages)
    if not all(isinstance(page, str) and page for page in names) or len(names) != len(set(names)):
        raise ValueError("メニューの画面名が不正です。")
    return names


def allowed_guides(guides, me, screens):
    visible = {}
    for role, steps in guides.items():
        if role == "管理者" and not me["admin"]:
            continue
        if role == "監査担当" and not (me["auditor"] or me["admin"]):
            continue
        if role == "執筆する人" and "編集・承認" not in screens:
            continue
        if rows := [(page, key, text) for page, key, text in steps if page in screens]:
            visible[role] = rows
    return visible


def articles(catalog, visible):
    by_key = {key: (role, page, text) for role, steps in visible.items() for page, key, text in steps}
    rows = {}
    for cid, item in catalog["articles"].items():
        steps = []
        for key, titles in item["steps"].items():
            if key not in by_key:
                continue
            role, page, text = by_key[key]
            operation = " ".join(" ".join(row) for row in catalog["procedures"].get(key, ()))
            steps.append(
                dict(key=key, role=role, page=page, instruction=text, title="・".join(titles), operation=operation)
            )
        if steps:
            rows[cid] = dict(steps=steps, result=item["result"])
    return rows


def matches(rows, term):
    words = term.casefold().split()
    selected = []
    for cid, row in rows.items():
        text = " ".join([cid, row["result"], *(value for step in row["steps"] for value in step.values())])
        if all(word in text.casefold() for word in words):
            selected.append(cid)
    return selected


def related(rows, cid):
    screens = {(step["page"], step["role"]) for step in rows[cid]["steps"]}
    return [
        other
        for other, row in rows.items()
        if other != cid and any((step["page"], step["role"]) in screens for step in row["steps"])
    ][:3]


def quick_start(rows, visible):
    for role in visible:
        links = []
        for key in START[role]:
            for cid, row in rows.items():
                if title := next((s["title"] for s in row["steps"] if s["key"] == key), None):
                    links.append((cid, title))
                    break
        if links:
            yield role, links

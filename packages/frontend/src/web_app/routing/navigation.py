import re
from urllib.parse import parse_qs, urlencode

SECTIONS = {
    "文書を探す": {"文書": "documents", "質問": "questions", "操作ガイド": "guide"},
    "編集・公開": {"編集・承認": "workspace", "レビュー": "reviews"},
    "タスク": {"閲覧申請": "requests", "公開通知": "notices", "操作履歴": "activity-history"},
    "組織・管理": {"組織": "organization", "閲覧状況": "activity", "メタデータ・承認設定": "settings"},
}
PATHS = {page: slug for section in SECTIONS.values() for page, slug in section.items()}


def menu(me, projects, work, documents):
    allowed = {
        "編集・承認": bool(projects or work),
        "レビュー": bool(projects),
        "メタデータ・承認設定": me["admin"],
        "閲覧状況": me["auditor"] or any(row.get("can_view_metrics") for row in documents),
    }
    return {
        group: entries
        for group, screens in SECTIONS.items()
        if (entries := [page for page in screens if allowed.get(page, True)])
    }


def space_index(groups, documents):
    organizations = {g["id"]: g for g in groups if g["kind"] in ("部署", "プロジェクト")}
    spaces = {}
    for row in documents:
        visited = set()
        key = row.get("project")
        while key in organizations and key not in visited:
            visited.add(key)
            group = organizations[key]
            spaces.setdefault(key, (group["name"], set()))[1].add(row["id"])
            key = group.get("parent")
    return dict(sorted(spaces.items(), key=lambda item: (item[1][0], item[0])))


def catalog_support(identity):
    core = {"subject", "auditor", "admin"}
    optional = {"approval_graph_enabled", "native_spreadsheets"}
    valid_identity = (
        core <= set(identity)
        and isinstance(identity["subject"], str)
        and bool(identity["subject"])
        and isinstance(identity.get("display_name", ""), str)
        and isinstance(identity["auditor"], bool)
        and isinstance(identity["admin"], bool)
        and all(identity.get(key) is None or type(identity[key]) is bool for key in optional)
    )
    if valid_identity and identity.get("catalog_paging") is True:
        return True
    # 既知の旧版は capability の照会を無視して通常の本人情報を返す。
    # 拒否応答や未知の能力宣言を旧版の証拠にしない。
    if valid_identity and set(identity) <= core | optional | {"display_name"}:
        return False
    raise ValueError("文書一覧の互換性を確認できません。")


def legacy_catalog(me, groups, public, work, number, metadata, space, references):
    spaces = space_index(groups, public)
    members = spaces.get(space, ("", set()))[1]
    filtered = (
        [
            row
            for row in public
            if (not metadata or metadata in row.get("metadata", {})) and (not space or row["id"] in members)
        ]
        if number
        else []
    )
    actual, _, rows = document_page(filtered, number) if number else (0, 0, [])
    permitted = [
        row for row in public if row["id"] in references and row["revision"] and not row.get("requires_request")
    ]
    return dict(
        number=actual,
        total=len(filtered),
        rows=rows,
        spaces=list(spaces),
        work=bool(work),
        metrics=me["auditor"] or any(row.get("can_view_metrics") for row in public),
        permitted=permitted,
    )


def address(page, key="", **params):
    if page == "文書" and key and not params:
        return "#document/" + key
    path = "#/" + PATHS[page] + ("/" + key if key else "")
    query = urlencode({k: v for k, v in params.items() if v})
    return path + ("?" + query if query else "")


def decode(fragment):
    if not fragment:
        return "文書", "", {}
    path, _, query = fragment.partition("?")
    if path.startswith("#document/"):
        return "文書", path.removeprefix("#document/"), {}
    slug, _, key = path.removeprefix("#/").partition("/")
    page = next((page for page, route in PATHS.items() if slug == route), None)
    return page, key, {k: values[0] for k, values in parse_qs(query).items()}


def document_page(rows, requested):
    last = max(1, (len(rows) + 9) // 10)
    number = min(last, max(1, requested))
    return number, last, rows[(number - 1) * 10 : number * 10]


def access_detail_available(status):
    """取消済み・再申請が必要な閲覧承認には操作画面を出さない。"""
    return status not in ("取消済み", "再申請が必要")


def valid_detail(page, key, params):
    if page == "閲覧申請":
        return bool(re.fullmatch(r"[0-9a-f]{64}", key))
    if page not in ("文書", "編集・承認") or not re.fullmatch(r"[0-9a-f]{32}", key):
        return False
    if page == "文書" and ("revision" in params or "section" in params):
        return bool(
            re.fullmatch(r"[0-9a-f]{32}", params.get("revision", ""))
            and re.fullmatch(r"[1-9][0-9]{0,5}", str(params.get("section", "")))
        )
    return (
        "revision" not in params
        or page == "編集・承認"
        and bool(re.fullmatch(r"[0-9a-f]{32}", params["revision"]))
    )


def share_text(origin, title, page, key, **params):
    if not valid_detail(page, key, params):
        raise ValueError("共有先が不正です。")
    label = {"閲覧申請": "閲覧承認", "編集・承認": "公開承認"}.get(page)
    title = " ".join(title.split())
    subject = f"{label}：{title}" if label else title
    return subject + "\n" + origin.rstrip("/") + "/" + address(page, key, **params)


def board_page(threads, work, requests, selection, number, *, pending=False):
    cards = [("問い合わせ", {**item, "author": item["reporter"]}) for item in threads]
    cards.extend(("閲覧承認", row) for row in requests)
    cards.extend(
        ("公開承認", {**row, **row["progress"], "author": row["applicant"]})
        for row in work
        if row.get("progress") and row.get("applicant")
    )
    if pending:
        cards = [item for item in cards if item[1]["status"] == "承認待ち"]
    counts = {"すべて": len(cards)}
    for kind in ("問い合わせ", "閲覧承認", "公開承認"):
        counts[kind] = sum(tag == kind for tag, _ in cards)
    filtered = [item for item in cards if selection == "すべて" or item[0] == selection]
    current, last, page = document_page(filtered, number)
    return page, counts, current, last


def elapsed(stamp, observed):
    from datetime import datetime

    minutes = max(0, int((observed - datetime.fromisoformat(stamp)).total_seconds() // 60))
    days, minutes = divmod(minutes, 1440)
    hours, minutes = divmod(minutes, 60)
    return f"経過 {days}日 {hours}時間 {minutes}分"

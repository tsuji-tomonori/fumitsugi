import asyncio

from js import document, window
from puepy import Application, t
from session import request, store

app = Application()
state = {
    "page": "文書",
    "groups": [],
    "docs": [],
    "rules": [],
    "view": None,
    "result": None,
    "busy": False,
    "message": "",
    "error": False,
    "config": {},
    "me": {},
    "query": "",
}


def render():
    app.mount("#app")


def value(key):
    return str(document.getElementById(key).value).strip()


def selected(key):
    options = document.getElementById(key).selectedOptions
    return [str(options.item(i).value) for i in range(options.length)]


def words(key):
    return [line.strip() for line in value(key).splitlines() if line.strip()]


async def perform(fn, args):
    if state["busy"]:
        return
    state.update(busy=True, error=False, message="")
    status = document.getElementById("operation-status")
    if status:
        status.textContent = "処理中…"
        status.className = "notice"
    try:
        await fn(*args)
    except Exception as exc:
        state.update(error=True, message=str(exc))
        if status and store.getItem("access") and document.querySelector("nav") and fn != navigate:
            status.textContent = str(exc)
            status.className = "notice error"
            document.getElementById("dismiss-notice").hidden = False
            return
    finally:
        state["busy"] = False
    render()


def button(label, fn, *args, style="", element_id=None, validate=False):
    def click(event):
        event.preventDefault()
        if validate:
            container = event.currentTarget.parentElement
            for item in container.querySelectorAll("[required]"):
                if not item.reportValidity():
                    return
        asyncio.ensure_future(perform(fn, args))

    attrs = {"id": element_id} if element_id else {}
    t.button(label, type="button", classes=style, on_click=click, **attrs)


def input_label(key, label, required):
    with t.label(for_=key):
        t.span(label)
        if required:
            t.span(" *", classes="required", title="必須", aria_hidden="true")


def field(key, label, initial="", multiline=False, *, required=False):
    input_label(key, label, required)
    if multiline:
        t.textarea(initial, id=key, required=required)
    else:
        t.input(id=key, value=initial, required=required)


def choices(key, label, options, current=None, multi=False, optional=False, required=False):
    input_label(key, label, required)
    current = current if isinstance(current, list) else [current]
    with t.select(id=key, multiple=multi, required=required):
        if optional:
            t.option("指定なし", value="", selected=not any(current))
        for val, name in options:
            t.option(name, value=val, selected=val in current)


def route_input(key, title, steps):
    options = [
        ("admin", "管理者"),
        ("project_leader", "所有プロジェクトのリーダー"),
        ("department", "上位部署のリーダー"),
        ("provider", "所有プロジェクトのメンバー"),
        *((g["id"], g["name"] + "のリーダー") for g in state["groups"] if g["kind"] in ("部署", "プロジェクト")),
    ]
    if title == "閲覧承認順":
        options.extend(
            ("delegate/" + g["id"], g["name"] + "の所属者は部署リーダー、その他は所有プロジェクトのリーダー")
            for g in state["groups"]
            if g["kind"] == "部署"
        )
    choices(key + "-choice", title + "の担当", options)

    def append(event):
        target = document.getElementById(key)
        target.value = (str(target.value).strip() + "\n" + value(key + "-choice")).strip()

    t.button("担当を末尾に追加", type="button", on_click=append)
    field(key, title + "（上から順に1行1段。個人は person/利用者ID）", "\n".join(steps), True)


def progress_summary(item):
    if item is None:
        return "未執筆"
    if item["status"] == "承認待ち":
        for index, stage in enumerate(item["stages"], 1):
            if stage["status"] == "承認待ち":
                return f"承認待ち（{index}/{len(item['stages'])}段階・{stage['label']}）"
    return item["status"]


def draw_progress(item):
    t.strong(progress_summary(item))
    if item["stages"]:
        with t.table():
            with t.thead():
                with t.tr():
                    for label in ("順番", "承認担当", "状況", "処理者"):
                        t.th(label)
            with t.tbody():
                for i, stage in enumerate(item["stages"], 1):
                    with t.tr():
                        for label in (str(i), stage["label"], stage["status"], stage["actor"] or "—"):
                            t.td(label)


def auto_values(settings):
    choices(
        "auto-values",
        "この階層の閲覧承認を省略する所属・役職",
        group_options(),
        settings.get("auto_values", []),
        multi=True,
    )


def group_options(kind=None):
    return [(g["id"], g["name"]) for g in state["groups"] if not kind or g["kind"] == kind]


async def navigate(page):
    next_page = dict(page=page, view=None, result=None, message="", query="", metadata_filter="")
    next_page["groups"] = await request("groups")
    if page in ("組織", "メタデータ・承認設定"):
        next_page["fields"] = await request("metadata")
    if page == "メタデータ・承認設定":
        next_page["policy"] = await request("approval-policy")
    if page == "閲覧申請":
        next_page["requests"] = await request("access-requests")
    if page in ("文書", "編集・承認", "閲覧状況"):
        next_page["docs"] = await request("documents" + ("?workspace=true" if page == "編集・承認" else ""))
    if page == "レビュー":
        next_page["rules"] = await request("rules")
    if page == "公開通知":
        next_page["docs"] = await request("notices")
    state.update(next_page)
    if window.location.hash:
        window.history.replaceState(None, "", "/")


async def open_doc(row, workspace=False):
    if not row["revision"]:
        state["view"] = {
            "id": None,
            "title": "",
            "sections": [],
            "attachments": [],
            "settings": row.get("settings", row),
            "publication_plan": row.get("publication_plan"),
        }
        return
    state["view"] = await request("documents/" + row["id"] + ("?workspace=true" if workspace else ""))
    state["result"] = None
    if not workspace:
        window.history.replaceState(None, "", "/#document/" + row["id"])


def citation(hit):
    with t.div(classes="panel"):
        t.strong(hit["title"])
        t.p(f"第{hit['number']}版 · §{hit['section']} {hit['heading']}", classes="muted")
        t.p(hit["text"], classes="quote")

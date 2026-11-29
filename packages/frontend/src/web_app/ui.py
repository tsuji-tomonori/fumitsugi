import asyncio

from js import document
from puepy import Application, t
from session import request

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
    try:
        await fn(*args)
    except Exception as exc:
        state.update(error=True, message=str(exc))
    finally:
        state["busy"] = False
        render()


def button(label, fn, *args, style=""):
    def click(event):
        event.preventDefault()
        asyncio.ensure_future(perform(fn, args))

    t.button(label, type="button", classes=style, on_click=click)


def field(key, label, initial="", multiline=False):
    t.label(label, for_=key)
    if multiline:
        t.textarea(initial, id=key)
    else:
        t.input(id=key, value=initial)


def choices(key, label, options, current=None, multi=False, optional=False):
    t.label(label, for_=key)
    current = current if isinstance(current, list) else [current]
    with t.select(id=key, multiple=multi):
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
    state.update(page=page, view=None, result=None, message="", query="", metadata_filter="")
    state["groups"] = await request("groups")
    if page in ("組織", "メタデータ・承認設定"):
        state["fields"] = await request("metadata")
    if page == "メタデータ・承認設定":
        state["policy"] = await request("approval-policy")
    if page == "閲覧申請":
        state["requests"] = await request("access-requests")
    if page in ("文書", "編集・承認", "閲覧状況"):
        state["docs"] = await request("documents" + ("?workspace=true" if page == "編集・承認" else ""))
    if page == "レビュー":
        state["rules"] = await request("rules")
    if page == "公開通知":
        state["docs"] = await request("notices")


async def open_doc(row, workspace=False):
    if not row["revision"]:
        state["view"] = {
            "id": None,
            "title": "",
            "sections": [],
            "attachments": [],
            "settings": row.get("settings", row),
        }
        return
    state["view"] = await request("documents/" + row["id"] + ("?workspace=true" if workspace else ""))
    state["result"] = None


def citation(hit):
    with t.div(classes="panel"):
        t.strong(hit["title"])
        t.p(f"第{hit['number']}版 · §{hit['section']} {hit['heading']}", classes="muted")
        t.p(hit["text"], classes="quote")

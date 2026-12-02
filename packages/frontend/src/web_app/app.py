import asyncio

from governance_ui import access_page, apply_access, configuration
from guide import GUIDES
from js import document, window
from puepy import Page, t
from pyodide.ffi import create_proxy
from pyodide.http import pyfetch
from review_ui import reviews
from session import callback, login, logout, request, shared_document, store
from ui import app, button, choices, citation, field, navigate, open_doc, perform, render, state, value
from workspace import content, edit_page, organizations

TABS = ("文書", "編集・承認", "質問", "レビュー", "公開通知", "閲覧状況", "閲覧申請", "組織")


def pages():
    return (*TABS, *(("メタデータ・承認設定",) if state["me"]["admin"] else ()), "操作ガイド")


async def jump():
    query = value("screen-search")
    matches = [page for page in pages() if query and query in page]
    if query in matches:
        await navigate(query)
    elif len(matches) == 1:
        await navigate(matches[0])
    else:
        raise ValueError("候補から画面名を選んでください。")


def guides():
    for role, steps in GUIDES.items():
        if role == "管理者" and not state["me"]["admin"]:
            continue
        with t.details(classes="panel"):
            t.summary(role)
            with t.ol():
                for page, _, text in steps:
                    with t.li():
                        t.p(text)
                        button(page + "を開く", navigate, page)


async def copy_document(view):

    link = str(window.location.origin) + "/#document/" + view["document"]
    await window.navigator.clipboard.writeText(view["title"] + "\n" + link)
    state["message"] = "✓ 文書名とリンクをコピーしました。"


def dismiss(event):
    state.update(message="", error=False)
    document.getElementById("operation-status").textContent = ""
    event.currentTarget.hidden = True


async def authenticate():
    login(state["config"])


async def signout():
    await logout(state["config"])


async def filter_metadata():
    from urllib.parse import quote

    key = value("metadata-filter")
    state["metadata_filter"] = key
    state["result"] = None
    state["docs"] = await request("documents?metadata=" + quote(key) if key else "documents")


async def search():
    state["query"] = value("search")
    if state["query"]:
        state["result"] = await request("search", "POST", {"query": state["query"]})
    else:
        state["result"] = None


async def ask():
    query = value("question")
    state["query"] = query
    state["result"] = await request("answers", "POST", {"query": query})


async def stats(row, detail):
    path = "documents/" + row["id"]
    from urllib.parse import urlencode

    period = {key: value("period-" + key) for key in ("start", "end")}
    query = {key: val for key, val in period.items() if val}
    if not detail:
        query["by_group"] = "true"
    data = await request(path + ("/audit" if detail else "/metrics") + "?" + urlencode(query))
    state["period"] = period
    state["result"] = {"title": row["title"], "data": data, "detail": detail}


def dashboard():
    with t.div(classes="row"):
        for key, label in (("start", "開始日"), ("end", "終了日")):
            with t.div():
                t.label(label + "（日本時間）", for_="period-" + key)
                t.input(type="date", id="period-" + key, value=state.get("period", {}).get(key, ""))
    result = state["result"]
    if result:
        with t.div(classes="panel"):
            t.h2(result["title"])
            data = result["data"]
            if result["detail"]:
                with t.table(classes="audit"):
                    with t.thead():
                        with t.tr():
                            for title in ("日時", "利用者", "操作", "版"):
                                t.th(title, scope="col")
                    with t.tbody():
                        for item in data:
                            with t.tr():
                                for key in ("time", "actor", "kind", "revision"):
                                    t.td(item[key])
            else:
                with t.div(classes="row"):
                    for key, label in (
                        ("views", "閲覧回数"),
                        ("readers", "閲覧者数"),
                        ("citations", "回答の引用回数"),
                    ):
                        with t.div(classes="panel"):
                            t.small(label)
                            t.div(str(data[key]), classes="metric")
                if groups := data.get("by_group"):
                    t.h3("所属別の閲覧状況")
                    t.p("名簿を参照できる現在の所属で集計します。複数所属の利用者は各所属に含まれます。")
                    with t.table():
                        with t.thead():
                            with t.tr():
                                for label in ("所属", "種別", "閲覧者数", "閲覧回数"):
                                    t.th(label, scope="col")
                        with t.tbody():
                            for group in groups:
                                with t.tr():
                                    for key in ("name", "kind", "readers", "views"):
                                        t.td(str(group[key]))
    measured = [row for row in state["docs"] if row.get("can_view_metrics", state["me"]["auditor"])]
    if not measured:
        t.p("閲覧状況を確認できる文書はありません。")
    for row in measured:
        with t.div(classes="entry"):
            t.strong(row["title"])
            with t.div(classes="row"):
                button("集計", stats, row, False)
                if state["me"]["auditor"]:
                    button("閲覧明細", stats, row, True)


def documents(page):
    if view := state["view"]:
        content(view)
        with t.div(classes="row"):
            button("文書名とリンクをコピー", copy_document, view)
            button("一覧に戻る", navigate, page)
        return
    if page == "文書":
        with t.div(classes="panel"):
            tags = [(g["id"], g["name"]) for g in state["groups"] if g["kind"] not in ("部署", "プロジェクト")]
            if tags:
                choices("metadata-filter", "メタデータ", tags, state.get("metadata_filter"), optional=True)
                button("絞り込む", filter_metadata)
            field("search", "文書名・本文を検索", state["query"])
            button("検索", search)
        if state["result"] is not None:
            for hit in state["result"]:
                citation(hit)
                button("文書を開く", open_doc, {"id": hit["document"], "revision": hit["revision"]})
            if not state["result"]:
                t.p("該当する公開文書がありません。")
            return
    if not state["docs"]:
        t.p("閲覧できる公開文書はまだありません。")
    for row in state["docs"]:
        with t.div(classes="entry"):
            if row.get("requires_request"):
                t.strong(row["title"])
                button("閲覧を申請", apply_access, row["id"])
            else:
                button(row["title"], open_doc, row, style="actionlink")
                if row.get("metadata"):
                    t.span(" · ".join(row["metadata"].values()))
            t.small(f"第{row['sequence']}版")


@app.page()
class Portal(Page):
    def populate(self):
        with t.header():
            t.strong("文継")
            t.small("社内文書ポータル")
            if store.getItem("access"):
                button("ログアウト", signout)
        signed = bool(store.getItem("access") and state["me"])
        if signed:
            with t.nav(aria_label="メインメニュー"):
                for page in pages():
                    button(page, navigate, page, style="selected" if page == state["page"] else "")
            with t.div(classes="screen-search"):
                t.label("画面名で移動", for_="screen-search")
                t.input(
                    id="screen-search",
                    list="screen-options",
                    type="search",
                    on_keydown=lambda event: (
                        document.getElementById("screen-go").click() if event.key == "Enter" else None
                    ),
                )
                with t.datalist(id="screen-options"):
                    for page in pages():
                        t.option(value=page)
                button("移動", jump, element_id="screen-go")
        with t.article():
            t.div(
                state["message"],
                id="operation-status",
                classes="notice error" if state["error"] else "notice",
                role="status",
            )
            t.button(
                "閉じる", id="dismiss-notice", type="button", hidden=not bool(state["message"]), on_click=dismiss
            )
            if not signed:
                t.h1("文継にログイン")
                if state["config"]:
                    button("社内アカウントでログイン", authenticate, style="primary")
                return
            page = state["page"]
            t.h1(page)
            if page in ("文書", "公開通知"):
                documents(page)
            elif page == "メタデータ・承認設定":
                configuration()
            elif page == "閲覧申請":
                access_page()
            elif page == "編集・承認":
                edit_page()
            elif page == "操作ガイド":
                guides()
            elif page == "組織":
                t.p("自分の利用者ID　" + state["me"]["subject"])
                organizations()
            elif page == "レビュー":
                reviews()
            elif page == "閲覧状況":
                dashboard()
            else:
                field("question", "公開文書への質問", state["query"], True, required=True)
                button("根拠を調べる", ask, style="primary")
                if result := state["result"]:
                    t.h2("回答")
                    t.p(result["answer"])
                    for hit in result["citations"]:
                        citation(hit)


async def start():
    state["config"] = await (await pyfetch("/auth.json")).json()
    await callback(state["config"])
    if store.getItem("access"):
        state["me"] = await request("me")
        key = shared_document()
        await navigate("文書")
        if key:
            await open_doc({"id": key, "revision": True})


def session_changed(event):
    if event.key in ("access", None):
        window.location.reload()


window.addEventListener("storage", create_proxy(session_changed))
render()
asyncio.ensure_future(perform(start, ()))

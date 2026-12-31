import asyncio

from apis.session import store
from components.controls import view_button
from components.ui import (
    allow_leave,
    button,
    document_hits,
    exceeded_character_limit,
    focus_field,
    link,
    notify,
    perform,
    state,
    visit,
)
from components.visuals import avatar, face, icon
from editor_contract import FORM_FIELDS
from js import document
from puepy import t
from pyodide.ffi import create_proxy
from routing.navigation import address, decode

search_version = 0


def close_search():
    global search_version
    search_version += 1
    field = document.getElementById("screen-search")
    if field:
        field.setAttribute("aria-expanded", "false")
        field.removeAttribute("aria-activedescendant")
        field.removeAttribute("aria-invalid")
        document.getElementById("suggestions").hidden = True
        document.getElementById("search-options").replaceChildren()
        document.getElementById("search-status").textContent = ""
    state.update(options=[], active=-1)


def show_options(items, message=""):
    popup = document.getElementById("suggestions")
    listing = document.getElementById("search-options")
    field = document.getElementById("screen-search")
    listing.replaceChildren()
    active = state.get("active", -1)
    old = state.get("options", [])
    selected = old[active] if 0 <= active < len(old) else None
    active = items.index(selected) if selected in items else (0 if items else -1)
    state.update(options=items, active=active)
    for index, (kind, title, href) in enumerate(items):
        option = document.createElement("div")
        option.setAttribute("role", "option")
        option.id = f"candidate-{index}"
        option.dataset.index = str(index)
        option.textContent = kind + "　" + title
        option.setAttribute("aria-selected", "true" if index == active else "false")
        listing.appendChild(option)
    if items:
        field.setAttribute("aria-activedescendant", f"candidate-{active}")
    else:
        field.removeAttribute("aria-activedescendant")
    document.getElementById("search-status").textContent = message
    field.setAttribute("aria-expanded", "true")
    popup.hidden = False


def choose(index):
    items = state.get("options", [])
    if 0 <= index < len(items) and allow_leave():
        href = items[index][2]
        close_search()
        asyncio.ensure_future(perform(visit, (href,)))


def composing_search(event):
    return getattr(event, "isComposing", False) or event.target.hasAttribute("data-search-composing")


def start_search_composition(event):
    event.target.setAttribute("data-search-composing", "")
    close_search()


def finish_search_composition(event, guides):
    event.target.removeAttribute("data-search-composing")
    if document.activeElement == event.target:
        search_input(event, guides)


def search_keys(event):
    if composing_search(event) or event.keyCode == 229:
        return
    key = str(event.key)
    if key == "Escape":
        close_search()
    elif key == "Enter":
        event.preventDefault()
        choose(state.get("active", -1))
    elif key in ("ArrowDown", "ArrowUp") and (items := state.get("options")):
        event.preventDefault()
        active = state["active"]
        document.getElementById(f"candidate-{active}").setAttribute("aria-selected", "false")
        active = (active + (1 if key == "ArrowDown" else -1)) % len(items)
        state["active"] = active
        item = document.getElementById(f"candidate-{active}")
        item.setAttribute("aria-selected", "true")
        event.target.setAttribute("aria-activedescendant", item.id)
        item.scrollIntoView(False)


def search_input(event, guides):
    if composing_search(event):
        return
    close_search()
    query = str(event.target.value).strip()
    if not query:
        return
    if maximum := exceeded_character_limit(event.target):
        event.target.setAttribute("aria-invalid", "true")
        show_options([], f"{maximum}文字以内で入力してください。")
        return
    term = query.casefold()
    version = search_version
    screens = [page for pages in state["sections"].values() for page in pages]
    items = [("画面", p, address(p)) for p in screens if term in p.casefold()]
    items.extend(
        ("ガイド", role + " · " + p, address("操作ガイド", role=role))
        for role, steps in guides.items()
        if role != "管理者" or state["me"]["admin"]
        for p, _, desc in steps
        if p in screens and term in (role + p + desc).casefold()
    )
    items.sort(key=lambda item: (item[1] != term, not item[1].startswith(term)))
    show_options(items, "文書を検索中…")

    async def documents():
        await asyncio.sleep(0.15)
        if version != search_version:
            return
        try:
            rows = await document_hits(query)
            found = [("文書", row["title"], address("文書", row["document"])) for row in rows]
            if version == search_version:
                message = (
                    f"文書 {len(found)}件" if items or found else "候補がありません。別の語句で検索してください。"
                )
                show_options(items + found, message)
        except Exception:
            if version == search_version:
                show_options(items, "文書を取得できませんでした。入力し直してください。")

    asyncio.ensure_future(documents())


def toggle(event):
    nav = document.getElementById("purpose")
    opened = nav.classList.toggle("open")
    event.currentTarget.setAttribute("aria-expanded", str(opened).lower())


def dismiss_menu(event):
    if event.key != "Escape" or event.isComposing:
        return
    control = document.getElementById("nav-toggle")
    if control.offsetWidth and control.getAttribute("aria-expanded") == "true":
        event.preventDefault()
        document.getElementById("purpose").classList.remove("open")
        control.setAttribute("aria-expanded", "false")
        control.focus()


def change_theme(event):
    mode = str(event.target.value)
    store.setItem("visual-mode", mode)
    document.documentElement.setAttribute("data-mode", mode)


def focus_search(event):
    if (
        event.key == "/"
        and not (event.isComposing or event.ctrlKey or event.altKey or event.metaKey)
        and not event.target.isContentEditable
        and not event.target.closest("input, textarea, select, [role=textbox], dialog")
        and not document.querySelector("dialog[open]")
        and (target := document.getElementById("screen-search"))
    ):
        event.preventDefault()
        target.focus()


document.addEventListener("keydown", create_proxy(focus_search))


def header(signed, guides, signout):
    with t.header(classes="mast"):
        with t.div(classes="identity"):
            t.span("文", classes="mark", aria_hidden="true")
            t.strong("文継")
        if not signed:
            return
        with t.div(
            classes="global-search",
            on_focusout=lambda e: close_search() if not e.currentTarget.contains(e.relatedTarget) else None,
        ):
            icon("search")
            t.input(
                id="screen-search",
                type="search",
                role="combobox",
                autocomplete="off",
                placeholder="文書を検索",
                aria_keyshortcuts="/",
                aria_label="画面・文書・ガイドを検索",
                aria_controls="search-options",
                aria_describedby="search-status",
                data_max_characters=FORM_FIELDS["screen-search"]["maximum"],
                aria_expanded="false",
                aria_autocomplete="list",
                on_input=lambda e: search_input(e, guides),
                on_keydown=search_keys,
                on_compositionstart=start_search_composition,
                on_compositionend=lambda e: finish_search_composition(e, guides),
            )
            t.kbd("/", aria_hidden="true")
            with t.div(id="suggestions", hidden=True):

                def select(event):
                    option = event.target.closest("[data-index]")
                    if option:
                        event.preventDefault()
                        choose(int(option.dataset.index))

                t.div(id="search-options", role="listbox", aria_label="検索候補", on_mousedown=select)
                t.div(id="search-status", role="status")
        with t.div(classes="tools"):
            with t.div(classes="mode-picker", title="表示モード"):
                icon("theme", 20)
                with t.select(aria_label="表示モード", on_change=change_theme):
                    for mode, title in (("system", "端末設定"), ("light", "ライト"), ("dark", "ダーク")):
                        t.option(title, value=mode, selected=(store.getItem("visual-mode") or "system") == mode)
            link(
                "公開通知",
                address("公開通知"),
                aria_label="公開通知を開く",
                title="公開通知",
                style="bell",
                glyph="bell",
            )
            with t.details(classes="account"):
                person = state["me"].get("display_name") or state["me"]["subject"]
                with t.summary(classes="account-name", aria_label="利用者・所属", title=person):
                    avatar(person)
                    t.span(person, classes="account-name-text")
                    icon("down", 17)
                with t.div(classes="account-card"):
                    t.strong(state["me"]["subject"])
                    names = [g["name"] for g in state.get("groups", []) if g["is_member"]]
                    t.p("、".join(names) or "所属の登録はありません。")
            button(
                "ログアウト",
                signout,
                style="signout",
                render_label=lambda: face("logout", "ログアウト", compact=True),
            )


def shelves(current, space):
    with t.nav(classes="row shelves", aria_label="文書の表示範囲"):
        for label, shelf, glyph in (
            ("すべての文書", "", "doc"),
            ("最近開いた文書", "最近", "clock"),
            ("お気に入り", "お気に入り", "star"),
        ):
            link(label, address("文書", shelf=shelf, space=space), current=current == shelf, glyph=glyph)


def sidebar():
    view_button(
        "メニュー",
        t,
        render_label=lambda: face("menu", "メニュー"),
        id="nav-toggle",
        aria_controls="purpose",
        aria_expanded="false",
        on_click=toggle,
        on_keydown=dismiss_menu,
    )
    with t.nav(id="purpose", aria_label="目的別ナビ", on_keydown=dismiss_menu):
        page, _, params = decode(state.get("url") or address("文書"))
        allowed = {entry for pages in state["sections"].values() for entry in pages}
        has_current = False
        reviewing = is_review()
        with t.div(classes="primary-nav"):
            for label, target, options, glyph in [
                ("文書", "文書", {}, "doc"),
                ("AI に質問", "質問", {}, "spark"),
                ("編集・承認", "編集・承認", {}, "pen"),
                ("レビュー", "操作履歴", {"board": "公開承認", "pending": "1"}, "review"),
                ("お気に入り", "文書", {"shelf": "お気に入り"}, "star"),
                ("最近見た文書", "文書", {"shelf": "最近"}, "clock"),
            ]:
                if target not in allowed or options.get("board") and "編集・承認" not in allowed:
                    continue
                active = page == target and all(params.get(k) == v for k, v in options.items())
                if target == "文書" and (params.get("space") or label == "文書" and params.get("shelf")):
                    active = False
                if reviewing:
                    active = glyph == "review"
                link(label, address(target, **options), current=active, glyph=glyph)
                has_current = has_current or active
        if "文書" in allowed:
            spaces = state.get("spaces") or {}
            with t.div(classes="space-nav"):
                t.p("スペース", classes="nav-caption")
                if not any(label == "全社共有" for label, _ in spaces.values()):
                    link("全社共有", address("文書"), glyph="folder", title="閲覧できる文書の一覧")
                for key, (label, _) in spaces.items():
                    active = page == "文書" and params.get("space") == key
                    link(label, address("文書", space=key), current=active, glyph="folder", title=label)
                    has_current = has_current or active
        with t.div(classes="utility-nav"):
            for group, pages in state["sections"].items():
                link(group, address(pages[0]), current=not has_current and page in pages)


def is_review():
    view = state.get("view") or {}
    return state["page"] == "編集・承認" and (
        not view.get("editable", True)
        or (view.get("progress") or {}).get("can_vote")
        or "revision" in decode(state.get("url"))[2]
    )


def document_path(page, doc):
    if is_review():
        link("レビュー", address("操作履歴", board="公開承認", pending="1"), style="review-title")
        icon("right")
        t.span("公開承認", aria_current="page")
        return
    workspace = page == "編集・承認"
    project = doc["settings"]["project"] if workspace else doc.get("edit_project")
    link("全社共有", address("文書"))
    if project:
        name = next((g["name"] for g in state["groups"] if g["id"] == project), None)
        if name:
            icon("right", 16)
            if project in state["spaces"]:
                link(name, address("文書", space=project))
            else:
                t.span(name)
    icon("right", 16)
    title = (state.get("personal") or {}).get("title") if state.get("use_personal") else None
    t.strong(
        title or doc.get("intake", {}).get("title") or doc["title"] or "新規文書",
        aria_current="page",
        id="document-name",
    )
    if workspace:
        t.span("下書き", classes="badge draft-badge")
    else:
        t.span("公開中", classes="badge public-badge")


def location():
    page = state["page"]
    group = next((g for g, pages in state["sections"].items() if page in pages), None)
    if group:
        detail = bool(state.get("view") and page in ("文書", "編集・承認", "公開通知"))
        with t.div(classes="context document-context" if detail else "context"):
            with t.nav(classes="crumb", aria_label="現在地"):
                if detail:
                    document_path(page, state["view"])
                else:
                    link(group, address(state["sections"][group][0]))
                    icon("right", 16)
                    link(page, address(page), current=True)
            if not detail:
                link("操作ガイド", address("操作ガイド"), style="guide-link", glyph="guide")
        with t.nav(classes="section-links", aria_label="目的内メニュー"):
            for entry in state["sections"][group]:
                link(entry, address(entry), current=page == entry)
            if detail and "操作ガイド" not in state["sections"][group]:
                link("操作ガイド", address("操作ガイド"), style="guide-link", glyph="guide")


def banner():
    def dismiss(_):
        notify("")
        if heading := document.querySelector("article h1, .login h1"):
            heading.tabIndex = -1
            heading.focus()

    with t.div(classes="notice error" if state["error"] else "notice", hidden=not state["message"]):
        t.span(state["message"], id="operation-status", role="alert" if state["error"] else "status")
        if state["page"] == "文書" and state["view"]:
            with t.span(classes="transfer-receipt", aria_hidden="true"):
                t.span(classes="file-icon")
                t.strong()
        view_button("閉じる", t, classes="notice-close", on_click=dismiss)

    def return_to_field(e):
        key = e.target.getAttribute("data-field")
        if key and (target := document.getElementById(key)):
            focus_field(target)

    t.div(id="validation", role="alert", hidden=True, on_click=return_to_field)

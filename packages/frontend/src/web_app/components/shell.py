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
from editor_contract import FORM_FIELDS
from js import document
from puepy import t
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
            t.input(
                id="screen-search",
                type="search",
                role="combobox",
                autocomplete="off",
                placeholder="画面・文書・ガイドを検索",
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
            with t.div(id="suggestions", hidden=True):

                def select(event):
                    option = event.target.closest("[data-index]")
                    if option:
                        event.preventDefault()
                        choose(int(option.dataset.index))

                t.div(id="search-options", role="listbox", aria_label="検索候補", on_mousedown=select)
                t.div(id="search-status", role="status")
        with t.div(classes="tools"):
            with t.select(aria_label="表示モード", on_change=change_theme):
                for mode, title in (("system", "端末設定"), ("light", "ライト"), ("dark", "ダーク")):
                    t.option(title, value=mode, selected=(store.getItem("visual-mode") or "system") == mode)
            link("🔔︎", address("公開通知"), aria_label="公開通知を開く", title="公開通知", style="bell")
            with t.details(classes="account"):
                person = state["me"].get("display_name") or state["me"]["subject"]
                t.summary(person, classes="account-name", aria_label="利用者・所属")
                with t.div(classes="account-card"):
                    t.strong(state["me"]["subject"])
                    names = [g["name"] for g in state.get("groups", []) if g["is_member"]]
                    t.p("、".join(names) or "所属の登録はありません。")
            button("ログアウト", signout)


def sidebar():
    view_button(
        "メニュー",
        t,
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
        with t.div(classes="primary-nav"):
            for label, target, options, style in [
                ("文書", "文書", {}, ""),
                ("AI に質問", "質問", {}, "nav-ai"),
                ("編集・承認", "編集・承認", {}, ""),
                ("承認待ち", "操作履歴", {"board": "公開承認", "pending": "1"}, ""),
                ("お気に入り", "文書", {"shelf": "お気に入り"}, ""),
                ("最近見た文書", "文書", {"shelf": "最近"}, ""),
            ]:
                if target not in allowed or options.get("board") and "編集・承認" not in allowed:
                    continue
                active = page == target and all(params.get(k) == v for k, v in options.items())
                if label == "文書" and (params.get("shelf") or params.get("space")):
                    active = False
                link(label, address(target, **options), current=active, style=style)
                has_current = has_current or active
        if spaces := state.get("spaces"):
            with t.div(classes="space-nav"):
                t.p("スペース", classes="nav-caption")
                for key, (label, _) in spaces.items():
                    active = page == "文書" and params.get("space") == key
                    link(label, address("文書", space=key), current=active)
                    has_current = has_current or active
        with t.div(classes="utility-nav"):
            t.p("その他の操作", classes="nav-caption")
            for group, pages in state["sections"].items():
                link(group, address(pages[0]), current=not has_current and page in pages)


def location():
    page = state["page"]
    group = next((g for g, pages in state["sections"].items() if page in pages), None)
    if group:
        with t.div(classes="context"):
            with t.nav(classes="crumb", aria_label="現在地"):
                link(group, address(state["sections"][group][0]))
                t.span("›", aria_hidden="true")
                link(page, address(page), current=state.get("view") is None)
                if state.get("view") and page in ("文書", "編集・承認"):
                    t.span("›", aria_hidden="true")
                    t.span(state["view"].get("title") or "新版の編集", aria_current="page")
            link("操作ガイド", address("操作ガイド"), style="guide-link")
        with t.nav(classes="section-links", aria_label="目的内メニュー"):
            for entry in state["sections"][group]:
                link(entry, address(entry), current=page == entry)


def banner():
    def dismiss(_):
        notify("")
        if heading := document.querySelector("article h1, .login h1"):
            heading.tabIndex = -1
            heading.focus()

    with t.div(classes="notice error" if state["error"] else "notice", hidden=not state["message"]):
        t.span(state["message"], id="operation-status", role="alert" if state["error"] else "status")
        view_button("閉じる", t, classes="notice-close", on_click=dismiss)

    def return_to_field(e):
        key = e.target.getAttribute("data-field")
        if key and (target := document.getElementById(key)):
            focus_field(target)

    t.div(id="validation", role="alert", hidden=True, on_click=return_to_field)

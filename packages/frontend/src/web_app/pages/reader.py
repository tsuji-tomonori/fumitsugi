import asyncio
from base64 import b64encode
from urllib.parse import quote

from apis.session import request
from components.controls import view_button
from components.reading import align_focus, headings, place_reader_files, reader_position, restore_position
from components.ui import link, notify
from components.visuals import byline, face, landscape
from js import document, window
from puepy import t
from pyodide.ffi import create_proxy
from routing.navigation import address

PANELS = {"toc": "目次", "ai": "文継 AI"}
NARROW = "(max-width: 1119px)"


async def fill_cover(key, revision, cover):
    image_id = "reader-cover-" + revision
    image = document.getElementById(image_id)
    if not image or image.getAttribute("data-cover-started"):
        return
    image.setAttribute("data-cover-started", "true")
    message = image.parentElement.querySelector("[role=status]")
    name = quote(cover["name"], safe="")
    try:
        raw = await request(f"documents/{key}/attachments/{name}?revision={revision}&purpose=cover", binary=True)
        if len(raw) != cover["size"] or not raw.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("添付の内容が一致しません。")
    except ValueError:
        if image.isConnected and image.id == image_id:
            message.textContent = "カバー画像を表示できません。"
        return
    if image.isConnected and image.id == image_id:
        image.src = "data:image/png;base64," + b64encode(raw).decode("ascii")
        image.hidden = False
        message.hidden = True


def cover_image(doc):
    if cover := doc.get("cover"):
        with t.figure(classes="reader-cover", aria_label="文書のカバー"):
            t.p("カバー画像を読み込んでいます…", role="status", classes="muted")
            t.img(
                id="reader-cover-" + doc["id"], alt="", width=cover["width"], height=cover["height"], hidden=True
            )
        asyncio.ensure_future(fill_cover(doc["document"], doc["id"], cover))


def switch_mode(is_original):
    current, position, scroll = reader_position()
    if current != is_original:
        restore_position((is_original, position, scroll))


def jump_to(index):
    preview = document.getElementById("reading-preview")
    active = document.getElementById("reading-source") if preview.hidden else preview
    if heading := headings(active).item(index):
        heading.setAttribute("tabindex", "-1")
        heading.focus()
        align_focus(heading)


def remember_reader_position(state, revision):
    """同じ版を表示したままの再描画で、原文・節・直前のフォーカス位置を保つ。"""
    if state.get("reader_drawer") or document.hidden or (state.get("view") or {}).get("id") != revision:
        return
    active = document.activeElement
    focus = str(active.id or "") if active and active.closest(".reading-layout") else ""
    state["reader_resume"] = revision, focus, reader_position()


def resume_reader(state):
    place_reader_files()
    dialog = document.getElementById("reader-drawer")
    pending = state.pop("reader_resume", None)
    data = state.get("reader_drawer")
    if not data:
        if dialog and pending and (state.get("view") or {}).get("id") == pending[0]:
            _, focus, position = pending
            if focus and (target := document.getElementById(focus)):
                target.focus()
            restore_position(position)
        return
    if not dialog or (state.get("view") or {}).get("id") != data["revision"]:
        state.pop("reader_drawer", None)
        return
    kind = data["kind"]
    panel = document.getElementById("reader-panel-" + kind)
    document.getElementById("reader-open-" + kind).setAttribute("aria-expanded", "true")
    document.getElementById("reader-drawer-title").textContent = PANELS[kind]
    dialog.appendChild(panel)
    panel.open = True
    dialog.showModal()
    document.getElementById("reader-drawer-close").focus()
    restore_position(data["position"])
    notify(state["message"], state["error"])


def open_drawer(state, doc, kind):
    if state.get("reader_drawer") or not window.matchMedia(NARROW).matches:
        return
    panel = document.getElementById("reader-panel-" + kind)
    state["reader_drawer"] = dict(
        kind=kind, revision=doc["id"], opened=bool(panel.open), position=reader_position()
    )
    resume_reader(state)


def close_drawer(state, *, restore=True):
    if not (data := state.pop("reader_drawer", None)):
        return
    kind = data["kind"]
    panel = document.getElementById("reader-panel-" + kind)
    side = document.getElementById("reader-side")
    panel.open = data["opened"]
    (side.prepend if kind == "toc" else side.appendChild)(panel)
    status = document.getElementById("reader-drawer-status")
    status.textContent = ""
    status.hidden = True
    document.getElementById("reader-drawer").close()
    trigger = document.getElementById("reader-open-" + kind)
    trigger.setAttribute("aria-expanded", "false")
    if restore:
        trigger.focus()
        restore_position(data["position"])


def close_reader_key(event, state):
    event.preventDefault()
    close_drawer(state)


def choose_heading(state, index):
    close_drawer(state, restore=False)
    jump_to(index)


def reveal_attachments():
    heading = document.querySelector("#reader-side [aria-label='文書の添付'] h3")
    if heading:
        heading.setAttribute("tabindex", "-1")
        heading.focus()
        heading.scrollIntoView()


def drawer_controls(state, doc):
    with t.div(classes="reader-drawer-launchers"):
        for kind, label in (("toc", "目次"), ("ai", "AI")):
            view_button(
                label,
                t,
                id="reader-open-" + kind,
                aria_label=label + "を開く",
                aria_haspopup="dialog",
                aria_expanded="false",
                aria_controls="reader-drawer",
                on_click=lambda _, name=kind: open_drawer(state, doc, name),
            )
        if doc.get("attachments"):
            view_button(
                "添付",
                t,
                id="reader-open-files",
                aria_label="添付ファイルへ移動",
                aria_controls="reader-side",
                on_click=lambda _: reveal_attachments(),
            )


def mark_current_section(_=None):
    toc = document.querySelector("#reader-panel-toc nav")
    if not toc or not toc.offsetWidth:
        return
    preview = document.getElementById("reading-preview")
    active = document.getElementById("reading-source") if preview.hidden else preview
    current = 0
    for index, heading in enumerate(headings(active)):
        if heading.getBoundingClientRect().top > window.innerHeight * 0.32:
            break
        current = index
    previous = toc.querySelector('[aria-current="location"]')
    item = toc.children.item(current)
    if previous != item:
        if previous:
            previous.removeAttribute("aria-current")
        if item:
            item.setAttribute("aria-current", "location")


window.addEventListener("scroll", create_proxy(mark_current_section), True)
window.matchMedia(NARROW).addEventListener("change", create_proxy(place_reader_files))


def source_lines(doc):
    with t.div(id="reading-source", hidden=True):
        t.pre("# " + doc["title"], classes="source-title")
        for index, section in enumerate(doc["sections"]):
            with t.pre(classes="source-section", data_source_section=index), t.code():
                t.span("## " + section["heading"], classes="source-heading")
                for line in section["text"].split("\n"):
                    t("\n")
                    t.span(classes="source-line", aria_hidden="true")
                    t(line)


def reader(doc, draw_content, draw_side, draw_ai, state):
    narrow = window.matchMedia(NARROW).matches
    with t.div(classes="reading-layout"):
        with t.div(classes="reader-card"):
            with t.div(classes="row view-modes", aria_label="本文の表示形式", role="group"):
                with t.div(classes="mode-switch"):
                    for key, name, glyph in (("preview", "プレビュー", "eye"), ("source", "原文", "code")):
                        view_button(
                            name,
                            t,
                            id="view-" + key,
                            title=name,
                            aria_pressed=str(key == "preview").lower(),
                            aria_controls="reading-" + key,
                            on_click=lambda _, source=key == "source": switch_mode(source),
                            render_label=lambda: face(glyph, name),
                        )
                drawer_controls(state, doc)
            with t.div(classes="reading reader-paper"):
                if doc.get("cover"):
                    cover_image(doc)
                else:
                    landscape()
                t.h1(doc["title"])
                with t.div(classes="row reader-metadata"):
                    t.span(doc["status"], classes="badge reader-status")
                    day = doc.get("published_on")
                    publication = f"公開日 {day}（日本時間）" if day else "公開日の記録なし"
                    t.small(f"第{doc['number']}版 · 現行 · {publication}")
                    byline(state, doc["author"], doc.get("edit_project"))
                with t.div(id="reading-preview"):
                    draw_content(doc)
                source_lines(doc)
                t.div(id="reading-files")
        with t.aside(id="reader-side", classes="reading-side", aria_label="文書の補助情報"):
            if doc.get("edit_project"):
                link("編集", address("編集・承認", doc["document"], mode="rich"), style="edit-link", glyph="pen")
            if not narrow:
                draw_ai(doc)
            with t.details(id="reader-panel-toc", classes="reading-toc panel", open=not narrow):
                t.summary("目次")
                with t.nav(aria_label="文書の目次"):
                    for index, section in enumerate(doc["sections"]):
                        view_button(
                            section["heading"],
                            t,
                            aria_current="location" if not index else "false",
                            on_click=lambda _, n=index: choose_heading(state, n),
                        )
            draw_side(doc)
            if narrow:
                draw_ai(doc)
    with t.dialog(
        id="reader-drawer", aria_labelledby="reader-drawer-title", on_cancel=lambda e: close_reader_key(e, state)
    ):
        with t.div(classes="row reader-drawer-heading"):
            t.h2(id="reader-drawer-title")
            view_button("本文に戻る", t, id="reader-drawer-close", on_click=lambda _: close_drawer(state))
        t.p(id="reader-drawer-status", role="status", data_operation_status=True, hidden=True)

import asyncio
from base64 import b64encode
from urllib.parse import quote

from apis.session import request
from components.ui import notify
from js import document, window
from puepy import t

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


def headings(panel):
    if panel.id == "reading-preview":
        return panel.querySelectorAll("h3")
    return panel.querySelectorAll("[data-source-section]")


def reading_position(panel):
    items = headings(panel)
    if not items.length:
        return None
    # 折り返された表示切替バーでも、隠れた本文を現在位置と誤認しない。
    line = max(96, document.querySelector(".view-modes").getBoundingClientRect().height + 16)
    # 短い最終節は、ページ末尾でも上の基準線までスクロールできない。
    last = items.item(items.length - 1)
    top = last.getBoundingClientRect().top
    section = last.closest(".reader-section") or last
    if window.scrollY > 0 and top > line and section.getBoundingClientRect().bottom <= window.innerHeight:
        return items.length - 1, top
    current = 0
    for index, heading in enumerate(items):
        if heading.getBoundingClientRect().top > line:
            break
        current = index
    return current, items.item(current).getBoundingClientRect().top


def reader_position():
    preview = document.getElementById("reading-preview")
    active = document.getElementById("reading-source") if preview.hidden else preview
    return bool(preview.hidden), reading_position(active), window.scrollY


def restore_position(snapshot):
    is_original, position, scroll = snapshot
    preview = document.getElementById("reading-preview")
    original = document.getElementById("reading-source")
    preview.hidden = is_original
    original.hidden = not is_original
    active = original if is_original else preview
    for key, selected in (("view-preview", not is_original), ("view-source", is_original)):
        document.getElementById(key).setAttribute("aria-pressed", str(selected).lower())
    if position:
        index, top = position
        heading = headings(active).item(index)
        if heading:
            window.scrollBy(0, heading.getBoundingClientRect().top - top)
            return
    window.scrollTo(0, scroll)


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
        heading.scrollIntoView()


def remember_reader_position(state, revision):
    """同じ版を表示したままの再描画で、原文・節・直前のフォーカス位置を保つ。"""
    if state.get("reader_drawer") or document.hidden or (state.get("view") or {}).get("id") != revision:
        return
    active = document.activeElement
    focus = str(active.id or "") if active and active.closest(".reading-layout") else ""
    state["reader_resume"] = revision, focus, reader_position()


def resume_reader(state):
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
            t.button(
                label,
                id="reader-open-" + kind,
                type="button",
                aria_label=label + "を開く",
                aria_haspopup="dialog",
                aria_expanded="false",
                aria_controls="reader-drawer",
                on_click=lambda _, name=kind: open_drawer(state, doc, name),
            )
        if doc.get("attachments"):
            t.button(
                "添付",
                id="reader-open-files",
                type="button",
                aria_label="添付ファイルへ移動",
                aria_controls="reader-side",
                on_click=lambda _: reveal_attachments(),
            )


def reader(doc, draw_content, draw_side, draw_ai, state):
    with t.div(classes="reading-layout"):
        with t.div(classes="reading reader-card"):
            cover_image(doc)
            t.h1(doc["title"])
            with t.div(classes="row reader-metadata"):
                t.span(doc["status"], classes="badge reader-status")
                day = doc.get("published_on")
                publication = f"公開日 {day}（日本時間）" if day else "公開日の記録なし"
                t.small(f"第{doc['number']}版 · 現行 · {publication}")
                t.small("作成者：" + doc["author"])
            with t.div(classes="row view-modes", aria_label="本文の表示形式", role="group"):
                t.button(
                    "プレビュー",
                    type="button",
                    id="view-preview",
                    aria_pressed="true",
                    aria_controls="reading-preview",
                    on_click=lambda _: switch_mode(False),
                )
                t.button(
                    "原文",
                    type="button",
                    id="view-source",
                    aria_pressed="false",
                    aria_controls="reading-source",
                    on_click=lambda _: switch_mode(True),
                )
                drawer_controls(state, doc)
            with t.div(id="reading-preview"):
                draw_content(doc)
            with t.div(id="reading-source", hidden=True):
                for index, section in enumerate(doc["sections"]):
                    with t.pre(classes="source-section", data_source_section=index):
                        t.code("## " + section["heading"] + "\n" + section["text"])
        with t.aside(id="reader-side", classes="reading-side", aria_label="文書の補助情報"):
            narrow = window.matchMedia(NARROW).matches
            if not narrow:
                draw_ai(doc)
            with t.details(id="reader-panel-toc", classes="reading-toc panel", open=not narrow):
                t.summary("目次")
                with t.nav(aria_label="文書の目次"):
                    for index, section in enumerate(doc["sections"]):
                        t.button(
                            section["heading"],
                            type="button",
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
            t.button("本文に戻る", id="reader-drawer-close", type="button", on_click=lambda _: close_drawer(state))
        t.p(id="reader-drawer-status", role="status", data_operation_status=True, hidden=True)

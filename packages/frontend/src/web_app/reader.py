import asyncio
from base64 import b64encode
from urllib.parse import quote

from js import document, window
from puepy import t
from session import request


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
    current = 0
    for index, heading in enumerate(items):
        if heading.getBoundingClientRect().top > 96:
            break
        current = index
    return current, items.item(current).getBoundingClientRect().top


def switch_mode(is_original):
    preview = document.getElementById("reading-preview")
    original = document.getElementById("reading-source")
    before, after = (preview, original) if is_original else (original, preview)
    if before.hidden:
        return
    position = reading_position(before)
    before.hidden = True
    after.hidden = False
    for key, active in (("view-preview", not is_original), ("view-source", is_original)):
        document.getElementById(key).setAttribute("aria-pressed", str(active).lower())
    if position:
        index, top = position
        heading = headings(after).item(index)
        if heading:
            window.scrollBy(0, heading.getBoundingClientRect().top - top)


def jump_to(index):
    preview = document.getElementById("reading-preview")
    active = document.getElementById("reading-source") if preview.hidden else preview
    if heading := headings(active).item(index):
        heading.setAttribute("tabindex", "-1")
        heading.focus()
        heading.scrollIntoView()


def reader(doc, draw_content, draw_side):
    with t.div(classes="reading-layout"):
        with t.aside(classes="reading-side", aria_label="文書の補助情報"):
            with t.details(classes="reading-toc panel", open=window.matchMedia("(min-width: 1120px)").matches):
                t.summary("目次")
                with t.nav(aria_label="文書の目次"):
                    for index, section in enumerate(doc["sections"]):
                        t.button(
                            section["heading"],
                            type="button",
                            on_click=lambda _, n=index: jump_to(n),
                        )
            draw_side(doc)
        with t.div(classes="reading reader-card"):
            cover_image(doc)
            t.h1(doc["title"])
            with t.div(classes="row reader-metadata"):
                t.span(doc["status"], classes="badge reader-status")
                t.small(f"第{doc['number']}版 · {doc['created'][:10]}")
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
            with t.div(id="reading-preview"):
                draw_content(doc)
            with t.div(id="reading-source", hidden=True):
                for index, section in enumerate(doc["sections"]):
                    with t.pre(classes="source-section", data_source_section=index):
                        t.code("## " + section["heading"] + "\n" + section["text"])

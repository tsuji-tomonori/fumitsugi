"""原文・プレビュー・整形編集で一つの入力を共有する。"""

import asyncio
import re
from base64 import b64decode, b64encode

from actions.attachment_download import fetch_attachment
from actions.markdown_import import office_attachments, reader_ranges
from apis.session import CLIENT_ERRORS, request
from components.controls import dom_button, view_button
from components.ui import notify, selected, state, value
from components.visuals import byline, face, file_icon, file_type, icon, landscape
from editor import external_href, inline, list_kind, source_blocks
from editor_contract import COVER_MAX_BYTES, COVER_MAX_PIXELS, COVER_MAX_SIDE
from js import DataTransfer, Event, File, Uint8Array, document, window
from puepy import t
from pyodide.ffi import create_proxy, to_js
from routing.navigation import decode


def item(key):
    return document.getElementById(key)


def sync_scroll(event):
    if event and event.target != item("body"):
        return
    source = item("body")
    item("draft-code").scrollTop = source.scrollTop
    item("draft-code").scrollLeft = source.scrollLeft


window.addEventListener("scroll", create_proxy(sync_scroll), True)


def source_view(lines):
    source = item("body")
    mirror = item("draft-code")
    mirror.replaceChildren()
    plain = len(lines) > 1500 or len(source.value) > 120000
    source.parentElement.classList.toggle("plain-source", plain)
    if not plain:
        for line in lines:
            row = document.createElement("span")
            if re.match(r"^#{2,6} ", line):
                row.className = "source-heading"
            elif "](" in line:
                row.className = "source-link"
            row.textContent = line or " "
            mirror.appendChild(row)
    height = 34 if window.matchMedia("(max-width: 820px)").matches else 43
    source.style.height = f"{min(880, max(11, len(lines) + 1) * height)}px"
    sync_scroll(None)


def go_to_section(event):
    trigger = event.target.closest("[data-line]")
    if not trigger:
        return
    nav = trigger.parentElement
    for sibling in nav.children:
        sibling.setAttribute("aria-current", "location" if trigger == sibling else "false")
    if item("editor-layout").classList.contains("show-preview"):
        headings = item("preview-content").querySelectorAll(":scope > h4")
        if heading := headings.item(list(nav.children).index(trigger)):
            heading.tabIndex = -1
            heading.focus()
            heading.scrollIntoView()
        return
    source = item("body")
    line = int(trigger.dataset.line)
    prefix = str(source.value).split("\n", line)
    start = len("\n".join(prefix[:line]).encode("utf-16-le")) // 2 + int(line > 0)
    source.focus()
    source.setSelectionRange(start, start)
    height = float(str(window.getComputedStyle(source).lineHeight).removesuffix("px"))
    source.scrollTop = max(0, (line - 1) * height)
    window.scrollBy(0, source.getBoundingClientRect().top + line * height - source.scrollTop - 150)


def draw_outline(lines):
    nav = item("draft-outline")
    previous = nav.querySelector('[aria-current="location"]')
    index = int(previous.dataset.line) if previous else 0
    nav.replaceChildren()
    for i, line in enumerate(lines):
        if line.startswith("## ") and line[3:].strip():
            node = dom_button("view", document)
            node.textContent = line[3:].strip()
            node.dataset.line = i
            if index == i:
                node.setAttribute("aria-current", "location")
            nav.appendChild(node)
    if nav.firstChild and not nav.querySelector("[aria-current]"):
        nav.firstChild.setAttribute("aria-current", "location")
    nav.parentElement.hidden = not nav.firstChild


def file_list(doc):
    info = {f["name"]: f for f in doc.get("attachment_details", [])}
    if state.get("use_personal"):
        for saved in (state.get("personal") or {}).get("attachments", []):
            data = saved["data"]
            info[saved["name"]] = {"size": len(data) * 3 // 4 - data.count("=")}
    for name in selected("keep-files"):
        yield name, info.get(name, {}).get("size"), "keep-files"
    for index, file in enumerate(doc.get("intake", {}).get("files", [])):
        key = f"import-file-{index}"
        if item(key).checked:
            yield file["name"], file["size"], key
    for file in item("files").files:
        yield str(file.name), int(file.size), "files"


def draw_files():
    listing = item("draft-files")
    listing.replaceChildren()
    files = list(file_list(state["view"]))
    formats = office_attachments(name for name, _, _ in files)
    for name, size, key in files:
        row = dom_button("view", document)
        row.className = "file-row"
        row.dataset.field = key
        row.title = "添付の設定へ移動"
        badge = document.createElement("span")
        badge.className = "file-icon " + file_type(name)
        badge.setAttribute("aria-hidden", "true")
        row.appendChild(badge)
        text = document.createElement("span")
        text.className = "file-label"
        text.textContent = name
        if size is not None:
            amount = document.createElement("small")
            amount.textContent = (
                f"{size / 1024:,.1f}".removesuffix(".0") + " KB" if size >= 1024 else f"{size:,} B"
            )
            text.appendChild(amount)
        row.appendChild(text)
        if fmt := formats.get(name):
            pair = document.createElement("div")
            pair.className = "file-actions"
            pair.appendChild(row)
            edit = dom_button("view", document)
            edit.textContent = "編集"
            edit.title = "添付を残して、文継の取込画面で内容を確認"
            edit.setAttribute("aria-label", name + "を編集")
            edit.dataset.file = name
            edit.dataset.fmt = fmt
            pair.appendChild(edit)
            listing.appendChild(pair)
        else:
            listing.appendChild(row)
    listing.parentElement.hidden = not listing.firstChild


def jump_to_file(event):
    if button := event.target.closest("button[data-file]"):
        asyncio.ensure_future(prepare_office(button))
    elif row := event.target.closest("button[data-field]"):
        item(row.dataset.field).focus()


async def attachment_bytes(doc, name):
    for file in item("files").files:
        if str(file.name) == name:
            return Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
    for index, file in enumerate(doc.get("intake", {}).get("files", [])):
        if item(f"import-file-{index}").checked and file["name"] == name:
            return b64decode(file["data"], validate=True)
    if state.get("use_personal"):
        for saved in (state.get("personal") or {}).get("attachments", []):
            if saved["name"] == name:
                return b64decode(saved["data"], validate=True)
    return await fetch_attachment(request, doc["settings"]["id"], name, True, doc.get("id"))


async def prepare_office(button):
    field = item("office-file")
    if not field or state["busy"] or button.disabled:
        return
    name, fmt = str(button.dataset.file), str(button.dataset.fmt)
    if field.files.length and not window.confirm("確認中の取込ファイルを選び直しますか？"):
        return
    button.disabled = True
    try:
        raw = await attachment_bytes(state["view"], name)
        if not button.isConnected or not field.isConnected:
            return
        panel = item("office-panel")
        if panel.dataset.saving == "true" or panel.dataset.pending == "true":
            notify("編集中の変更を保存してから添付を開いてください。", True)
            return
        selected_file = DataTransfer.new()
        selected_file.items.add(File.new(to_js([raw]), name))
        field.files = selected_file.files
        field.dispatchEvent(Event.new("change"))
        open_office(fmt)
        field.focus()
    except CLIENT_ERRORS:
        if button.isConnected:
            notify("添付を開けませんでした。文書と選択したファイルを確認してください。", True)
    finally:
        button.disabled = False


async def cover_bytes(doc, name):
    (size,) = [size for title, size, _ in file_list(doc) if name == title]
    if not name.lower().endswith(".png") or not size or size > COVER_MAX_BYTES:
        raise ValueError
    return await attachment_bytes(doc, name)


def preview_cover():
    target = item("draft-cover")
    name = value("cover-attachment")
    target.hidden = not name
    target.replaceChildren()
    if not name:
        return
    status = document.createElement("p")
    status.setAttribute("role", "status")
    status.textContent = "カバー画像を読み込んでいます…"
    target.appendChild(status)

    async def display(doc):
        try:
            raw = await cover_bytes(doc, name)
            width = int.from_bytes(raw[16:20])
            height = int.from_bytes(raw[20:24])
            if (
                not raw.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
                or b"acTL" in raw
                or len(raw) > COVER_MAX_BYTES
                or max(width, height) > COVER_MAX_SIDE
                or not 0 < width * height <= COVER_MAX_PIXELS
            ):
                raise ValueError
            image = document.createElement("img")
            image.alt = ""
            image.src = "data:image/png;base64," + b64encode(raw).decode("ascii")
            await image.decode()
            if status.isConnected:
                status.replaceWith(image)
        except CLIENT_ERRORS:
            status.textContent = "カバーを表示できません。選択した添付と静止PNGのサイズを確認してください。"

    asyncio.ensure_future(display(state["view"]))


def update_editor(event=None):
    if not item("editor-paper"):
        return
    key = event.target.id if event else ""
    if not event or key == "title":
        if name := item("document-name"):
            name.textContent = value("title") or "新規文書"
    if not event or key == "body":
        lines = str(item("body").value).split("\n")
        if not item("body").hidden:
            source_view(lines)
        draw_outline(lines)
    if not event or key in ("keep-files", "files") or str(key).startswith("import-file-"):
        draw_files()
    if item("editor-layout").classList.contains("show-preview") and (
        key in ("cover-attachment", "keep-files", "files") or str(key).startswith("import-file-")
    ):
        preview_cover()


def set_preview(enabled, preview):
    panel = item("preview").parentElement
    item("editor-layout").classList.toggle("show-preview", enabled)
    item("edit-source").setAttribute("aria-pressed", str(not enabled).lower())
    item("edit-preview").setAttribute("aria-pressed", str(enabled).lower())
    item("rich-selection").hidden = True
    panel.open = enabled
    if enabled:
        preview_cover()
        preview(None)
    else:
        update_editor()


def show_source(_event):
    if not item("rich-body").hidden:
        item("rich-mode").click()
    set_preview(False, None)
    item("body").focus()


def toggle_preview(preview):
    enabled = not item("editor-layout").classList.contains("show-preview")
    if not enabled and not item("rich-body").hidden:
        if editable := item("rich-body").querySelector("[contenteditable]"):
            editable.focus()
    set_preview(enabled, preview)


def mount_editor():
    if not item("editor-paper"):
        return
    item("title").placeholder = "文書名を入力"
    update_editor()
    if fmt := state["view"].pop("start_office", None):
        open_office(fmt)
    if decode(state.get("url"))[2].get("mode") == "rich" and item("rich-body").hidden:
        item("rich-mode").click()


def switcher(editor, preview):
    asyncio.get_event_loop().call_soon(mount_editor)
    with t.div(classes="editor-switcher"):
        with t.div(classes="mode-switch", role="group", aria_label="下書きの表示"):
            view_button(
                "Markdown",
                t,
                id="edit-source",
                aria_pressed="true",
                on_click=show_source,
                render_label=lambda: face("code", "Markdown"),
            )
            view_button(
                "プレビュー",
                t,
                id="edit-preview",
                aria_pressed="false",
                on_click=lambda _: toggle_preview(preview),
                render_label=lambda: face("eye", "プレビュー"),
            )
        view_button(
            "整形編集",
            t,
            id="rich-mode",
            aria_label="整形編集",
            aria_controls="rich-body",
            aria_pressed="false",
            on_click=editor.toggle,
            render_label=mode_label,
        )


def mode_label():
    with t.span(classes="open-rich"):
        face("pen", "編集")
    with t.span(classes="close-rich"):
        face("code", "Markdown原文")


def draft_preview(preview, doc):
    with t.details(classes="draft-preview", on_toggle=preview):
        t.summary("保存前のプレビュー", id="preview")
        with t.div(classes="preview-intro"):
            t.figure(classes="reader-cover", id="draft-cover", hidden=True)
            landscape()
        t.div(id="preview-content")
        with t.div(classes="preview-meta"):
            byline(state, state["me"]["subject"], doc["settings"]["project"])
        if (plan := doc.get("publication_plan")) is not None:
            t.h4("公開申請の承認経路" if plan else "公開方法")
            if plan:
                with t.ol():
                    for stage in plan:
                        t.li(stage)
            else:
                t.p("「公開へ」から確定すると、承認なしですぐに公開されます。下書き保存では公開されません。")


def auxiliary():
    with t.aside(classes="draft-side"):
        with t.div(classes="reading-toc", hidden=True):
            t.h3("目次")
            t.nav(id="draft-outline", aria_label="下書きの目次", on_click=go_to_section)
        with t.div(classes="draft-attachments", hidden=True):
            t.h3("添付ファイル")
            t.div(id="draft-files", on_click=jump_to_file)
        office_shortcuts()


def open_office(fmt):
    panel = item("office-panel")
    item("office-format").value = fmt
    panel.open = True
    panel.querySelector("summary").focus()
    panel.scrollIntoView()


def office_shortcuts():
    with t.div(classes="office-shortcuts"):
        for label, fmt in (("Excel", "xlsx"), ("Word", "docx")):

            def shortcut(label=label, fmt=fmt):
                file_icon("document." + fmt)
                t(label)
                icon("right", 16)

            view_button(label, t, on_click=lambda _, fmt=fmt: open_office(fmt), render_label=shortcut)


def draw_draft_body(target, source, names):
    def append_piece(parent, kind, text=None):
        for tag in reversed(kind.split("_")):
            child = document.createElement(tag)
            parent.appendChild(child)
            parent = child
        if text is not None:
            parent.textContent = text
        return parent

    def append_inline(parent, kind, text, allow_links=True):
        parts = list(reader_ranges(text, names, external_href)) if allow_links and kind != "code" else []
        if not any(link_kind for _, link_kind, _, _ in parts):
            append_piece(parent, kind, text)
            return
        target = append_piece(parent, kind) if kind != "span" else parent
        for label, link_kind, href, _ in parts:
            if not link_kind:
                append_piece(target, "span", label)
                continue
            child = append_piece(target, "span")
            if link_kind == "attachment":
                child.setAttribute("class", "attachment-link")
                child.setAttribute("title", f"添付：{href}")
            else:
                child.setAttribute("title", href)
            for style, part in inline(label):
                append_piece(child, style, part)

    for tag, entries, raw in source_blocks(source):
        if tag == "table":
            wrapper = document.createElement("div")
            wrapper.className = "table-scroll"
            wrapper.tabIndex = 0
            table = document.createElement("table")
            wrapper.appendChild(table)
            target.appendChild(wrapper)
            for i, row in enumerate(entries):
                tr = document.createElement("tr")
                table.appendChild(tr)
                for cell in row:
                    td = document.createElement("td" if i else "th")
                    if not i:
                        td.scope = "col"
                    tr.appendChild(td)
                    for kind, text in cell:
                        append_inline(td, kind, text)
            continue
        node = document.createElement(tag)
        target.appendChild(node)
        for index, pieces in enumerate(entries if tag in ("ul", "ol") else [entries]):
            parent = document.createElement("li") if tag in ("ul", "ol") else node
            if parent != node:
                parent.dataset.listKind = list_kind(raw[index])
                node.appendChild(parent)
            for kind, text in pieces:
                append_inline(parent, kind, text, allow_links=tag != "pre")

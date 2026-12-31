"""文書のMarkdownを失わずにブラウザーの整形済み本文を編集する。"""

from components.document_editor import update_editor
from components.formatting import TEXT_ACTIONS, floating_toolbar, show_selection, toolbar
from components.ui import bubbles_options
from editor import combined_markup, encode_table_cell, inline, inline_link, list_kind, visual_blocks, visual_inline
from js import Event, document, window
from native_chart_ui import raw_chart
from native_inline_ui import InlineEditor
from native_inline_ui import render as render_native
from native_state import form_book, lookup, pending
from native_tables import CHART_MARKER, MARKER
from puepy import t
from pyodide.ffi import create_proxy

LABEL = "整形済み本文"


def reveal_editor_selection(event):
    viewport = event.currentTarget
    active = document.activeElement
    selection = window.getSelection()
    if (
        not active
        or not active.matches('#rich-body [contenteditable="true"]')
        or not window.matchMedia("(pointer: coarse)").matches
        or not selection.rangeCount
        or not active.contains(selection.focusNode)
    ):
        return
    span = selection.getRangeAt(0)
    bounds = span.getBoundingClientRect()
    top = viewport.offsetTop + 8
    bottom = viewport.offsetTop + viewport.height - 8
    if bounds.height > bottom - top:
        caret = span.cloneRange()
        caret.setStart(selection.focusNode, selection.focusOffset)
        caret.collapse(True)
        bounds = caret.getBoundingClientRect()
    if bounds.bottom > bottom:
        window.scrollBy(0, bounds.bottom - bottom)
    elif bounds.top < top:
        window.scrollBy(0, bounds.top - top)


if viewport := getattr(window, "visualViewport", None):
    viewport.addEventListener("resize", create_proxy(reveal_editor_selection))


def add(parent, tag, content=None, **attrs):
    node = document.createElement(tag)
    for key, value in attrs.items():
        node.setAttribute(key.replace("_", "-"), str(value))
    if content is not None:
        node.textContent = content
    parent.appendChild(node)
    return node


def append_rich_text(node, kind, content):
    if kind == "span":
        node.appendChild(document.createTextNode(content))
    else:
        for tag in reversed(kind.split("_")):
            node = add(node, tag)
        node.textContent = content


def render_inline(node, text):
    for kind, content, target in visual_inline(text):
        if kind == "link" or kind.startswith("link_"):
            link = add(node, "span", data_rich_link=target, title=target)
            outer = kind.removeprefix("link_") if kind != "link" else "span"
            for style, part in inline(content):
                append_rich_text(link, combined_markup(outer, style), part)
        else:
            append_rich_text(node, kind, content)


def read_inline(parent):
    parts = []
    for node in parent.childNodes:
        if node.nodeType == 3:
            parts.append(str(node.data))
        elif node.nodeType == 1:
            kind = str(node.tagName).lower()
            body = read_inline(node)
            if kind == "br":
                parts.append("\n")
                continue
            if kind in ("div", "p") and parts and not parts[-1].endswith("\n"):
                parts.append("\n")
            if kind == "span" and node.hasAttribute("data-rich-link"):
                target = str(node.getAttribute("data-rich-link"))
                body = inline_link(body, target) or f"[{body}](<{target}>)"
            if body and (kind in ("i", "em") or node.style.fontStyle == "italic"):
                body = "_" + body + "_"
            if body and (kind == "u" or "underline" in str(node.style.textDecoration)):
                body = "++" + body + "++"
            if body and kind == "code":
                body = "`" + body + "`"
            if body and (kind in ("b", "strong") or node.style.fontWeight in ("bold", "700")):
                body = "**" + body + "**"
            if body and (kind == "mark" or node.style.backgroundColor):
                body = "==" + body + "=="
            parts.append(body)
    return "".join(parts)


def read_block(block):
    kind = str(block.dataset.richBlock)
    if kind == "raw":
        if block.hasAttribute("data-native-marker"):
            return str(block.getAttribute("data-native-marker"))
        return str(block.textContent)
    if (
        block.hasAttribute("data-rich-blank")
        and block.childNodes.length == 1
        and block.firstChild.nodeName == "BR"
    ):
        return ""
    if kind == "table":
        output = []
        for i, row in enumerate(block.querySelectorAll("tr")):
            columns = [encode_table_cell(read_inline(cell)) for cell in row.cells]
            output.append("|" + "|".join(columns) + "|")
            if not i:
                output.append("|" + str(block.dataset.alignment) + "|")
        return "\n".join(output)
    text = read_inline(block).removesuffix("\n") if kind != "p" else read_inline(block)
    if kind == "list":
        return str(block.dataset.marker) + " " + text
    if kind.startswith("h"):
        return "#" * int(kind[1:]) + " " + text
    return text


def editable(node, label):
    node.setAttribute("contenteditable", "true")
    node.setAttribute("role", "textbox")
    node.setAttribute("aria-label", label)
    if label == LABEL:
        node.setAttribute("aria-multiline", "true")


def range_offset(node, boundary, index):
    prefix = document.createRange()
    prefix.selectNodeContents(node)
    prefix.setEnd(boundary, index)
    return len(str(prefix.toString()).encode("utf-16-le", "surrogatepass")) // 2


def text_boundary(node, offset):
    walker = document.createTreeWalker(node, window.NodeFilter.SHOW_TEXT)
    while child := walker.nextNode():
        if offset <= child.length:
            return child, offset
        offset -= child.length
    return None


def format_selection(active, block, span, *, caret=False):
    if span.collapsed and not caret:
        return None
    cell = list(block.querySelectorAll('[contenteditable="true"]')).index(active) if active != block else None
    return (
        active.tagName,
        str(active.textContent),
        cell,
        range_offset(active, span.startContainer, span.startOffset),
        range_offset(active, span.endContainer, span.endOffset),
    )


class RichEditor:
    def __init__(self):
        self.original = []
        self.current = []
        self.history = []
        self.position = -1
        self.saved_selection = None
        self.composing = False
        self.composition_snapshot = None
        self.native_inline = InlineEditor(self.announce)

    @property
    def source(self):
        return document.getElementById("body")

    @property
    def surface(self):
        return document.getElementById("rich-body")

    def announce(self, text):
        document.getElementById("rich-status").textContent = text

    def mount(self, source):
        self.surface.replaceChildren()
        self.original = []
        self.current = []
        self.saved_selection = None
        for kind, raw, content in visual_blocks(source):
            if kind == "raw" and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1])):
                node = add(self.surface, "div", data_rich_block="raw", data_native_marker=raw, tabindex=0)
                box = document.getElementById("native-book")
                render_native(node, table, str(box.dataset.nativeEnabled) == "true")
            elif (
                kind == "raw"
                and (match := CHART_MARKER.fullmatch(raw))
                and (book := form_book())
                and (chart := next((item for item in book.get("chart_views", []) if item["id"] == match[1]), None))
            ):
                node = add(
                    self.surface,
                    "div",
                    data_rich_block="raw",
                    data_native_marker=raw,
                    data_chart_editor=chart["id"],
                    tabindex=0,
                )
                raw_chart(node, book, chart)
            elif kind == "raw":
                node = add(
                    self.surface, "pre", raw, data_rich_block=kind, aria_label="原文の記法を保持", tabindex=0
                )
            elif kind == "blank":
                node = add(self.surface, "p", data_rich_block="p", data_rich_blank="true")
                editable(node, LABEL)
            elif kind == "table":
                node = add(self.surface, "div", data_rich_block=kind, data_alignment="|".join(content[0]))
                table = add(node, "table")
                for i, values in enumerate(content[1]):
                    self.add_cells(add(table, "tr"), values, header=not i)
            else:
                node = add(self.surface, "p" if kind == "list" else kind, data_rich_block=kind)
                editable(node, LABEL)
                if kind == "list":
                    node.dataset.marker = content[0]
                    node.dataset.listKind = list_kind(raw)
                    content = content[1]
                render_inline(node, content)
            node.dataset.richIndex = len(self.original)
            self.original.append((raw, read_block(node)))
            self.current.append(raw)

    @staticmethod
    def add_cells(row, values, header=False):
        for i, value in enumerate(values, 1):
            cell = add(row, "th" if header else "td")
            if header:
                cell.setAttribute("scope", "col")
            label = "表の見出し" if header else "表のセル"
            editable(cell, f"{label} {i}")
            render_inline(cell, value)

    def source_for(self, index, node):
        raw, previous = self.original[index]
        value = read_block(node)
        return raw if value == previous else value

    def apply(self, markdown, *, rebuild=False, remember=True):
        if remember and (self.position < 0 or markdown != self.history[self.position]):
            self.history = self.history[: self.position + 1][-79:] + [markdown]
            self.position = len(self.history) - 1
        document.querySelector("#rich-tools .redo").hidden = self.position + 1 >= len(self.history)
        if str(self.source.value) != markdown:
            self.source.value = markdown
            self.source.dispatchEvent(Event.new("input", bubbles_options()))
        if rebuild:
            self.mount(markdown)

    def toggle(self, event):
        if pending():
            self.announce("編集中のセルを確定または取り消してください。")
            return
        opening = self.surface.hidden
        self.surface.hidden = not opening
        self.source.hidden = opening
        document.querySelector('label[for="body"]').hidden = opening
        document.getElementById("rich-tools").hidden = not opening
        document.getElementById("rich-selection").hidden = True
        paper = document.getElementById("editor-paper")
        paper.parentElement.classList.remove("show-preview")
        document.getElementById("edit-preview").setAttribute("aria-pressed", "false")
        document.getElementById("edit-source").setAttribute("aria-pressed", str(not opening).lower())
        event.currentTarget.setAttribute("aria-label", "Markdown原文" if opening else "整形編集")
        event.currentTarget.setAttribute("aria-pressed", "true" if opening else "false")
        if opening:
            markdown = str(self.source.value)
            self.apply(markdown, rebuild=True)
            if node := self.surface.querySelector('[contenteditable="true"]'):
                node.focus()
            self.track_selection()
        else:
            update_editor()
            self.source.focus()
        preserved = opening and self.surface.querySelector('pre[data-rich-block="raw"]')
        self.announce("整形編集では未対応の記法を変更しません。原文で編集できます。" if preserved else "")

    def sync(self, event=None):
        if event and event.target.closest("[data-inline-table]"):
            return
        if self.composing or (event and getattr(event, "isComposing", False)):
            return
        active = self.editable_at(event.target) if event else None
        if active:
            block = active.closest("[data-rich-block]")
            index = int(block.dataset.richIndex)
            self.current[index] = self.source_for(index, block)
        else:
            self.current = [self.source_for(i, node) for i, node in enumerate(self.surface.children)]
        self.apply("\n".join(self.current))
        self.track_selection()

    def composition_start(self, event):
        if event.target.closest("[data-inline-table]"):
            self.native_inline.composing = True
            return
        self.composing = True
        self.composition_snapshot = None
        active = self.editable_at(event.target)
        if active:
            block = active.closest("[data-rich-block]")
            index = int(block.dataset.richIndex)
            selection = window.getSelection()
            saved = None
            if selection.rangeCount:
                span = selection.getRangeAt(0)
                if self.editable_at(span.startContainer) == active == self.editable_at(span.endContainer):
                    saved = format_selection(active, block, span, caret=True)
            self.composition_snapshot = (str(self.source.value), index, saved)

    def composition_end(self, event):
        if event.target.closest("[data-inline-table]"):
            self.native_inline.composing = False
            return
        self.composing = False
        snapshot = self.composition_snapshot
        self.composition_snapshot = None
        if snapshot is not None and event.data == "":
            # A cancelled native replacement may already have removed its selection.
            # The input handler deliberately did not commit intermediate IME text.
            markdown, index, saved = snapshot
            current = str(self.source.value)
            self.apply(current, rebuild=True, remember=False)
            if current != markdown or not saved or not self.restore_format_selection(index, saved):
                self.focus_block(index)
            return
        self.sync(event)

    def track_selection(self, _event=None):
        selection = window.getSelection()
        self.saved_selection = None
        block = None
        if selection.rangeCount:
            span = selection.getRangeAt(0)
            start = self.editable_at(span.startContainer)
            finish = self.editable_at(span.endContainer)
            if start and start == finish:
                self.saved_selection = span.cloneRange()
                block = start.closest("[data-rich-block]")
        document.querySelector('[data-command="new-row"]').hidden = not block or block.dataset.richBlock != "table"
        task = block.getAttribute("data-list-kind") if block else None
        control = document.querySelector('[data-command="tasks"]')
        control.setAttribute("aria-pressed", str(task in ("todo", "done")).lower())
        control.title = {"todo": "完了にする", "done": "未完了に戻す"}.get(task, "チェックリスト")
        show_selection(self.saved_selection)

    def editable_at(self, node):
        if node.nodeType == 3:
            node = node.parentElement
        if node and self.surface.contains(node):
            return node.closest('[contenteditable="true"]')
        return None

    def keep_selection(self, event):
        event.preventDefault()

    def selection(self):
        span = self.saved_selection
        if not span:
            return None
        active = self.editable_at(span.startContainer)
        if not active or active != self.editable_at(span.endContainer):
            return None
        active.focus()
        selection = window.getSelection()
        selection.removeAllRanges()
        selection.addRange(span)
        return active, span

    def format(self, action):
        def run(_event):
            if pending():
                self.announce("編集中のセルを確定または取り消してください。")
                return
            if self.composing:
                return
            for dropdown in document.querySelectorAll(".rich-tools details[open]"):
                dropdown.open = False
            current = self.selection()
            if not current:
                self.announce("本文を選んでから操作してください。")
                return
            active, span = current
            if action == "link":
                self.make_link(active, span)
            elif action in TEXT_ACTIONS:
                if span.collapsed:
                    self.announce("書式を付ける文字を選んでください。")
                    return
                document.execCommand(action, False, "#ffea9d" if action == "hiliteColor" else None)
                if action == "hiliteColor":
                    for node in active.querySelectorAll('[style*="background-color"]'):
                        node.style.backgroundColor = "var(--highlight)"
            else:
                self.structure(active, action)
            self.sync()

        return run

    def make_link(self, active, span):
        links = [node for node in active.querySelectorAll("[data-rich-link]") if span.intersectsNode(node)]
        link = links[0] if len(links) == 1 else None
        if links:
            # 編集対象は既存リンク一個。隣接本文や別リンクにまたがる範囲を入れ子にしない。
            bounds = document.createRange()
            if link:
                bounds.selectNodeContents(link)
            if (
                not link
                or range_offset(active, span.startContainer, span.startOffset)
                < range_offset(active, bounds.startContainer, bounds.startOffset)
                or range_offset(active, span.endContainer, span.endOffset)
                > range_offset(active, bounds.endContainer, bounds.endOffset)
            ):
                self.announce("既存のリンクと本文をまたいで変更できません。リンク内の文字を選んでください。")
                return
        content = read_inline(link) if link else read_inline(span.cloneContents())
        if not content:
            self.announce("リンクにする文字を選んでください。")
            return
        address = window.prompt(
            "リンク先の https://、http:// または ./添付ファイル名を入力",
            str(link.getAttribute("data-rich-link")) if link else "",
        )
        if address is None:
            return
        if not inline_link(content, str(address)):
            self.announce("リンク先を確認してください。リンクは変更していません。")
            return
        node = link or document.createElement("span")
        node.setAttribute("data-rich-link", str(address))
        node.setAttribute("title", str(address))
        if not link:
            node.appendChild(span.extractContents())
            span.insertNode(node)
            span.selectNodeContents(node)

    def structure(self, active, action):
        block = active.closest("[data-rich-block]")
        kind = str(block.dataset.richBlock)
        if kind == "table":
            if action == "new-row":
                table = block.querySelector("table")
                self.add_cells(add(table, "tr"), [""] * table.rows.item(0).cells.length)
            else:
                self.announce("表のセルでは文字の書式と行の追加を変更できます。")
            return
        rows = list(self.surface.children)
        index = rows.index(block)
        source = [self.source_for(i, node) for i, node in enumerate(rows)]
        if action == "table":
            source[index + 1 : index + 1] = ["|項目|内容|", "|---|---|", "|入力|入力|"]
            focus = index + 1
        elif action == "new-row":
            self.announce("行を追加する表のセルを選んでください。")
            return
        else:
            checklist = "- [x] " if block.getAttribute("data-list-kind") == "todo" else "- [ ] "
            marker = {"p": "", "h2": "## ", "h3": "### ", "list": "- ", "number": "1. ", "tasks": checklist}[
                action
            ]
            body = read_inline(active)
            if action != "p" and "\n" in body:
                self.announce("書式を変える行を一行ずつ選んでください。")
                return
            source[index] = marker + body
            focus = index
        self.apply("\n".join(source), rebuild=True)
        self.focus_block(focus)

    def focus_block(self, index):
        rows = self.surface.children
        block = rows.item(min(index, rows.length - 1))
        if block and (node := self.editable_at(block) or block.querySelector('[contenteditable="true"]')):
            node.focus()
            self.track_selection()

    def restore_format_selection(self, index, saved):
        tag, text, cell, first, last = saved
        block = self.surface.children.item(index)
        if not block:
            return False
        nodes = block.querySelectorAll('[contenteditable="true"]')
        node = self.editable_at(block) if cell is None else nodes.item(cell)
        if not node or node.tagName != tag or str(node.textContent) != text:
            return False
        start, end = text_boundary(node, first), text_boundary(node, last)
        if not start or not end:
            return False
        span = document.createRange()
        span.setStart(*start)
        span.setEnd(*end)
        node.focus()
        selection = window.getSelection()
        selection.removeAllRanges()
        selection.addRange(span)
        self.track_selection()
        return True

    def history_action(self, offset):
        def run(_event):
            if pending():
                self.announce("編集中のセルを確定または取り消してください。")
                return
            target = self.position + offset
            if not self.composing and 0 <= target < len(self.history):
                current = self.selection()
                block = current[0].closest("[data-rich-block]") if current else None
                index = int(block.dataset.richIndex) if block else 0
                saved = format_selection(current[0], block, current[1]) if current else None
                self.position = target
                self.apply(self.history[target], rebuild=True, remember=False)
                if not saved or not self.restore_format_selection(index, saved):
                    self.focus_block(index)

        return run

    def before_input(self, event):
        if event.target.closest("[data-inline-table]"):
            return
        target = self.editable_at(event.target)
        kind = str(event.inputType)
        if kind in ("historyUndo", "historyRedo"):
            event.preventDefault()
            self.history_action(-1 if kind == "historyUndo" else 1)(event)
        elif kind in ("insertParagraph", "insertLineBreak") and target and target.tagName not in ("P",):
            event.preventDefault()

    def selection_toolbar_keydown(self, event):
        if not event.isComposing and event.key == "Escape" and self.selection():
            event.preventDefault()
            event.stopPropagation()

    def keydown(self, event):
        if self.native_inline.key(event):
            return
        if self.composing or event.isComposing:
            return
        key = str(event.key).lower()
        if key == "f10" and event.altKey and not (event.ctrlKey or event.metaKey or event.shiftKey):
            self.track_selection()
            toolbar = document.getElementById("rich-selection")
            if not toolbar.hidden:
                event.preventDefault()
                toolbar.querySelector("button").focus()
            return
        if not (event.ctrlKey or event.metaKey) or event.altKey:
            return
        if key in ("z", "y"):
            event.preventDefault()
            self.history_action(1 if key == "y" or event.shiftKey else -1)(event)

    def plaintext(self, event):
        if event.target.closest("[data-inline-table]"):
            return
        event.preventDefault()
        data = event.clipboardData
        if not data or self.composing:
            return
        value = str(data.getData("text/plain"))
        if value:
            document.execCommand("insertText", False, value)


def rich_controls(editor):
    toolbar(editor)
    floating_toolbar(editor)
    t.p(id="rich-status", role="status")
    t.div(
        id="rich-body",
        classes="rich-body",
        hidden=True,
        aria_keyshortcuts="Alt+F10",
        on_input=editor.sync,
        on_click=editor.native_inline.click,
        on_beforeinput=editor.before_input,
        on_keydown=editor.keydown,
        on_keyup=editor.track_selection,
        on_pointerup=editor.track_selection,
        on_paste=editor.plaintext,
        on_drop=editor.keep_selection,
        on_compositionstart=editor.composition_start,
        on_compositionend=editor.composition_end,
    )

    return editor

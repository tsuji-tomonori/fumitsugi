"""取り込みの選択内容を編集中の画面だけに保持する。"""

from base64 import b64encode

from editor_contract import IMPORT_LIMITS
from js import Uint8Array, document
from markdown_import import attachment_spans, check_files, missing_links, name_key, outline
from puepy import t
from pyodide.ffi import JsException
from ui import button, state, value


def file_bytes(buffer):
    return Uint8Array.new(buffer).to_py().tobytes()


class IntakeFile:
    def __init__(self, file):
        self.file = file
        self.name = str(file.name)
        self.size = int(file.size)
        self.data = None
        self.problem = ""

    async def read(self):
        if self.data is not None:
            return
        try:
            raw = file_bytes(await self.file.arrayBuffer())
        except JsException:
            self.problem = "読み込めません。再試行するか、このファイルを選び直してください。"
            return
        if len(raw) != self.size:
            self.problem = "サイズが選択時と異なります。このファイルを選び直してください。"
            return
        self.data = raw
        self.problem = ""


def file_list(value):
    return [value.item(i) for i in range(value.length)]


def draw_failures(problems):
    target = document.getElementById("import-errors")
    target.replaceChildren()
    if not problems:
        return
    listing = document.createElement("ul")
    for name, error in problems:
        item = document.createElement("li")
        item.textContent = f"{name}：{error}"
        listing.appendChild(item)
    target.appendChild(listing)


def import_form(start, parse_sections):
    files = []
    pending = {}

    def descriptors():
        return [(file.name, file.size) for file in files]

    def read_failures():
        return [(file.name, file.problem) for file in files if file.problem]

    def refresh():
        target = document.getElementById("import-queue")
        target.replaceChildren()
        for index, file in enumerate(files):
            row = document.createElement("li")
            caption = f"{file.name}（{file.size:,}バイト）"
            if file.data is not None:
                caption += " 読み込み済み"
            row.append(document.createTextNode(caption + " "))
            action = document.createElement("button")
            action.type = "button"
            action.textContent = "外す"
            action.setAttribute("aria-label", f"{file.name}（{index + 1}件目）を外す")
            action.dataset.intakeRemove = str(index)
            row.appendChild(action)
            target.appendChild(row)
        draw_failures(check_files(descriptors(), IMPORT_LIMITS) + read_failures() if files else [])
        if files:
            state["dirty"] = True
            target.closest("[data-edit]").setAttribute("data-dirty", "true")

    def choose(event):
        field = event.currentTarget
        if not state["busy"]:
            files.extend(IntakeFile(file) for file in file_list(field.files))
            refresh()
        field.value = ""

    def remove(event):
        if not state["busy"] and (action := event.target.closest("[data-intake-remove]")):
            files.pop(int(action.dataset.intakeRemove))
            refresh()
            document.getElementById("import-files").focus()

    def drag(event):
        event.preventDefault()
        event.currentTarget.dataset.dropActive = "true"
        event.dataTransfer.dropEffect = "copy"

    def leave(event):
        event.currentTarget.removeAttribute("data-drop-active")

    def drop(event):
        event.preventDefault()
        leave(event)
        if not state["busy"]:
            files.extend(IntakeFile(file) for file in file_list(event.dataTransfer.files))
            refresh()

    def refuse(problems):
        draw_failures(problems)
        document.getElementById("import-errors").focus()
        raise ValueError("取り込み内容を確認してください。選択したファイルは保持しています。")

    async def apply():
        project = value("project")
        if not project:
            document.getElementById("project").focus()
            raise ValueError("取り込み先のプロジェクトを選択してください。")
        if errors := check_files(descriptors(), IMPORT_LIMITS):
            refuse(errors + read_failures())
        for file in files:
            await file.read()
        refresh()
        if errors := read_failures():
            refuse(errors)
        source = next(file for file in files if name_key(file.name).endswith(".md"))
        attachments = [file for file in files if file is not source]
        try:
            title, body = outline(source.data.decode("utf-8-sig"), parse_sections, IMPORT_LIMITS)
        except UnicodeDecodeError:
            refuse([(source.name, "UTF-8のMarkdownを選んでください。")])
        except ValueError as exc:
            refuse([(source.name, str(exc))])
        if errors := missing_links(body, [file.name for file in attachments]):
            refuse(errors)
        prepared = [
            {"name": file.name, "size": file.size, "data": b64encode(file.data).decode()} for file in attachments
        ]
        await start(project, {"title": title, "body": body, "files": prepared}, pending)

    with t.div(
        id="markdown-import",
        classes="panel import-zone",
        on_dragover=drag,
        on_dragleave=leave,
        on_drop=drop,
        role="group",
        aria_label="Markdownと添付の取り込み",
    ):
        t.h3("文書の取り込み")
        t.p(
            "上で選んだプロジェクトに、Markdownと添付をまとめてドロップできます。取り込んだ内容は保存前に編集できます。"
        )
        t.label("ファイルを選択", for_="import-files")
        t.input(type="file", id="import-files", multiple=True, on_change=choose)
        t.ul(id="import-queue", on_click=remove, aria_label="選択中のファイル")
        t.div(id="import-errors", role="alert", tabindex="-1")
        button("取り込んで編集", apply)


def imported_files(doc):
    intake = doc.get("intake", {})
    return [
        file
        for index, file in enumerate(intake.get("files", []))
        if document.getElementById(f"import-file-{index}").checked
    ]


def draw_imported_files(intake):
    if not intake.get("files"):
        return
    with t.fieldset(classes="imported-attachments"):
        t.legend("取り込む添付")
        for index, file in enumerate(intake["files"]):
            name, size = file["name"], file["size"]
            with t.label(for_=f"import-file-{index}"):
                t.input(type="checkbox", id=f"import-file-{index}", checked=True)
                t.span(f" {name}（{size:,}バイト）")


def draw_attachment_inline(kind, text, doc, work, download):
    parts = list(attachment_spans(text, doc["attachments"])) if kind == "span" else []
    if not any(target for _, _, target in parts):
        return False
    for tag, label, target in parts:
        if target:
            button(label, download, doc["document"], target, work, doc.get("id"), style="attachment-link")
        else:
            getattr(t, tag)(label)
    return True

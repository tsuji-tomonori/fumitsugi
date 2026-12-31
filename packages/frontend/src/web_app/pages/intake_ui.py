"""取り込みの選択内容を編集中の画面だけに保持する。"""

from base64 import b64encode

from actions.markdown_import import FileProblem, check_files, linked_file_problems, name_key, outline
from components.controls import dom_button
from components.ui import button, notify, state, value
from components.visuals import face, file_icon, file_type, icon
from editor_contract import IMPORT_LIMITS
from js import Uint8Array, document
from puepy import t
from pyodide.ffi import JsException

CHECK_SELECTION = "取り込み内容を確認してください。選択したファイルは保持しています。"


def file_bytes(buffer):
    return Uint8Array.new(buffer).to_py().tobytes()


class IntakeFile:
    def __init__(self, file):
        self.file = file
        self.name = str(file.name)
        self.size = int(file.size)
        self.data = None
        self.parsed_body = None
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
    """取り込みエラーを対象行と関連付け、最初の該当行を返す。"""
    target = document.getElementById("import-errors")
    chooser = document.getElementById("import-files")
    chooser.removeAttribute("aria-describedby")
    queue = document.getElementById("import-queue")
    for warning in queue.querySelectorAll("[data-import-warning]"):
        row = warning.parentElement
        row.removeAttribute("tabindex")
        row.removeAttribute("aria-describedby")
        row.querySelector("button").removeAttribute("aria-describedby")
        warning.remove()
    target.replaceChildren()
    if not problems:
        return None
    listing = document.createElement("ul")
    descriptions = {}
    additions = []
    for number, problem in enumerate(problems):
        item = document.createElement("li")
        item.id = f"import-problem-{number}"
        item.textContent = f"{problem.name}：{problem.message}"
        listing.appendChild(item)
        if problem.choose:
            additions.append(str(item.id))
        if problem.index is not None:
            descriptions.setdefault(problem.index, []).append(str(item.id))
    target.appendChild(listing)
    if additions:
        chooser.setAttribute("aria-describedby", " ".join(additions))
    first = None
    for index, ids in descriptions.items():
        row = document.getElementById(f"import-queue-item-{index}")
        row.tabIndex = -1
        row.setAttribute("aria-describedby", " ".join(ids))
        row.querySelector("button").setAttribute("aria-describedby", " ".join(ids))
        warning = document.createElement("strong")
        warning.setAttribute("data-import-warning", "")
        warning.textContent = "要確認"
        row.prepend(warning)
        if first is None:
            first = row
    return chooser if first is None and additions else first


def update_destination(event):
    if event.target.id == "project":
        selected = event.target.selectedOptions.item(0)
        document.getElementById("import-destination").textContent = selected.textContent if selected else "未選択"


def import_form(start, parse_sections, pending):
    files = []

    def descriptors():
        return [(file.name, file.size) for file in files]

    def read_failures():
        return [FileProblem(file.name, file.problem, index) for index, file in enumerate(files) if file.problem]

    def link_failures():
        sources = [(index, file) for index, file in enumerate(files) if name_key(file.name).endswith(".md")]
        if len(sources) != 1 or sources[0][1].parsed_body is None:
            return []
        index, source = sources[0]
        return linked_file_problems(source.parsed_body, [file.name for file in files if file is not source], index)

    def refresh():
        target = document.getElementById("import-queue")
        target.replaceChildren()
        for index, file in enumerate(files):
            row = document.createElement("li")
            row.id = f"import-queue-item-{index}"
            caption = f"{file.name}（{file.size:,}バイト）"
            if file.data is not None:
                caption += " 読み込み済み"
            badge = document.createElement("span")
            badge.className = "file-icon " + file_type(file.name)
            badge.setAttribute("aria-hidden", "true")
            row.appendChild(badge)
            label = document.createElement("span")
            label.className = "file-label"
            label.textContent = file.name
            note = document.createElement("small")
            note.textContent = caption[len(file.name) :]
            label.appendChild(note)
            row.appendChild(label)
            if file.data is not None:
                row.dataset.ready = "true"
            action = dom_button("danger", document)
            action.textContent = "外す"
            action.setAttribute("aria-label", f"{file.name}（{index + 1}件目）を外す")
            action.dataset.intakeRemove = str(index)
            row.appendChild(action)
            target.appendChild(row)
        problems = check_files(descriptors(), IMPORT_LIMITS) + read_failures() + link_failures() if files else []
        draw_failures(problems)
        if not problems and state.get("message") == CHECK_SELECTION:
            notify("")
        progress = document.getElementById("import-progress")
        progress.hidden = not files
        if files:
            progress.max = len(files)
            progress.value = sum(file.data is not None for file in files)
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
        if event.type == "drop" or not event.currentTarget.contains(event.relatedTarget):
            event.currentTarget.removeAttribute("data-drop-active")

    def drop(event):
        event.preventDefault()
        leave(event)
        if not state["busy"]:
            files.extend(IntakeFile(file) for file in file_list(event.dataTransfer.files))
            refresh()

    def refuse(problems):
        target = draw_failures(problems) or document.getElementById("import-errors")
        target.focus()
        raise ValueError(CHECK_SELECTION)

    async def apply():
        project = value("project")
        if not project:
            document.getElementById("project").focus()
            raise ValueError("取り込み先のプロジェクトを選択してください。")
        if errors := check_files(descriptors(), IMPORT_LIMITS):
            refuse(errors + read_failures() + link_failures())
        for file in files:
            await file.read()
            refresh()
        if errors := read_failures():
            refuse(errors)
        source_index = next(index for index, file in enumerate(files) if name_key(file.name).endswith(".md"))
        source = files[source_index]
        attachments = [file for file in files if file is not source]
        try:
            title, body = outline(source.data.decode("utf-8-sig"), parse_sections, IMPORT_LIMITS)
        except UnicodeDecodeError:
            refuse([FileProblem(source.name, "UTF-8のMarkdownを選んでください。", source_index)])
        except ValueError as exc:
            refuse([FileProblem(source.name, str(exc), source_index)])
        source.parsed_body = body
        if errors := link_failures():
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
        with t.p(classes="import-path"):
            t.span("全社共有　/　")
            t.strong(state["projects"][0]["name"], id="import-destination", aria_live="polite")
        with t.div(classes="drop-area"):
            with t.div(classes="drop-icon"):
                icon("upload", 42)
            t.p("ここにファイルをドロップ", classes="drop-prompt")
            t.ul(id="import-queue", on_click=remove, aria_label="選択中のファイル")
            t.progress(id="import-progress", hidden=True, aria_label="読み込みの進捗")
            with t.div(classes="import-picker"):
                with t.label(for_="import-files"):
                    face("folder", "ファイルを選択")
                t.input(type="file", id="import-files", multiple=True, on_change=choose)
        t.small("Markdown と添付をまとめて選択し、保存前に文書名・本文・添付を確認できます。")
        t.div(id="import-errors", role="alert", tabindex="-1")
        button("取り込んで編集", apply, style="primary", validate="details.create")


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


def blank_options(create_doc, pending):
    with t.div(classes="empty-create"):
        button(
            "執筆を始める",
            create_doc,
            pending,
            style="primary",
            validate="details.create",
            cancel=True,
            render_label=lambda: face("pen", "執筆を始める"),
        )
        t.h3("Excel・Word で作成")
        for name, fmt in (("Excel ブック", "xlsx"), ("Word 文書", "docx")):

            def label(name=name, fmt=fmt):
                file_icon("new." + fmt)
                t(name)
                icon("right", 18)

            button(name, create_doc, pending, fmt, style="file-row", validate="details.create", render_label=label)

"""取り込みの選択内容を編集中の画面だけに保持する。"""

from editor_contract import IMPORT_LIMITS
from js import Uint8Array, document
from markdown_import import attachment_spans, check_files, missing_links, name_key, outline
from puepy import t
from ui import button, state, value


def file_bytes(buffer):
    return Uint8Array.new(buffer).to_py().tobytes()


def describe(files):
    return [(str(file.name), int(file.size)) for file in files]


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

    def refresh():
        target = document.getElementById("import-queue")
        target.replaceChildren()
        for index, (name, size) in enumerate(describe(files)):
            row = document.createElement("li")
            row.append(document.createTextNode(f"{name}（{size:,}バイト） "))
            action = document.createElement("button")
            action.type = "button"
            action.textContent = "外す"
            action.setAttribute("aria-label", f"{name}（{index + 1}件目）を外す")
            action.dataset.intakeRemove = str(index)
            row.appendChild(action)
            target.appendChild(row)
        draw_failures(check_files(describe(files), IMPORT_LIMITS) if files else [])
        if files:
            state["dirty"] = True
            target.closest("[data-edit]").setAttribute("data-dirty", "true")

    def choose(event):
        field = event.currentTarget
        if not state["busy"]:
            files.extend(file_list(field.files))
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
            files.extend(file_list(event.dataTransfer.files))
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
        if errors := check_files(describe(files), IMPORT_LIMITS):
            refuse(errors)
        source = next(file for file in files if name_key(str(file.name)).endswith(".md"))
        attachments = [file for file in files if not name_key(str(file.name)).endswith(".md")]
        try:
            text = file_bytes(await source.arrayBuffer()).decode("utf-8-sig")
            title, body = outline(text, parse_sections, IMPORT_LIMITS)
        except UnicodeDecodeError:
            refuse([(str(source.name), "UTF-8のMarkdownを選んでください。")])
        except ValueError as exc:
            refuse([(str(source.name), str(exc))])
        if errors := missing_links(body, [str(file.name) for file in attachments]):
            refuse(errors)
        await start(project, {"title": title, "body": body, "files": attachments}, pending)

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
        for index, (name, size) in enumerate(describe(intake["files"])):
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

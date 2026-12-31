"""Word本文のキーボード操作、貼り付け、校正と読み上げ。"""

import asyncio
from html import escape

import components.office_grid as office_grid
from components.controls import view_button
from components.office_view import add, node, option, target, value
from components.ui import browser, t


def marks(event=None):
    paper = node("paper")
    enabled = node("marks").checked
    for row in paper.querySelectorAll(".office-page button"):
        annotation = row.querySelector(".office-marks")
        if annotation:
            annotation.remove()
        if enabled:
            text = row.querySelector("span:not(.office-line)")
            if text:
                body = (
                    str(text.textContent)
                    .replace(" ", "·")
                    .replace("　", "□")
                    .replace("\t", "→")
                    .replace("\n", "↵")
                )
                notice = add(row, "small", body + "¶", "office-marks")
                notice.setAttribute("aria-hidden", "true")


def zoom(event=None):
    node("paper").style.zoom = str(int(value("body-zoom")) / 100)
    node("scale").textContent = value("body-zoom") + "%"


def reading(view):
    lines = []
    for row in view["rows"]:
        index = int(row["target"])
        prefix = "見出し" + str(row["level"]) + "　" if row["level"] else ""
        lines.append(prefix + row["text"])
        for fig in view["illustrations"]:
            if fig["position"].startswith(f"段落{index}　"):
                lines.append("図　" + (fig["alt"] or fig["text"] or "説明なし"))
        for formula in view["equations"]:
            if formula["paragraph"] == index:
                lines.append("数式　" + "、".join(formula["leaves"]))
        for item in view["footnotes"]:
            if item["paragraph"] == index:
                lines.append(item["label"] + item["number"] + "　" + item["text"])
    return "\n".join(lines)


def stop(editor):
    if getattr(editor, "speaking", False):
        browser.speechSynthesis.cancel()
        editor.speaking = False


def speak(editor):
    stop(editor)
    text = reading(editor.view)
    panel = node("reading")
    panel.hidden = False
    panel.textContent = text
    panel.focus()
    if hasattr(browser, "speechSynthesis") and len(text) <= 10000:
        synth = browser.speechSynthesis
        for voice in synth.getVoices():
            if voice.localService and str(voice.lang).startswith("ja"):
                speech = browser.SpeechSynthesisUtterance.new(text)
                speech.voice = voice
                speech.lang = voice.lang
                synth.speak(speech)
                editor.speaking = True
                editor.status("表示中の本文を端末の音声で読み上げています。")
                return
    editor.status("端末の日本語音声が使えないか、1万文字を超えるため読み上げ用の本文を表示しました。")


def refresh(editor):
    stop(editor)
    node("reading").textContent = ""
    node("reading").hidden = True
    excel = "sheets" in editor.view
    node("word-tools").hidden = excel
    form_panel(editor.view)
    if excel:
        node("paper").style.zoom = "1"
    else:
        marks()
        zoom()


def controls(editor):
    def end_reading(_event):
        stop(editor)
        node("reading").hidden = True

    with t.div(id="office-word-tools", hidden=True):
        with t.div(classes="row"):
            with t.label():
                t.input(id="office-marks", type="checkbox", on_change=marks)
                t.span("編集記号を表示")
            t.label("本文の倍率", for_="office-body-zoom")
            t.input(
                type="range", id="office-body-zoom", min="75", max="200", step="25", value="100", on_input=zoom
            )
            t.span("100%", id="office-scale")
            view_button("読み上げ", t, id="office-speak", on_click=lambda e: speak(editor))
            view_button("読み上げを終了", t, id="office-stop", on_click=end_reading)
        t.small("Ctrl＋F で検索、F7 で校正、Ctrl＋P で印刷確認。本文の段落を選ぶと矢印キーで移動できます。")
        t.pre(id="office-reading", hidden=True, tabindex="0", aria_label="読み上げ用本文", role="document")


def shortcut(editor, event):
    if "sheets" in editor.view or editor.dirty or editor.busy:
        return False
    key = str(event.key).lower()
    action = "proofread" if key == "f7" else ""
    if event.ctrlKey or event.metaKey:
        action = {"f": "replace", "h": "replace", "p": "printPreview"}.get(key, "")
    if not action:
        return False
    event.preventDefault()
    editor.select(action, "*")
    if action == "replace":
        node("option-old").focus()
    else:
        asyncio.ensure_future(editor.perform("analyze"))
    return True


def edit(editor, event):
    item = event.target.closest('[data-office-kind="cell"], [data-office-kind="paragraph"]')
    if not item or editor.busy or editor.composing or getattr(event, "isComposing", False):
        return
    event.preventDefault()
    if value("operation") != item.dataset.officeKind or value("target") != item.dataset.officeTarget:
        editor.pick(event)
        if editor.dirty:
            return
    field = node("value")
    field.focus()
    if not editor.dirty:
        end = len(str(field.value).encode("utf-16-le")) // 2
        field.setSelectionRange(end, end)


def move(editor, event):
    if event.key == "F2":
        edit(editor, event)
        return
    if "sheets" in editor.view:
        office_grid.move(editor, event)
        return
    if editor.busy or editor.dirty or editor.composing:
        return
    key = event.key
    if key not in ("ArrowUp", "ArrowDown", "Home", "End"):
        return
    buttons = list(node("paper").querySelectorAll(".office-page:not([hidden]) button:not([hidden])"))
    item = event.target.closest("[data-office-target]")
    if item not in buttons:
        return
    event.preventDefault()
    i = buttons.index(item)
    j = {"ArrowUp": max(0, i - 1), "ArrowDown": min(len(buttons) - 1, i + 1), "Home": 0, "End": len(buttons) - 1}[
        key
    ]
    buttons[j].focus()
    editor.select("paragraph", str(buttons[j].dataset.officeTarget))


def copy(editor, event):
    if "sheets" in editor.view:
        office_grid.copy(editor, event)
        return
    target = event.target.closest('[data-office-kind="paragraph"]')
    if not target or not browser.getSelection().isCollapsed:
        return
    row = editor.rows[str(target.dataset.officeTarget)]
    html = browser.document.createElement("p")
    source = target.querySelector("span:not(.office-line)")
    if row.get("segments") and source:
        for item in source.querySelectorAll("span,ruby"):
            span = browser.document.createElement("span")
            span.textContent = item.firstChild.textContent if item.firstChild else ""
            span.style.cssText = item.style.cssText
            html.appendChild(span)
    markup = (
        browser.XMLSerializer.new().serializeToString(html)
        if html.childElementCount
        else "<p>" + escape(row["text"]) + "</p>"
    )
    event.preventDefault()
    event.clipboardData.setData("text/plain", row["text"])
    event.clipboardData.setData("text/html", markup)
    editor.status("選択段落をテキストとHTMLの書式でコピーしました。")


def paste(editor, event):
    if "sheets" in editor.view:
        office_grid.paste(editor, event)
        return
    item = event.target.closest('[data-office-kind="paragraph"]')
    if not item or editor.busy or editor.dirty:
        return
    event.preventDefault()
    text = str(event.clipboardData.getData("text/plain"))
    if not 0 < len(text) <= 32767:
        editor.status("貼り付ける範囲を確認してください。")
        return
    markup = str(event.clipboardData.getData("text/html"))
    editor.select("wordPaste", str(item.dataset.officeTarget))
    node("value").value = text
    if 0 < len(markup) <= 32767:
        editor.rich_clipboard = (value("value"), markup)
        node("option-mode").value = "source"
    editor.pending(True)
    editor.status("貼り付けの書式と挿入位置を選んでください。")
    node("option-mode").focus()


def suggestions(editor, data, payload):
    editor.proof = payload["change"]
    for item in data["suggestions"]:
        line = add(node("analysis"), "div", style="office-proof")
        name = "段落" + item["target"] + "　" + item["kind"] + "　" + item["context"] + " → " + item["new"]
        add(line, "span", name)
        for action, label in (("apply", "反映"), ("ignore", "無視")):
            button = target(line, item, name + "を" + label, label, "proofChange")
            button.dataset.officeAction = action
            button.dataset.proof = item["key"]


def choose(editor, item):
    if item.dataset.officeKind == "control":
        field = next(row for row in editor.view["controls"] if row["target"] == str(item.dataset.officeTarget))
        prepare(field)
    if item.dataset.officeKind == "proofChange":
        node("option-key").value = item.dataset.proof
        node("option-scope").value = editor.proof["target"]
        node("value").value = editor.proof["value"]
        editor.pending(True)
        editor.status("候補への操作を確認し、保存してください。")


def form_panel(view):
    root = node("inputs")
    root.replaceChildren()
    root.hidden = not view.get("controls") and view.get("restriction", "制限なし") == "制限なし"
    if root.hidden:
        return
    info = view["template"]
    add(root, "strong", info["title"] or "申請書・編集制限")
    if info["version"]:
        add(root, "span", "　第" + info["version"] + "版")
    note = "編集制限　" + view["restriction"]
    if view["exceptions"]:
        note += "　例外は段落" + "、".join(map(str, view["exceptions"]))
    add(root, "p", note)
    for field in view["controls"]:
        line = add(root, "div", style="office-proof")
        name = field["label"] + ("（必須）" if field["required"] else "")
        kind = "controlImage" if field["kind"] == "picture" else "control"
        caption = field["value"] or field["prompt"]
        if field["kind"] == "checkbox":
            caption = "選択済み" if caption == "1" else "未選択"
        label = add(line, "span")
        add(label, "b", name + "　")
        add(label, "small", field["target"] + "・" + field["type"] + "　" + field["lock"])
        add(line, "span", caption)
        if field["error"]:
            add(line, "small", field["error"], "required")
        if field["editable"]:
            target(line, field, field["label"] + "に記入", "記入", kind)


def prepare(field):
    kind = field["kind"]
    node("value").value = field["value"]
    if kind not in {"dropDownList", "checkbox", "date"}:
        node("value").placeholder = field["prompt"]
        node("value-label").textContent = field["label"] + ("（改行区切り）" if kind == "repeatingSection" else "")
        return
    group = node("substitute")
    group.hidden = False
    node("value-box").hidden = True
    node("options").hidden = True
    add(group, "label", field["label"]).htmlFor = "office-typed"
    if kind == "dropDownList":
        item = add(group, "select")
        option(item, "", field["prompt"])
        for name in field["choices"]:
            option(item, name, name)
        item.value = field["value"]
    else:
        item = add(group, "input")
        item.type = kind
        if kind == "date":
            item.value = field["value"]
        else:
            item.checked = field["value"] == "1"
    item.id = "office-typed"


def accept_input(item):
    if item.id == "office-typed":
        node("value").value = str(int(item.checked)) if item.type == "checkbox" else str(item.value)

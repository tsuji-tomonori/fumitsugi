"""Wordの表示に用いる書式と、数値欄に結びつくルーラー。"""

import re

from components.ui import browser

ALIGN = {"left": "left", "right": "right", "center": "center", "both": "justify", "distribute": "justify"}
DECORATIONS = {"double": "double", "dotted": "dotted", "dash": "dashed", "wave": "wavy"}
MARKERS = {
    "yellow": "#fff383",
    "green": "#95f892",
    "cyan": "#70f0ff",
    "magenta": "#ff95ee",
    "blue": "#6585ff",
    "red": "#ff7069",
    "lightGray": "#cbd2d8",
}
RULERS = {"left": "左", "right": "右", "firstLine": "字下げ", "hanging": "ぶら下げ", "tabs": "タブ"}


def layout(event):
    browser.document.getElementById("office-paper").classList.toggle(
        "office-continuous", event.target.value == "continuous"
    )


def zoom(event):
    browser.document.getElementById("office-pages").style.setProperty(
        "--office-zoom", str(int(event.target.value) / 100)
    )


def length(value, factor=20, low=-72, high=288):
    try:
        return str(min(high, max(low, float(str(value)) / factor))) + "pt"
    except ValueError:
        return ""


def decorate(span, options):
    css = span.style
    if "size" in options:
        css.fontSize = length(options["size"], 1, 6, 96)
    if "spacing" in options:
        css.letterSpacing = length(options["spacing"], 20, -6, 36)
    if "b" in options:
        css.fontWeight = "700" if options["b"] else "400"
    if options.get("i"):
        css.fontStyle = "italic"
    if options.get("vertAlign") in {"subscript", "superscript"}:
        css.verticalAlign = "sub" if options["vertAlign"] == "subscript" else "super"
        css.fontSize = "smaller"
    families = [options.get(k, "") for k in ("ascii", "eastAsia")]
    css.fontFamily = ", ".join('"' + f + '"' for f in families if re.fullmatch(r"[\w .-]{1,63}", f))
    lines = []
    if options.get("strike"):
        lines.append("line-through")
    if (kind := options.get("u")) and kind != "none":
        lines.append("underline")
        css.textDecorationStyle = DECORATIONS.get(kind, "solid")
    css.textDecorationLine = " ".join(lines)
    for key, property_name in (("color", "color"), ("shading", "background-color")):
        if re.fullmatch("[A-Fa-f0-9]{6}", str(options.get(key, ""))):
            css.setProperty(property_name, "#" + options[key])
    if options.get("highlight") in MARKERS:
        css.backgroundColor = MARKERS[options["highlight"]]
    if options.get("border") in {"single", "double", "dashed", "dotted"}:
        css.border = "1px " + (options["border"] if options["border"] != "single" else "solid")
    if options.get("em") in {"dot", "comma", "circle", "underDot"}:
        css.textEmphasisStyle = "open circle" if options["em"] == "circle" else "filled dot"
        if options["em"] == "underDot":
            css.textEmphasisPosition = "under right"


def paragraph(button, item, style, add):
    part = add(button, "span", "", style)
    data = item.get("layout", {})
    part.style.flex = "1"
    part.style.minWidth = "0"
    part.style.textAlign = ALIGN.get(data.get("jc"), "start")
    if item.get("vertical"):
        part.style.writingMode = "vertical-rl"
        part.style.maxHeight = "22rem"
    for key, name in (
        ("before", "margin-top"),
        ("after", "margin-bottom"),
        ("left", "padding-left"),
        ("right", "padding-right"),
    ):
        if key in data:
            part.style.setProperty(name, length(data[key], 20, 0, 144))
    if "hanging" in data:
        part.style.textIndent = "-" + length(data["hanging"], 20, 0, 144)
    elif "firstLine" in data:
        part.style.textIndent = length(data["firstLine"])
    if "line" in data:
        if data.get("lineRule") in {"exact", "atLeast"}:
            part.style.lineHeight = length(data["line"], 20, 8, 144)
        elif str(data["line"]).isdigit():
            part.style.lineHeight = str(min(5, max(1, int(data["line"]) / 240)))
    for segment in item.get("segments", []):
        span = add(part, "ruby" if segment.get("ruby") else "span", segment["text"])
        if segment.get("ruby"):
            add(span, "rt", segment["ruby"])
        if segment["style"].get("vertical"):
            span.style.textCombineUpright = "all"
        decorate(span, segment["style"])
    if not item.get("segments"):
        part.textContent = item["text"] or "　"


def ruler(group, key, label, add):
    if key not in RULERS:
        return
    slider = browser.document.createElement("input")
    slider.setAttribute("aria-label", label + "のルーラー")
    slider.type = "range"
    slider.min = "0"
    slider.max = "432"
    slider.step = "3"
    slider.value = "0"
    slider.dataset.ruler = key
    group.appendChild(slider)
    add(group, "small", "0　　　　　216　　　　　432 pt", "office-ruler")


def synchronize(target, node):
    if node("operation").value != "paragraphFormat":
        return
    if key := target.getAttribute("data-ruler"):
        field = node("option-" + str(key))
        if key == "tabs":
            fields = str(field.value).split("/")
            field.value = str(target.value) + ("/" + "/".join(fields[1:]) if len(fields) > 1 else "/left/dot")
        else:
            field.value = target.value
    elif target.getAttribute("data-option") in RULERS:
        slider = target.parentElement.querySelector("[data-ruler]")
        slider.value = str(target.value).split("/")[0] or "0"


def navigation(root, view, add, target):
    root.replaceChildren()
    root.hidden = not view.get("chapters") and not view.get("links")
    if root.hidden:
        return
    add(root, "summary", "章・参照先へ移動")
    for entry in view.get("chapters", []):
        row = add(root, "div", style="office-chapter")
        row.style.paddingInlineStart = str((entry["level"] - 1) * 0.7) + "rem"
        name = (entry["number"] + " " + entry["label"]).strip()
        key = entry["target"]
        heading = target(row, entry, "段落" + key + "　" + name, name or "段落" + key, "navigate")
        heading.dataset.end = str(entry["end"])
        if int(key) < entry["end"]:
            fold = target(row, entry, name + "の折り畳み", "折り畳む", "fold")
            fold.setAttribute("aria-expanded", "true")
            fold.dataset.end = str(entry["end"])
        for action, label in (("move", "移動"), ("copy", "複製")):
            button = target(row, entry, name + "を" + label, label, "chapter")
            button.dataset.officeAction = action
    for link in view.get("links", []):
        text = f"段落{link['paragraph']}　{link['kind']}　{link['label']}"
        if link["target"]:
            target(root, {"target": str(link["target"])}, text, text, "navigate")
        else:
            add(root, "p", text)


def fold(button, node):
    opening = button.getAttribute("aria-expanded") == "false"
    button.setAttribute("aria-expanded", "true" if opening else "false")
    button.textContent = "折り畳む" if opening else "開く"
    collapsed = [
        (int(item.dataset.officeTarget), int(item.dataset.end))
        for item in node("navigation").querySelectorAll('[aria-expanded="false"]')
    ]
    for item in node("navigation").querySelectorAll("[data-end][data-office-kind=navigate]"):
        item.parentElement.hidden = any(a < int(item.dataset.officeTarget) <= b for a, b in collapsed)
    for row in node("paper").querySelectorAll("[data-office-target]"):
        row.hidden = any(a < int(row.dataset.officeTarget) <= b for a, b in collapsed)
    for page in node("paper").querySelectorAll(".office-page"):
        page.hidden = not page.querySelector("[data-office-target]:not([hidden])")


def tables(root, data, add, target):
    for info in data:
        caption = "Word表 " + str(info["index"])
        if "reason" in info:
            add(root, "p", caption + "　" + info["reason"])
            continue
        outer = add(root, "details")
        add(
            outer,
            "summary",
            caption + f"　{info['total']}行 {len(info['widths'])}列" + ("（入れ子）" if info["nested"] else ""),
        )
        table = add(outer, "table", style="office-doc-table")
        add(table, "caption", caption + "　表示中の段落を含む行")
        for entry in info["rows"]:
            row = add(table, "tr")
            for cell in entry["cells"]:
                tc = add(row, "th" if entry["header"] else "td")
                tc.rowSpan = cell["rows"]
                tc.colSpan = cell["cols"]
                button = target(
                    tc, cell, cell["target"] + "　" + cell["value"], cell["value"] or "空白", "tableText"
                )
                if cell["vertical"] in {"tbRl", "tbRlV"}:
                    button.style.writingMode = "vertical-rl"
                if re.fullmatch("[0-9A-Fa-f]{6}", str(cell["shade"])):
                    button.style.backgroundColor = "#" + cell["shade"]
                    button.style.color = "#111" if int(cell["shade"][2:4], 16) > 136 else "#fff"


def math_node(parent, kind, text=""):
    node = browser.document.createElementNS("http://www.w3.org/1998/Math/MathML", kind)
    if text:
        node.textContent = text
    parent.appendChild(node)
    return node


def formula(parent, expression):
    kind, *parts = expression
    root = math_node(parent, "math")
    root.setAttribute("display", "block")
    if kind == "matrix":
        math_node(root, "mo", "[")
        table = math_node(root, "mtable")
        for cells in parts[0]:
            row = math_node(table, "mtr")
            for word in cells:
                math_node(math_node(row, "mtd"), "mtext", word)
        math_node(root, "mo", "]")
    elif kind == "nary":
        child = math_node(root, "munderover" if parts[0] == "∑" else "msubsup")
        math_node(child, "mo", parts[0])
        math_node(child, "mi", parts[1])
        math_node(child, "mi", parts[2])
        math_node(root, "mi", parts[3])
    elif kind == "rad":
        node = math_node(root, "mroot" if parts[0] else "msqrt")
        math_node(node, "mi", parts[1])
        if parts[0]:
            math_node(node, "mn", parts[0])
    else:
        node = math_node(
            root, {"f": "mfrac", "sSub": "msub", "sSup": "msup", "sSubSup": "msubsup"}.get(kind, "mrow")
        )
        for term in parts:
            math_node(node, "mn" if term.isdigit() else "mi", term)


def references(parent, view, add, target):
    info = view["bibliography"]
    if info:
        add(parent, "strong", "文書内の出典（" + info["style"] + "）")
        add(parent, "small", "引用は簡易表示です。最終的な引用形式はWordでフィールドを更新して確認してください。")
        for entry in info["sources"]:
            label = f"{entry['target']}　{entry['title']}（{entry['author']}、{entry['year']}）"
            target(parent, entry, label, label, "bibliography")
        for entry in info["citations"]:
            title = f"段落{entry['target']}　{entry['tag']}　{entry['display']}"
            target(parent, entry, title, title, "cite").dataset.citation = entry["tag"]
    for item in view["equations"]:
        panel = add(parent, "section", style="office-figure")
        label = f"数式{item['target']}　段落{item['paragraph']}"
        add(panel, "strong", label)
        if item["formula"]:
            formula(panel, item["formula"])
        else:
            add(panel, "small", "表示対象外の構造を保持しています。")
        for i, part in enumerate(item["leaves"], 1):
            button = target(panel, item, label + f"の要素{i}を編集", f"{i}　{part}", "mathPart")
            button.dataset.element = str(i)
        if item["formula"]:
            target(panel, item, label + "の画像化を確認", "画像化を確認", "mathPicture")


def populate(button, view, node):
    key = str(button.dataset.officeTarget)
    kind = str(button.dataset.officeKind)
    if kind == "bibliography":
        found = next(item for item in view["bibliography"]["sources"] if item["target"] == key)
        node("value").value = found["title"]
        for prop in ("author", "year", "pages"):
            node("option-" + prop).value = found[prop]
    elif kind == "cite":
        node("value").value = button.dataset.citation
        node("option-action").value = "remove"
    elif kind == "mathPart":
        index = int(button.dataset.element)
        found = next(item for item in view["equations"] if item["target"] == key)
        node("option-item").value = str(index)
        node("value").value = found["leaves"][index - 1]
    elif kind == "editFootnote":
        found = next(item for item in view["footnotes"] if item["target"] == key)
        node("value").value = found["text"]

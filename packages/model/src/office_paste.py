"""クリップボードのHTMLから文字、結合と許可した書式だけを取り出す。"""

import re

from lxml import etree as xml

from packages.model.src.office_elements import integer


def fragment(markup, tag):
    if not 0 < len(markup) <= 32767:
        raise ValueError("貼り付ける内容を小さくしてください。")
    root = xml.fromstring(
        markup.encode("utf-8"), xml.HTMLParser(no_network=True, encoding="utf-8", remove_comments=True)
    )
    if root is None or any(
        t.tag in {"script", "object", "iframe", "link", "embed", "svg", "img", "form", "video", "audio"}
        for t in root.iter()
    ):
        raise ValueError("画像やリンク先を取得せず、テキストで貼り付けてください。")
    nodes = root.findall(".//" + tag)
    if len(nodes) != 1:
        raise ValueError("貼り付ける範囲を一つにしてください。")
    css = {}
    for style in root.iter("style"):
        for name, code in re.findall(r"\.([a-zA-Z0-9_-]{1,64})\s*\{([^{}]+)\}", style.text or ""):
            css[name] = code
    return nodes[0], css


def font_styles(element, options):
    css = options.get(element.get("class", ""), "") + ";" + element.get("style", "")
    attrs = {}
    for declaration in css.split(";"):
        prop, _, value = declaration.partition(":")
        prop = prop.strip().lower()
        value = value.strip().lower()
        if rgb := re.fullmatch(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)", value):
            channels = [int(v) for v in rgb.groups()]
            if max(channels) <= 255:
                value = "#" + bytes(channels).hex()
        if prop in {"color", "background", "background-color"} and re.fullmatch(r"#[0-9a-f]{6}", value):
            attrs["color" if prop == "color" else "fill"] = value[1:].upper()
        if prop == "font-weight" and value in {"bold", "700", "800", "900"}:
            attrs["b"] = "1"
        if prop == "font-style" and value == "italic":
            attrs["i"] = "1"
        if prop == "font-size" and re.fullmatch(r"\d{1,3}(\.\d+)?pt", value):
            attrs["sz"] = value[:-2]
        if prop == "text-align" and value in {"left", "right", "center", "justify"}:
            attrs["horizontal"] = value
        if prop == "font-family":
            name = value.split(",")[0].strip("\"' ")
            if re.fullmatch(r"[\w -]{1,31}", name):
                attrs["name"] = name
    if element.tag in ("b", "strong"):
        attrs["b"] = "1"
    if element.tag in ("i", "em"):
        attrs["i"] = "1"
    return attrs


def excel_table(markup):
    table, styles = fragment(markup, "table")
    cells: dict[tuple[int, int], tuple[str, str, dict[str, str], int, int]] = {}
    for i, row in enumerate(table.iter("tr")):
        col = 0
        for cell in row:
            if cell.tag not in ("td", "th"):
                continue
            while (i, col) in cells:
                col += 1
            w = integer(cell.get("colspan", "1"), 1, 5000)
            h = integer(cell.get("rowspan", "1"), 1, 5000)
            if w * h + len(cells) > 5000:
                raise ValueError("貼り付けるセルは5,000件までです。")
            for a in range(i, i + h):
                for b in range(col, col + w):
                    if (a, b) in cells:
                        raise ValueError("結合範囲が重なっています。")
                    cells[a, b] = ("", "", {}, 0, 0)
            text = "".join(cell.itertext()).replace("\xa0", " ")
            formula = cell.get("x:fmla", "")
            value = cell.get("x:num") or text
            cells[i, col] = (value, formula, font_styles(cell, styles), h, w)
            col += w
    if not cells:
        raise ValueError("表のセルがありません。")
    return cells

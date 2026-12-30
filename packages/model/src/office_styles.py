"""共有の書式は参照元を残し、選択範囲に差分だけを適用する。"""

import colorsys
import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src.office_create import address, bounds, child
from packages.model.src.office_elements import (
    WORKSHEET,
    choice,
    color,
    dimension,
    discard,
    integer,
    limited,
    ordered,
)
from packages.model.src.office_package import SHEET, local, q

STYLE_ORDER = "numFmts fonts fills borders cellStyleXfs cellXfs cellStyles dxfs tableStyles colors extLst".split()
FONT_ORDER = list[str](
    "b i strike condense extend outline shadow u vertAlign sz color name family charset scheme".split()
)
XF_ORDER = "alignment protection extLst".split()
BORDER_ORDER = "start end left right top bottom diagonal vertical horizontal".split()
BORDER_TYPES = "none thin medium dashed dotted thick double hair mediumDashed dashDot mediumDashDot dashDotDot mediumDashDotDot slantDashDot".split()
COLOR_WORDS = {
    "black": "000000",
    "blue": "0000FF",
    "cyan": "00FFFF",
    "green": "008000",
    "magenta": "FF00FF",
    "red": "FF0000",
    "white": "FFFFFF",
    "yellow": "FFFF00",
    "赤": "FF0000",
    "青": "0000FF",
}
THEME = "lt1 dk1 lt2 dk2 accent1 accent2 accent3 accent4 accent5 accent6 hlink folHlink".split()
DEFAULT_XF = dict(numFmtId="0", fontId="0", fillId="0", borderId="0")


def style_sheet(book):
    pkg = book.pkg
    paths = pkg.targets(pkg.main, "styles")
    if paths:
        return pkg.edit(paths[0])
    root = xml.Element(q(book.x, "styleSheet"), nsmap={None: book.x})
    font = child(child(root, "fonts", count=1), "font")
    child(font, "sz", val=11)
    child(font, "name", val="Calibri")
    fills = child(root, "fills", count=2)
    for pattern in ("none", "gray125"):
        child(child(fills, "fill"), "patternFill", patternType=pattern)
    border = child(child(root, "borders", count=1), "border")
    for edge in BORDER_ORDER[2:7]:
        child(border, edge)
    child(child(root, "cellStyleXfs", count=1), "xf", **DEFAULT_XF)
    child(child(root, "cellXfs", count=1), "xf", xfId=0, **DEFAULT_XF)
    child(child(root, "cellStyles", count=1), "cellStyle", name="Normal", xfId=0, builtinId=0)
    path = pkg.main.rpartition("/")[0] + "/styles.xml"
    pkg.attach(pkg.main, path, root, SHEET + "styles+xml", "styles")
    return root


def styles_of(book):
    paths = book.pkg.targets(book.pkg.main, "styles")
    return book.pkg.trees[paths[0]] if paths else None


def xf_for(book, cell):
    styles = styles_of(book)
    if styles is None:
        return None
    index = int(cell.get("s", "0")) if cell is not None else 0
    xfs = styles.find("{*}cellXfs")
    if xfs is None or not 0 <= index < len(xfs):
        raise ValueError("セルの書式番号が見つかりません。")
    return xfs[index]


def protection(book, key):
    if book.sheets[key[0]] not in book.pkg.protected:
        return False, False
    xf = xf_for(book, book.cells.get(key))
    if xf is None:
        return True, False
    item = xf.find("{*}protection")
    if item is None or xf.get("applyProtection") in {"false", "0"}:
        root = styles_of(book)
        base = root.find("{*}cellStyleXfs") if root is not None else None
        if base is not None:
            item = base[int(xf.get("xfId", "0"))].find("{*}protection")
    if item is None:
        return True, False
    return item.get("locked", "1") not in {"false", "0"}, item.get("hidden") in {"1", "true"}


def register(nodes, element):
    for i, candidate in enumerate(nodes):
        if (
            candidate.attrib == element.attrib
            and len(candidate) == len(element)
            and xml.tostring(candidate, method="c14n", exclusive=True)
            == xml.tostring(element, method="c14n", exclusive=True)
        ):
            return str(i)
    index = len(nodes)
    if index >= 64000:
        raise ValueError("書式数の上限に到達しました。")
    nodes.append(element)
    nodes.set("count", str(index + 1))
    return str(index)


def format_id(book, root, fmt):
    limited(fmt)
    found = next((i for i, code in book.formats.items() if code == fmt), None)
    if fmt == "General" or found is not None:
        return str(found or 0)
    if (
        len(re.findall(r'"[^"]*"|[^";]*;', fmt)) > 16
        or fmt.count('"') % 2
        or len(re.sub(r'"[^"]*"|\\.', "", fmt).split(";")) > 4
    ):
        raise ValueError("書式は正・負・ゼロ・文字列の4区分までです。")
    formats = ordered(root, "numFmts", STYLE_ORDER)
    index = max([163] + [int(f.attrib["numFmtId"]) for f in formats]) + 1
    child(formats, "numFmt", numFmtId=index, formatCode=fmt)
    formats.set("count", str(len(formats)))
    book.formats[index] = fmt
    return str(index)


def shade(parent, tag, code, tint="0"):
    if code.startswith("theme"):
        return child(parent, tag, theme=integer(code[5:], 0, 11), tint=dimension(tint, -1, 1))
    return child(parent, tag, rgb="FF" + color(code))


def modify_font(root, xf, opts):
    fonts = root.find("{*}fonts")
    font = deepcopy(fonts[int(xf.get("fontId", "0"))])
    for key in ("name", "sz", "b", "i", "color"):
        if key not in opts:
            continue
        discard(font, key)
        if key == "color":
            shade(font, "color", opts[key], opts.get("tint", "0"))
        elif key == "name":
            discard(font, "scheme")
            child(font, key, val=limited(opts[key], 31))
        elif key == "sz":
            child(font, key, val=dimension(opts[key], 1, 409))
        else:
            child(font, key, val=integer(opts[key], 0, 1))
    font[:] = sorted(font, key=lambda n: FONT_ORDER.index(local(n)) if local(n) in FONT_ORDER else len(FONT_ORDER))
    xf.set("fontId", register(fonts, font))
    xf.set("applyFont", "1")


def modify_border(root, xf, opts):
    borders = root.find("{*}borders")
    border = deepcopy(borders[int(xf.get("borderId", "0"))])
    for edge in ("left", "right", "top", "bottom", "diagonal"):
        key = "diagonal" if edge == "diagonal" else "border"
        if key not in opts:
            continue
        entry = ordered(border, edge, BORDER_ORDER)
        entry.clear()
        if edge == "diagonal":
            mode = choice(opts["diagonal"], ("up", "down", "both", "none"))
            border.set("diagonalUp", str(int(mode in {"up", "both"})))
            border.set("diagonalDown", str(int(mode in {"down", "both"})))
            if mode == "none":
                continue
        entry.set("style", choice(opts.get("border", "thin"), BORDER_TYPES))
        shade(entry, "color", opts.get("line", "222222"))
    xf.set("borderId", register(borders, border))
    xf.set("applyBorder", "1")


def modify_style(book, root, style, fmt, opts):
    formats = root.find("{*}cellXfs")
    xf = deepcopy(formats[style])
    if "base" in opts:
        bases = root.find("{*}cellStyleXfs")
        index = integer(opts["base"], 0, len(bases) - 1)
        xf = deepcopy(bases[index])
        xf.set("xfId", str(index))
    if fmt:
        xf.set("numFmtId", format_id(book, root, fmt))
        xf.set("applyNumberFormat", "1")
    if {"name", "sz", "b", "i", "color"} & opts.keys():
        modify_font(root, xf, opts)
    if "fill" in opts:
        fills = root.find("{*}fills")
        fill = xml.Element(q(book.x, "fill"))
        pattern = child(fill, "patternFill", patternType="solid")
        shade(pattern, "fgColor", opts["fill"], opts.get("tint", "0"))
        xf.set("fillId", register(fills, fill))
        xf.set("applyFill", "1")
    if {"diagonal", "border"} & opts.keys():
        modify_border(root, xf, opts)
    for key in ("wrapText", "shrinkToFit", "textRotation", "horizontal"):
        if key in opts:
            align = ordered(xf, "alignment", XF_ORDER)
            if key == "horizontal":
                val = choice(opts[key], ("left", "right", "center", "general", "justify", "distributed", "fill"))
            elif key == "textRotation":
                val = "255" if opts[key] == "255" else str(integer(opts[key], 0, 180))
            else:
                val = str(integer(opts[key], 0, 1))
            align.set(key, val)
            xf.set("applyAlignment", "1")
    for key in ("locked", "hidden"):
        if key in opts:
            prop = ordered(xf, "protection", XF_ORDER)
            prop.set(key, str(integer(opts[key], 0, 1)))
            xf.set("applyProtection", "1")
    return register(formats, xf)


def format_cells(book, sheet, area, fmt, opts):
    root = style_sheet(book)
    top, left, bottom, right = bounds(area, 5000)
    mapping = {}
    for r in range(top, bottom + 1):
        for c in range(left, right + 1):
            cell = book.ensure_cell((sheet, address(r, c)))
            old = int(cell.get("s", "0"))
            if old not in mapping:
                mapping[old] = modify_style(book, root, old, fmt, opts)
            cell.set("s", mapping[old])


def merge(book, sheet, area, mode):
    top, left, bottom, right = bounds(area, 5000)
    if top == bottom and left == right:
        raise ValueError("結合する複数セルを指定してください。")
    root = book.pkg.edit(book.sheets[sheet])
    holder = ordered(root, "mergeCells", WORKSHEET)
    for existing in holder:
        t, first_col, b, r = bounds(existing.attrib["ref"])
        if (t, first_col, b, r) == (top, left, bottom, right) and mode == "split":
            holder.remove(existing)
            if len(holder):
                holder.set("count", str(len(holder)))
            else:
                root.remove(holder)
            return
        if t <= bottom and b >= top and first_col <= right and r >= left:
            raise ValueError("ほかの結合範囲と重なります。")
    if mode != "merge":
        raise ValueError("解除する範囲がありません。")
    for r in range(top, bottom + 1):
        for c in range(left, right + 1):
            key = sheet, address(r, c)
            if (r, c) != (top, left) and (key in book.values or key in book.formulas):
                raise ValueError("結合で失う値や式があります。左上以外のセルを確認してください。")
    for tab, ref, _, _ in book.tables.values():
        t, first_col, b, r = bounds(ref)
        if tab == sheet and t <= bottom and b >= top and first_col <= right and r >= left:
            raise ValueError("テーブル内のセルを結合できません。")
    child(holder, "mergeCell", ref=address(top, left) + ":" + address(bottom, right))
    holder.set("count", str(len(holder)))


def rgb(book, element):
    if element is None:
        return ""
    if "rgb" in element.attrib:
        code = element.attrib["rgb"][-6:]
    elif "theme" in element.attrib:
        slot = THEME[integer(element.attrib["theme"], 0, 11)]
        paths = book.pkg.targets(book.pkg.main, "theme")
        if paths:
            theme = book.pkg.trees[paths[0]].find(".//{*}clrScheme/{*}" + slot)
            if theme is not None and len(theme):
                code = theme[0].get("lastClr", theme[0].get("val", ""))
            else:
                return ""
        else:
            return ""
    else:
        return ""
    if not re.fullmatch("[0-9A-Fa-f]{6}", code):
        return ""
    tint = float(dimension(element.get("tint", "0"), -1, 1))
    channels = [int(code[i : i + 2], 16) for i in (0, 2, 4)]
    h, light, s = colorsys.rgb_to_hls(channels[0] / 255, channels[1] / 255, channels[2] / 255)
    scaled = light * (1 - abs(tint)) + max(0, tint)
    return "#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb(h, scaled, s))


def appearance(book, key, code, item):
    styles = styles_of(book)
    cell = book.cells.get(key)
    result = {}
    if styles is not None and cell is not None and (fmt := xf_for(book, cell)) is not None:
        font = styles.find("{*}fonts")[int(fmt.get("fontId", "0"))]
        fill = styles.find("{*}fills")[int(fmt.get("fillId", "0"))]
        result["color"] = rgb(book, font.find("{*}color"))
        result["fill"] = rgb(book, fill.find("{*}patternFill/{*}fgColor"))
        for kind in ("b", "i"):
            marker = font.find("{*}" + kind)
            if marker is not None:
                result[kind] = marker.get("val", "1") not in {"0", "false"}
        align = fmt.find("{*}alignment")
        if align is not None:
            result["wrap"] = align.get("wrapText") in {"true", "1"}
            result["vertical"] = align.get("textRotation") == "255"
            result["shrink"] = align.get("shrinkToFit") in {"true", "1"}
        border = styles.find("{*}borders")[int(fmt.get("borderId", "0"))]
        result["diagonal"] = (
            "up" if border.get("diagonalUp") == "1" else "down" if border.get("diagonalDown") == "1" else ""
        )
    if item[0] == "number":
        sections = code.split(";")
        index = 2 if item[1] == 0 and len(sections) > 2 else 1 if item[1] < 0 and len(sections) > 1 else 0
        if (found := re.match(r"^\[([^\]]+)\]", sections[index])) and found[1].lower() in COLOR_WORDS:
            result["color"] = "#" + COLOR_WORDS[found[1].lower()]
    return {k: v for k, v in result.items() if v}

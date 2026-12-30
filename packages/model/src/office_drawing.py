"""セルのアンカー、重なり順と図形を保つ。"""

import base64
from binascii import Error
from struct import unpack_from

from lxml import etree as xml

from packages.model.src.office_book import positions
from packages.model.src.office_create import address, bounds, child, quoted
from packages.model.src.office_elements import WORKSHEET, choice, color, integer, limited, ordered, part_name
from packages.model.src.office_formula import BLANK, Expression
from packages.model.src.office_package import PREFIX, STRICT, local, q

XDR = "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
ANCHORS = {
    "twoCell": "セルに追従して移動・拡縮",
    "oneCell": "セルに追従して移動",
    "absolute": "位置と大きさを固定",
}
SHAPES = {
    "rect": "四角",
    "ellipse": "楕円",
    "roundRect": "角丸",
    "rightArrow": "矢印",
    "line": "直線",
    "textbox": "テキストボックス",
    "picture": "画像",
}
LAYER = {"": "変更しない", "front": "最前面", "back": "最背面", "forward": "一つ前へ", "backward": "一つ後ろへ"}


def sub(node, ns, tag, **attrs):
    item = xml.SubElement(node, q(ns, tag))
    item.attrib.update({k: str(v) for k, v in attrs.items()})
    return item


def image_header(text):
    try:
        raw = base64.b64decode(text, validate=True)
    except Error as exc:
        raise ValueError("画像のデータを読み取れません。") from exc
    if len(raw) < 24 or len(raw) > 1000000:
        raise ValueError("画像の容量を確認してください。")
    if raw[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" and raw.endswith(b"IEND\xaeB\x60\x82"):
        w, h = unpack_from(">II", raw, 16)
        if w and h and w * h <= 16000000:
            return "png", raw, w, h
    if raw.startswith(b"\xff\xd8\xff") and raw.endswith(b"\xff\xd9"):
        index = 2
        while index + 9 < len(raw) and raw[index] == 255:
            length = int.from_bytes(raw[index + 2 : index + 4], "big")
            if length < 2:
                break
            if raw[index + 1] in (192, 193, 194):
                h, w = unpack_from(">HH", raw, index + 5)
                if w and h and w * h <= 16000000:
                    return "jpeg", raw, w, h
                break
            index += 2 + length
    raise ValueError("1,600万画素以内のPNGまたはJPEGを指定してください。")


def image_data(text):
    return image_header(text)[:2]


def picture_link(pkg, path, value):
    extension, raw = image_data(value)
    name = part_name(pkg, "media/", "image", extension)
    return pkg.attach_image(path, name, raw, "image/" + extension)


def drawing(book, sheet):
    pkg = book.pkg
    source = book.sheets[sheet]
    found = pkg.targets(source, "drawing")
    if found:
        return found[0], pkg.edit(found[0])
    xdr = STRICT + "drawingml/spreadsheetDrawing" if pkg.strict else XDR
    root = xml.Element(q(xdr, "wsDr"), nsmap={"xdr": xdr, "a": pkg.namespaces["a"], "r": pkg.namespaces["r"]})
    path = part_name(pkg, "drawings/", "drawing")
    ref = pkg.attach(source, path, root, PREFIX + "drawing+xml", "drawing")
    ordered(pkg.edit(source), "drawing", WORKSHEET).set(book.rid, ref)
    return path, root


def marker(element, row, col):
    for key, value in (("col", col), ("colOff", 0), ("row", row), ("rowOff", 0)):
        child(element, key).text = str(value)


def reposition(anchor, area):
    top, left, bottom, right = bounds(area, 1048576 * 16384)
    start = anchor.find("{*}from")
    if start is None:
        raise ValueError("絶対位置からのアンカー変換は未検証です。")
    start.clear()
    marker(start, top - 1, left - 1)
    end = anchor.find("{*}to")
    if end is not None:
        end.clear()
        marker(end, bottom, right)


def current_position(node):
    origin = node.find("{*}from")
    if origin is None:
        return "固定位置"
    start = address(int(origin.findtext("{*}row")) + 1, int(origin.findtext("{*}col")) + 1)
    to = node.find("{*}to")
    if to is None:
        return start
    row = int(to.findtext("{*}row")) + int(to.findtext("{*}rowOff") != "0")
    col = int(to.findtext("{*}col")) + int(to.findtext("{*}colOff") != "0")
    return start + ":" + address(max(1, row), max(1, col))


def anchor_at(root, area, mode):
    anchor = child(root, "twoCellAnchor", editAs=choice(mode, ANCHORS))
    child(anchor, "from")
    child(anchor, "to")
    reposition(anchor, area)
    return anchor


def layer(node, mode):
    choice(mode, LAYER)
    parent = node.getparent()
    index = parent.index(node)
    if mode:
        at = {"front": len(parent) - 1, "back": 0, "forward": index + 1, "backward": max(0, index - 1)}[mode]
        parent.remove(node)
        parent.insert(at, node)


def drawing_id(root):
    return max([0] + [int(n.get("id", "0")) for n in root.iter("{*}cNvPr")]) + 1


def properties(book, parent, ns, preset, options):
    a = book.pkg.namespaces["a"]
    props = sub(parent, ns, "spPr")
    if "rotation" in options:
        sub(props, a, "xfrm", rot=integer(options["rotation"], -360, 360) * 60000)
    sub(sub(props, a, "prstGeom", prst=preset), a, "avLst")
    if "fill" in options:
        sub(sub(props, a, "solidFill"), a, "srgbClr", val=color(options["fill"]))
    if "line" in options:
        sub(sub(sub(props, a, "ln"), a, "solidFill"), a, "srgbClr", val=color(options["line"]))
    return props


def text_body(book, parent, value, options):
    a = book.pkg.namespaces["a"]
    body = child(parent, "txBody")
    sub(body, a, "bodyPr")
    sub(body, a, "lstStyle")
    p = sub(body, a, "p")
    sub(p, a, "pPr", algn=choice(options.get("align", "ctr"), ("l", "r", "ctr", "just")))
    run = sub(p, a, "r")
    props = sub(run, a, "rPr", lang="ja-JP", sz=integer(options.get("size", "12"), 1, 400) * 100)
    sub(sub(props, a, "solidFill"), a, "srgbClr", val=color(options.get("color", "222222")))
    sub(run, a, "t").text = limited(value, 4096)


def add_shape(book, sheet, area, value, opts):
    path, root = drawing(book, sheet)
    a = book.pkg.namespaces["a"]
    shape = choice(opts["shape"], SHAPES)
    idx = drawing_id(root)
    alt = limited(opts["alt"], 1000)
    anchor = anchor_at(root, area, opts.get("anchor", "twoCell"))
    if shape == "picture":
        node = child(anchor, "pic")
        nv = child(node, "nvPicPr")
        child(nv, "cNvPr", name="画像" + str(idx), id=idx, descr=alt)
        sub(child(nv, "cNvPicPr"), a, "picLocks", noChangeAspect=1)
        fill = child(node, "blipFill")
        sub(fill, a, "blip").set(q(book.pkg.namespaces["r"], "embed"), picture_link(book.pkg, path, value))
        sub(sub(fill, a, "stretch"), a, "fillRect")
        preset = "rect"
    else:
        node = child(anchor, "sp")
        nv = child(node, "nvSpPr")
        child(nv, "cNvPr", name="図形" + str(idx), id=idx, descr=alt)
        child(nv, "cNvSpPr", txBox=int(shape == "textbox"))
        preset = "rect" if shape == "textbox" else shape
    properties(book, node, xml.QName(root).namespace, preset, opts)
    if shape != "picture" and value:
        text_body(book, node, value, opts)
    child(anchor, "clientData")


def move(book, sheet, target, value, opts):
    _, root = drawing(book, sheet)
    anchor = root[integer(target, 1, len(root)) - 1]
    if value:
        reposition(anchor, value)
    if "anchor" in opts:
        if local(anchor) != "twoCellAnchor":
            raise ValueError("固定先を変更できる図を選んでください。")
        anchor.set("editAs", choice(opts["anchor"], ANCHORS))
    if "alt" in opts:
        meta = anchor.find(".//{*}cNvPr")
        if meta is None:
            raise ValueError("図の参照先がありません。")
        meta.set("descr", limited(opts["alt"], 1000))
    if "text" in opts:
        texts = anchor.findall("{*}sp/{*}txBody/{*}p/{*}r/{*}t")
        if len(texts) != 1:
            raise ValueError("単一書式の図形文字を指定してください。")
        texts[0].text = limited(opts["text"], 4096)
    layer(anchor, opts.get("layer", ""))


def link_chart(book, root, area, name, identifier, chart_ns, options):
    a = book.pkg.namespaces["a"]
    idx = drawing_id(root)
    node = anchor_at(root, area, options.get("anchor", "twoCell"))
    holder = node
    if chart_ns != book.pkg.namespaces["c"]:
        mc = "http://schemas.openxmlformats.org/markup-compatibility/2006"
        extra = "http://schemas.microsoft.com/office/drawing/2015/9/8/chartex"
        ac = xml.SubElement(node, q(mc, "AlternateContent"), nsmap={"mc": mc, "cx1": extra})
        holder = child(ac, "Choice", Requires="cx1")
        fallback = sub(child(ac, "Fallback"), xml.QName(root).namespace, "sp")
        meta = child(fallback, "nvSpPr")
        child(meta, "cNvPr", id=idx + 1, name="統計グラフ", descr=limited(name, 1000))
        child(meta, "cNvSpPr", txBox=1)
        properties(book, fallback, xml.QName(root).namespace, "rect", {})
        text_body(book, fallback, "統計グラフを扱えるExcelで表示してください。", {})
    frame = sub(holder, xml.QName(root).namespace, "graphicFrame")
    nv = child(frame, "nvGraphicFramePr")
    child(nv, "cNvPr", id=idx, name="グラフ" + str(idx), descr=limited(options.get("alt", name), 1000))
    child(nv, "cNvGraphicFramePr")
    pos = child(frame, "xfrm")
    sub(pos, a, "off", x=0, y=0)
    sub(pos, a, "ext", cx=0, cy=0)
    graphic = sub(sub(frame, a, "graphic"), a, "graphicData", uri=chart_ns)
    sub(graphic, chart_ns, "chart").set(book.rid, identifier)
    child(node, "clientData")


def absolute(source, area):
    a, b, c, d = bounds(area, 20000)

    def ref(i, j):
        return "$" + address(i, j).rstrip("0123456789") + "$" + str(i)

    return quoted(source) + ref(a, b) + (":" + ref(c, d) if a != c or b != d else "")


def resolve(book, expr):
    expr = book.names.get((None, expr.upper()), expr)
    node = Expression(expr).parse()
    if node[0] not in ("cell", "range") or node[1] not in book.sheets:
        raise ValueError("系列の参照先が不明です。")
    return node[1], node[2]


def reference_values(book, expr):
    sheet, area = resolve(book, expr)
    return [book.values.get((sheet, cell), BLANK) for row in positions(area, 20000) for cell in row]

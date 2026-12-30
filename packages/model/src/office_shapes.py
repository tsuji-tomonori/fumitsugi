"""Wordの図形、コネクタ、テキストボックスとグループの図番号を維持する。"""

from lxml import etree as xml

from packages.model.src import office_media as m
from packages.model.src import office_typography as ty
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_document import edit_text
from packages.model.src.office_drawing import LAYER, sub
from packages.model.src.office_elements import choice, color, integer, limited
from packages.model.src.office_package import local, q

WPC = "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas"
PRESET = {
    "rect": "四角形",
    "roundRect": "角丸",
    "ellipse": "楕円",
    "rightArrow": "右矢印",
    "textbox": "テキストボックス",
    "straightConnector1": "コネクタ",
    "bentConnector3": "カギ線コネクタ",
}
ALIGN = {
    "left": "左揃え",
    "center": "左右中央",
    "right": "右揃え",
    "top": "上揃え",
    "middle": "上下中央",
    "bottom": "下揃え",
    "group": "グループ化",
}
CONNECTORS = {"straightConnector1", "bentConnector3"}


def content(doc, element, value, opts):
    box = sub(element, m.WPS, "txbx")
    root = xml.SubElement(box, q(doc.ns, "txbxContent"))
    p = child(root, "p")
    word_child(child(p, "pPr"), "jc", val=choice(opts.get("align", "center"), ty.ALIGN))
    run = child(p, "r")
    ty.fonts(
        child(run, "rPr"), {"color": "182E41", "size": "11"} | {k: v for k, v in opts.items() if k != "width"}
    )
    word_text(run, limited(value, 4096))


def make(doc, target, value, opts):
    kind = choice(opts["shape"], PRESET)
    frame = m.anchor(doc, target, PRESET[kind], {"wrap": "front", "ratio": "0", **opts}, (36, 14))
    group = m.graphic(frame)
    group.set("uri", m.WPS)
    shape = xml.SubElement(group, q(m.WPS, "wsp"), nsmap={"wps": m.WPS})
    a = doc.pkg.namespaces["a"]
    if kind in CONNECTORS:
        props = sub(shape, m.WPS, "cNvCnPr")
        for end, tag, side in (("from", "stCxn", 3), ("to", "endCxn", 1)):
            if opts.get(end):
                peer = m.which(doc, opts[end])
                if peer == frame or m.graphic(peer).find("{*}wsp") is None:
                    raise ValueError("接続する図形の番号を確認してください。")
                sub(props, a, tag, id=m.identity(peer), idx=side)
    else:
        sub(shape, m.WPS, "cNvSpPr", txBox=int(kind == "textbox"))
    sp = sub(shape, m.WPS, "spPr")
    xfrm = m.transform(sp, a, frame)
    if "rotate" in opts:
        m.rotate(xfrm, opts["rotate"])
    sub(sub(sp, a, "prstGeom", prst="rect" if kind == "textbox" else kind), a, "avLst")
    if kind in CONNECTORS:
        sub(sp, a, "noFill")
    else:
        sub(sub(sp, a, "solidFill"), a, "srgbClr", val=color(opts.get("fill", "D8EAF4")))
    line = sub(sp, a, "ln", w=12700)
    sub(sub(line, a, "solidFill"), a, "srgbClr", val=color(opts.get("line", "246484")))
    if kind in CONNECTORS:
        sub(line, a, "tailEnd", type="triangle")
    elif value:
        content(doc, shape, value, opts)
    sub(shape, m.WPS, "bodyPr", anchor="ctr", wrap="square")
    if kind in CONNECTORS and (opts.get("from") or opts.get("to")):
        chosen = [opts[k] for k in ("from", "to") if opts.get(k)]
        chosen.append(str(m.figures(doc).index(frame) + 1))
        align(doc, ",".join(chosen), {"action": "group", "canvas": "1", "name": "接続図"})
    return frame


def adjust_text(doc, frame, value, opts):
    doc.pkg.edit(doc.pkg.main)
    shapes = graphic_shapes(frame)
    shape = shapes[integer(opts.get("item", 1), 1, len(shapes)) - 1]
    story = shape.find("{*}txbx/{*}txbxContent")
    if story is None:
        raise ValueError("文字のある図形を選択してください。")
    target = story.findall("{*}p")
    paragraph = target[integer(opts.get("paragraph", 1), 1, len(target)) - 1]
    change = [paragraph]
    fallback = next(frame.iterancestors("{*}AlternateContent"), None)
    if fallback is not None:
        old = fallback.find("{*}Fallback")
        if old is not None:
            matches = [p for p in old.iter("{*}p") if doc.text(p) == doc.text(paragraph)]
            if len(matches) != 1:
                raise ValueError("代替図内の文字を特定できません。")
            change += matches
    for p in change:
        if any(local(n) not in {"r", "pPr"} for n in p.iterchildren("*")):
            raise ValueError("複数の要素を含む文字列はWordで変更してください。")
        if value:
            edit_text(p, doc.text(p), limited(value, 4096))
        if "align" in opts:
            w.set_prop(w.properties(p, "pPr"), "jc", w.PPR, val=choice(opts["align"], ty.ALIGN))
        for run in p.findall("{*}r"):
            ty.fonts(w.properties(run, "rPr"), opts)


def graphic_shapes(frame):
    return list(m.graphic(frame).iter("{*}wsp"))


def stack(doc, target, opts):
    frame = m.which(doc, target)
    mode = choice(opts["layer"], LAYER)
    all_nodes = sorted(
        (n for n in m.figures(doc) if local(n) == "anchor"), key=lambda n: int(n.get("relativeHeight", "0"))
    )
    if frame not in all_nodes or not mode:
        raise ValueError("重なり順と浮動図を指定してください。")
    doc.pkg.edit(doc.pkg.main)
    i = all_nodes.index(frame)
    pos = {"front": len(all_nodes) - 1, "back": 0, "forward": i + 1, "backward": max(0, i - 1)}[mode]
    all_nodes.insert(pos, all_nodes.pop(i))
    for index, node in enumerate(all_nodes):
        node.set("relativeHeight", str(1000 + index * 10))


def group(doc, frames, boxes, x, y, width, height, opts):
    p = next(frames[0].iterancestors(q(doc.ns, "p")))
    if any(
        next(f.iterancestors(q(doc.ns, "p"))) != p
        or len(graphic_shapes(f)) != 1
        or m.graphic(f).find("{*}wsp") is None
        or any(local(n) == "AlternateContent" for n in f.iterancestors())
        for f in frames
    ):
        raise ValueError("同一段落にある単独の図形を選択してください。")
    a = doc.pkg.namespaces["a"]
    mode, fixed, *_ = m.position(frames[0])
    result = m.anchor(
        doc,
        doc.paragraphs.index(p) + 1,
        "グループ",
        {"wrap": mode, "name": opts.get("name", "図形グループ")},
        (10, 10),
    )
    m.position_as(result, mode, fixed, x, y)
    m.get(result, "extent").attrib.update({"cx": str(width), "cy": str(height)})
    group = m.graphic(result)
    if opts.get("canvas") == "1":
        group.set("uri", WPC)
        nodes = xml.SubElement(group, q(WPC, "wpc"), nsmap={"wpc": WPC, "wps": m.WPS})
        sub(sub(nodes, WPC, "bg"), a, "noFill")
        sub(nodes, WPC, "whole")
    else:
        group.set("uri", m.WPG)
        nodes = xml.SubElement(group, q(m.WPG, "wgp"), nsmap={"wpg": m.WPG, "wps": m.WPS})
        sub(nodes, m.WPG, "cNvGrpSpPr")
        xfrm = m.transform(sub(nodes, m.WPG, "grpSpPr"), a, result)
        sub(xfrm, a, "chOff", x=0, y=0)
        sub(xfrm, a, "chExt", cx=width, cy=height)
    for frame, (fx, fy, _, _) in sorted(
        zip(frames, boxes, strict=True), key=lambda pair: int(pair[0].get("relativeHeight"))
    ):
        shape = graphic_shapes(frame)[0]
        meta = m.get(frame, "docPr")
        nv = sub(shape, m.WPS, "cNvPr", id=m.identity(frame), name=meta.get("name"), descr=meta.get("descr", ""))
        shape.insert(0, nv)
        origin = shape.find("{*}spPr/{*}xfrm/{*}off")
        if origin is None:
            raise ValueError("図形の座標がありません。")
        origin.attrib.update({"x": str(fx - x), "y": str(fy - y)})
        nodes.append(shape)
        holder = frame.getparent()
        holder.getparent().remove(holder)


def align(doc, target, opts):
    parts = target.split(",")
    if not 2 <= len(parts) <= 32:
        raise ValueError("図番号を2〜32個、カンマで区切って指定してください。")
    frames = [m.which(doc, k) for k in parts]
    if (
        len(set(frames)) != len(frames)
        or len({m.position(n)[1] for n in frames}) != 1
        or any(local(n) != "anchor" for n in frames)
    ):
        raise ValueError("同じ基準の浮動図を重複なく選択してください。")
    doc.pkg.edit(doc.pkg.main)
    boxes = [[*m.position(n)[2:], *m.size(n)] for n in frames]
    x = min(box[0] for box in boxes)
    y = min(box[1] for box in boxes)
    width = max(box[0] + box[2] for box in boxes) - x
    height = max(box[1] + box[3] for box in boxes) - y
    operation = choice(opts["action"], ALIGN)
    if operation == "group":
        group(doc, frames, boxes, x, y, width, height, opts)
        return
    for frame, (a, b, wide, high) in zip(frames, boxes, strict=True):
        mode, fixed, *_ = m.position(frame)
        new_x = {"left": x, "right": x + width - wide, "center": x + (width - wide) // 2}.get(operation, a)
        new_y = {"top": y, "bottom": y + height - high, "middle": y + (height - high) // 2}.get(operation, b)
        m.position_as(frame, mode, fixed, new_x, new_y)

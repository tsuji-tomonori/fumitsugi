"""WordのDrawingMLの配置、画像の切り抜きと代替テキスト。"""

import base64
from io import BytesIO

from lxml import etree as xml
from PIL import Image

from packages.model.src.office_create import child
from packages.model.src.office_drawing import image_data, picture_link, sub
from packages.model.src.office_elements import choice, dimension, integer, limited, ordered
from packages.model.src.office_package import STRICT, guard, local, q

WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
PIC = "http://schemas.openxmlformats.org/drawingml/2006/picture"
WPS = "http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
WPG = "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
WRAP = {
    "inline": "行内",
    "square": "四角",
    "tight": "外周",
    "through": "内部",
    "topAndBottom": "上下",
    "behind": "背面",
    "front": "前面",
}
NAMES = {
    "square": "wrapSquare",
    "tight": "wrapTight",
    "through": "wrapThrough",
    "topAndBottom": "wrapTopAndBottom",
    "behind": "wrapNone",
    "front": "wrapNone",
}
UNITS = 36000
ROTATION = 60000
ANCHOR = "simplePos positionH positionV extent effectExtent wrapNone wrapSquare wrapTight wrapThrough wrapTopAndBottom docPr cNvGraphicFramePr graphic sizeRelH sizeRelV".split()


def ns(doc, key):
    if doc.pkg.strict:
        return STRICT + "drawingml/" + ("wordprocessingDrawing" if key == "wp" else "picture")
    return WP if key == "wp" else PIC


def figures(doc):
    wp = ns(doc, "wp")
    return [
        frame
        for frame in doc.body.iter(q(wp, "anchor"), q(wp, "inline"))
        if not any(local(n) == "Fallback" for n in frame.iterancestors())
    ]


def which(doc, target):
    all_frames = figures(doc)
    return all_frames[integer(target, 1, len(all_frames)) - 1]


def get(frame, tag):
    item = frame.find("{*}" + tag)
    if item is None:
        raise ValueError("配置情報のない図です。")
    return item


def identity(frame):
    return int(get(frame, "docPr").get("id"))


def uid(doc):
    existing = {int(n.get("id")) for n in doc.root.iter("{*}docPr", "{*}cNvPr") if n.get("id")}
    return next(n for n in range(1, len(existing) + 2) if n not in existing)


def offset(mm, *, low: float = -550):
    return int(round(float(dimension(str(mm), low, 550)) * UNITS))


def size(frame):
    extent = get(frame, "extent")
    return [int(extent.get(k)) for k in ("cx", "cy")]


def position(frame):
    if local(frame) == "inline":
        return "inline", False, 0, 0
    wrap = "front"
    for kind, key in NAMES.items():
        if frame.find("{*}" + key) is not None:
            wrap = kind
            break
    if wrap == "behind" and frame.get("behindDoc") not in {"true", "1"}:
        wrap = "front"
    x = get(frame, "positionH")
    y = get(frame, "positionV")
    return (
        wrap,
        y.get("relativeFrom") == "page",
        int(x.findtext("{*}posOffset") or 0),
        int(y.findtext("{*}posOffset") or 0),
    )


def graphic(frame):
    return get(get(frame, "graphic"), "graphicData")


def anchor(doc, target, kind, opts, default):
    p = doc.paragraph(target)
    if (
        any(local(a) in {"txbxContent", "sdt", "del", "moveFrom"} for a in p.iterancestors())
        or int(target) in doc.fields
    ):
        raise ValueError("図の基準にできる本文または表の段落を選択してください。")
    doc.pkg.edit(doc.pkg.main)
    number = uid(doc)
    wp = ns(doc, "wp")
    a = doc.pkg.namespaces["a"]
    line = child(child(p, "r"), "drawing")
    frame = xml.SubElement(line, q(wp, "inline"), nsmap={"wp": wp, "a": a, "r": doc.pkg.namespaces["r"]})
    sub(frame, wp, "extent", cx=offset(default[0]), cy=offset(default[1]))
    sub(frame, wp, "docPr", id=number, name=limited(opts.get("name", kind + str(number)), 120))
    sub(sub(frame, wp, "cNvGraphicFramePr"), a, "graphicFrameLocks", noChangeAspect="1")
    sub(sub(frame, a, "graphic"), a, "graphicData", uri=kind)
    arrange(doc, frame, opts)
    return frame


def move(doc, frame, index):
    node = doc.paragraph(index)
    run = frame.getparent().getparent()
    if (
        local(run) != "r"
        or any(local(item) not in {"drawing", "rPr"} for item in run.iterchildren("*"))
        or len(run.findall("{*}drawing")) != 1
        or int(index) in doc.fields
        or any(local(n) in {"sdt", "del", "moveFrom"} for n in node.iterancestors())
    ):
        raise ValueError("独立した図と移動先の本文を指定してください。")
    node.append(run)


def position_as(frame, mode, fixed, x, y):
    wp = xml.QName(frame).namespace
    for item in list(frame):
        if local(item) in {"positionV", "positionH", "simplePos"} or local(item).startswith("wrap"):
            frame.remove(item)
    if mode == "inline":
        frame.tag = q(wp, "inline")
        for key in ("relativeHeight", "behindDoc", "layoutInCell", "allowOverlap", "locked", "simplePos"):
            frame.attrib.pop(key, None)
        return
    frame.tag = q(wp, "anchor")
    frame.attrib.update(
        dict(
            simplePos="0",
            relativeHeight=frame.get("relativeHeight", str(1000 + identity(frame))),
            behindDoc="1" if mode == "behind" else "0",
            locked="1" if fixed else "0",
            layoutInCell="1",
            allowOverlap="1",
        )
    )
    ordered(frame, "simplePos", ANCHOR).attrib.update({"x": "0", "y": "0"})
    for k, axis, value in (("positionH", "column", x), ("positionV", "paragraph", y)):
        item = ordered(frame, k, ANCHOR)
        item.set("relativeFrom", "page" if fixed else axis)
        sub(item, wp, "posOffset").text = str(value)
    block = ordered(frame, NAMES[mode], ANCHOR)
    if mode in {"square", "tight", "through"}:
        block.set("wrapText", "bothSides")
    if mode in {"tight", "through"}:
        polygon = sub(block, wp, "wrapPolygon", edited="0")
        sub(polygon, wp, "start", x=0, y=0)
        for a, b in [(0, 21600), (21600, 21600), (21600, 0), (0, 0)]:
            sub(polygon, wp, "lineTo", x=a, y=b)


def rotate(transform, degrees):
    transform.set("rot", str(round(float(dimension(degrees, -360, 360)) * ROTATION)))


def arrange(doc, frame, opts):
    doc.pkg.edit(doc.pkg.main)
    if next(frame.iterancestors("{*}AlternateContent"), None) is not None:
        raise ValueError("代替図を伴う図の配置はWordで変更してください。")
    if name := opts.get("name"):
        get(frame, "docPr").set("name", limited(name, 120))
    if "alt" in opts:
        get(frame, "docPr").set("descr", limited(opts["alt"], 500))
    if "paragraph" in opts:
        move(doc, frame, opts["paragraph"])
    if {"wrap", "fixed", "x", "y"} & opts.keys():
        mode, fixed, x, y = position(frame)
        mode = choice(opts.get("wrap", mode), WRAP)
        fixed = choice(opts.get("fixed", str(int(fixed))), {"0", "1"}) == "1"
        position_as(
            frame, mode, fixed, offset(opts["x"]) if "x" in opts else x, offset(opts["y"]) if "y" in opts else y
        )
    if "gap" in opts:
        for side in "LTRB":
            frame.set("dist" + side, str(offset(opts["gap"], low=0)))
    if {"height", "width", "ratio", "rotate"} & opts.keys():
        resize(frame, opts)
    if "crop" in opts:
        crop(frame, opts["crop"])


def resize(frame, opts):
    width, height = size(frame)
    lock = choice(opts.get("ratio", "1"), {"0", "1"}) == "1"
    a = offset(opts["width"], low=0.1) if "width" in opts else width
    b = offset(opts["height"], low=0.1) if "height" in opts else height
    if lock and width and height:
        if "width" in opts:
            b = round(height * a / width)
        elif "height" in opts:
            a = round(width * b / height)
    if max(a, b) > 550 * UNITS or min(a, b) <= 0:
        raise ValueError("図を小さくしてください。")
    ext = get(frame, "extent")
    ext.attrib.update({"cx": str(a), "cy": str(b)})
    for flag in frame.iter("{*}picLocks", "{*}graphicFrameLocks"):
        flag.set("noChangeAspect", str(int(lock)))
    props = graphic(frame).find("*/{*}spPr/{*}xfrm")
    if props is not None:
        get(props, "ext").attrib.update({"cx": str(a), "cy": str(b)})
    if "rotate" in opts and len(graphic(frame)):
        if props is None:
            raise ValueError("回転に対応した図を指定してください。")
        rotate(props, opts["rotate"])


def crop(frame, value):
    picture = graphic(frame).find("{*}pic/{*}blipFill")
    if picture is None:
        raise ValueError("トリミングする画像を指定してください。")
    parts = [round(float(dimension(s, 0, 99)) * 1000) for s in value.split(",")]
    if len(parts) != 4 or max(parts[0] + parts[2], parts[1] + parts[3]) >= 100000:
        raise ValueError("左・上・右・下に残りがある割合を指定してください。")
    rect = ordered(
        picture, "srcRect", ["blip", "srcRect", "tile", "stretch"], ns=xml.QName(get(picture, "blip")).namespace
    )
    rect.attrib.update({k: str(v) for k, v in zip("ltrb", parts, strict=True)})


def transform(props, a, frame):
    xfrm = sub(props, a, "xfrm")
    sub(xfrm, a, "off", x=0, y=0)
    width, height = size(frame)
    sub(xfrm, a, "ext", cx=width, cy=height)
    return xfrm


def aspect(encoded):
    _, raw = image_data(encoded)
    try:
        with Image.open(BytesIO(raw), formats=("PNG", "JPEG")) as image:
            if image.width * image.height > 16_000_000:
                raise ValueError("画像の寸法を確認してください。")
            image.load()
            scale = 48 / max(image.size)
            return scale * image.width, scale * image.height
    except (OSError, Image.DecompressionBombError) as exc:
        raise ValueError("画像を開けません。") from exc


def add_picture(doc, target, encoded, opts):
    picture_ns = ns(doc, "pic")
    a = doc.pkg.namespaces["a"]
    frame = anchor(
        doc, target, "画像", {k: v for k, v in opts.items() if k not in {"crop", "rotate"}}, aspect(encoded)
    )
    data = graphic(frame)
    data.set("uri", picture_ns)
    pic = xml.SubElement(data, q(picture_ns, "pic"), nsmap={"pic": picture_ns})
    nv = sub(pic, picture_ns, "nvPicPr")
    sub(nv, picture_ns, "cNvPr", id=identity(frame), name=get(frame, "docPr").get("name"))
    sub(sub(nv, picture_ns, "cNvPicPr"), a, "picLocks", noChangeAspect=opts.get("ratio", "1"))
    fill = sub(pic, picture_ns, "blipFill")
    link = picture_link(doc.pkg, doc.pkg.main, encoded)
    sub(fill, a, "blip").set(q(doc.pkg.namespaces["r"], "embed"), link)
    sub(sub(fill, a, "stretch"), a, "fillRect")
    props = sub(pic, picture_ns, "spPr")
    transform(props, a, frame)
    sub(sub(props, a, "prstGeom", prst="rect"), a, "avLst")
    arrange(doc, frame, {k: v for k, v in opts.items() if k in {"crop", "rotate"}})
    return frame


def image_part(doc, frame):
    element = graphic(frame).find("{*}pic/{*}blipFill/{*}blip")
    if element is None:
        raise ValueError("画像の図番号を指定してください。")
    rid = element.get(q(doc.pkg.namespaces["r"], "embed"))
    return doc.pkg.links[doc.pkg.main][rid][1]


def picture(doc, target, value, opts):
    if choice(opts.get("action", "add"), {"add", "replace"}) == "add":
        add_picture(doc, target, value, opts)
        return
    frame = which(doc, target)
    doc.pkg.edit(doc.pkg.main)
    previous = image_part(doc, frame)
    element = graphic(frame).find("{*}pic/{*}blipFill/{*}blip")
    if element.find(".//{*}svgBlip") is not None or any(
        local(n) == "AlternateContent" for n in frame.iterancestors()
    ):
        raise ValueError("代替画像を伴う図はWordで差し替えてください。")
    key = q(doc.pkg.namespaces["r"], "embed")
    aspect(value)
    old = element.get(key)
    element.set(key, picture_link(doc.pkg, doc.pkg.main, value))
    if (
        not any(n.get(key) == old for n in doc.root.iter("*"))
        and sum(name == previous for refs in doc.pkg.links.values() for _, name in refs.values()) == 1
    ):
        doc.pkg.remove_part(doc.pkg.main, previous)
    arrange(doc, frame, opts)


def pixels(doc, frame, maximum=420):
    raw = doc.pkg.files[image_part(doc, frame)]
    image_data(base64.b64encode(raw))
    try:
        with Image.open(BytesIO(raw), formats=("PNG", "JPEG")) as image:
            if image.width * image.height > 16_000_000:
                raise ValueError("画像の寸法を確認してください。")
            image.thumbnail((maximum, maximum))
            patch = image.convert("RGBA")
    except (OSError, Image.DecompressionBombError) as exc:
        raise ValueError("画像を表示できません。") from exc
    rect = graphic(frame).find(".//{*}srcRect")
    if rect is not None:
        x, y, a, b = [int(rect.get(k, "0")) / 100000 for k in "ltrb"]
        if min(x, y, a, b) < 0 or max(x + a, y + b) >= 1:
            raise ValueError("トリミングの範囲を確認してください。")
        patch = patch.crop(
            (
                round(x * patch.width),
                round(y * patch.height),
                max(round(x * patch.width) + 1, round((1 - a) * patch.width)),
                max(round(y * patch.height) + 1, round((1 - b) * patch.height)),
            )
        )
    xfrm = graphic(frame).find(".//{*}xfrm")
    if xfrm is not None and xfrm.get("rot"):
        patch = patch.rotate(-int(xfrm.get("rot")) / ROTATION, expand=True)
    stream = BytesIO()
    patch.info.clear()
    patch.save(stream, "PNG")
    guard(doc.pkg.start)
    return base64.b64encode(stream.getvalue()).decode()


def indexed(doc, indices):
    index = {doc.paragraphs[i - 1]: i for i in indices}
    for n, frame in enumerate(figures(doc), 1):
        paragraph = next(frame.iterancestors(q(doc.ns, "p")), None)
        if paragraph in index and not any(local(node) in {"del", "moveFrom"} for node in frame.iterancestors()):
            yield n, index[paragraph], frame


def describe(doc, frame, index) -> dict:
    kind, fixed, x, y = position(frame)
    props = get(frame, "docPr")
    width, height = size(frame)
    info = f"段落{index}　{WRAP[kind]}　{width / UNITS:g} × {height / UNITS:g} mm"
    if kind != "inline":
        info += f"　{'ページ内で固定' if fixed else '段落に追従'}　横{x / UNITS:.2f}・縦{y / UNITS:.2f} mm"
    data = graphic(frame)
    text = []
    shapes = list(data.iter("{*}wsp"))
    for j, shape in enumerate(shapes[:32], 1):
        label = " ".join(doc.text(p) for p in shape.iter(q(doc.ns, "p")))
        edge = " → ".join(n.get("id", "") for n in shape.iter("{*}stCxn", "{*}endCxn"))
        text.append(f"{j}　" + (label[:200] or edge or "図形"))
    if data.find(".//{*}relIds") is not None:
        text.append("SmartArt（保持）")
    if any(n.get("prst") != "textNoShape" for n in data.iter("{*}prstTxWarp")):
        text.append("WordArt（保持）")
    if data.find(".//{*}svgBlip") is not None:
        text.append("SVG（保持・代替画像を表示）")
    return dict(
        word=True,
        position=info,
        name=props.get("name", "図")[:120],
        alt=props.get("descr", "")[:500],
        embedded=data.find("{*}chart") is not None,
        shapes=len(shapes),
        text="　".join(text),
    )


def features(doc, indices):
    result: list[dict] = []
    remaining = 500000
    for n, index, frame in indexed(doc, indices):
        if len(result) >= 60:
            break
        item = describe(doc, frame, index)
        if graphic(frame).find("{*}pic") is not None and remaining > 0:
            try:
                image = pixels(doc, frame, 240)
                remaining -= len(image)
                if remaining >= 0:
                    item["image"] = "data:image/png;base64," + image
            except ValueError, KeyError:
                item["text"] += "　プレビュー対象外"
        result.append({"target": str(n), **item})
    return result


def print_images(flow, indices):
    from packages.model.src import office_pdf as pdf

    total = 0
    for n, i, frame in indexed(flow.doc, indices):
        if graphic(frame).find("{*}pic") is None:
            flow.warnings.add(f"図{n}の図形・グラフはWordで印刷してください。")
            continue
        try:
            picture = pixels(flow.doc, frame)
        except ValueError, KeyError:
            flow.warnings.add(f"図{n}は画像を再現できないため省きました。")
            continue
        total += len(picture)
        if total > pdf.LIMITS["bytes"]:
            raise ValueError("画像の出力上限を超えました。印刷範囲を分けてください。")
        mode, fixed, dx, dy = position(frame)
        width, height = size(frame)
        scale = pdf.MM / UNITS
        flow.illustrations.setdefault(i, []).append(
            (mode, fixed, dx * scale, dy * scale, width * scale, height * scale, picture)
        )
        if mode != "inline":
            flow.warnings.add("浮動画像は指定座標に配置します。回り込みと重なり順はWordで確認してください。")

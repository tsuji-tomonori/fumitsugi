"""Office Mathの構造を生成し、画像と独立した数式の文字を差し替える。"""

from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child
from packages.model.src.office_elements import choice, integer, limited
from packages.model.src.office_package import STRICT, digest, local, q

MATH = "http://schemas.openxmlformats.org/officeDocument/2006/math"
KINDS = {
    "text": "文字・ギリシャ文字",
    "frac": "分数",
    "sub": "下付き",
    "sup": "上付き",
    "both": "上下付き",
    "rad": "根号",
    "sum": "総和",
    "integral": "積分",
    "matrix": "行列",
}
SCRIPT = {"sub": "sSub", "sup": "sSup", "both": "sSubSup"}
PARTS = {
    "sSub": ("e", "sub"),
    "sSup": ("e", "sup"),
    "sSubSup": ("e", "sub", "sup"),
    "f": ("num", "den"),
    "rad": ("deg", "e"),
    "nary": ("sub", "sup", "e"),
}


def ns(doc):
    return STRICT + "officeDocument/math" if doc.pkg.strict else MATH


def text(parent, value):
    t = child(child(parent, "r"), "t")
    t.text = limited(value, 256)


def fill(parent, tag, value):
    text(child(parent, tag), value)


def add(doc, target, value, opts):
    p = doc.paragraph(target)
    if set(doc.blocks.get(int(target), ())) - {"oMath", "sectPr", "block"}:
        raise ValueError("数式を置ける本文の段落を選んでください。")
    doc.pkg.edit(doc.pkg.main)
    name = ns(doc)
    math = xml.SubElement(p, q(name, "oMath"), nsmap={"m": name})
    kind = choice(opts.get("type", "text"), KINDS)
    if kind == "text":
        text(math, value)
    elif kind == "frac":
        f = child(math, "f")
        fill(f, "num", value)
        fill(f, "den", opts.get("lower", ""))
    elif kind in SCRIPT:
        item = child(math, SCRIPT[kind])
        fill(item, "e", value)
        if kind != "sup":
            fill(item, "sub", opts.get("lower", ""))
        if kind != "sub":
            fill(item, "sup", opts.get("upper", ""))
    elif kind == "rad":
        rad = child(math, "rad")
        word_child(child(rad, "radPr"), "degHide", val=int(not opts.get("upper")))
        degree = child(rad, "deg")
        if opts.get("upper"):
            text(degree, opts["upper"])
        fill(rad, "e", value)
    elif kind == "matrix":
        rows = [r.split("\t") for r in value.strip("\n").replace("\r\n", "\n").split("\n")]
        if not 1 <= len(rows) <= 16 or not 1 <= len(rows[0]) <= 16 or any(len(r) != len(rows[0]) for r in rows):
            raise ValueError("行列は各行の列数を揃えて16行16列以内で入力してください。")
        delimiter = child(math, "d")
        style = child(delimiter, "dPr")
        word_child(style, "begChr", val="[")
        word_child(style, "endChr", val="]")
        matrix = child(child(delimiter, "e"), "m")
        props = child(child(child(child(matrix, "mPr"), "mcs"), "mc"), "mcPr")
        word_child(props, "count", val=len(rows[0]))
        word_child(props, "mcJc", val="center")
        for row in rows:
            mr = child(matrix, "mr")
            for val in row:
                fill(mr, "e", val)
    else:
        item = child(math, "nary")
        settings = child(item, "naryPr")
        word_child(settings, "chr", val="∑" if kind == "sum" else "∫")
        word_child(settings, "limLoc", val="undOvr" if kind == "sum" else "subSup")
        word_child(settings, "subHide", val="0")
        word_child(settings, "supHide", val="0")
        fill(item, "sub", opts.get("lower", ""))
        fill(item, "sup", opts.get("upper", ""))
        fill(item, "e", value)


def equations(doc):
    return [
        n
        for n in doc.body.iter(q(ns(doc), "oMath"))
        if not any(local(a) in {"Fallback", "del", "moveFrom", "txbxContent"} for a in n.iterancestors())
    ]


def pick(doc, target):
    values = equations(doc)
    math = values[integer(target, 1, len(values)) - 1]
    if any(local(n) in {"sdt", "ins", "moveTo"} for n in math.iterancestors()):
        raise ValueError("校閲中・入力欄の数式はWordで確認してください。")
    return math


def edit(doc, target, value, opts):
    math = pick(doc, target)
    nodes = list(math.iter(q(ns(doc), "t")))
    leaf = nodes[integer(opts.get("item", 1), 1, len(nodes)) - 1]
    doc.pkg.edit(doc.pkg.main)
    leaf.text = limited(value, 256)


def operand(node):
    if node is None:
        return ""
    if any(
        local(child) not in {"r", "argPr", "ctrlPr", "rPr", "t", "sty", "nor", "lit", "aln", "brk", "scr"}
        and xml.QName(child).namespace in {MATH, STRICT + "officeDocument/math"}
        for child in node.iterdescendants("*")
    ):
        raise ValueError("入れ子の数式を含みます。")
    return "".join(n.text or "" for n in node.iter(q(xml.QName(node).namespace, "t")))


def formula(math):
    structures = [k for k in math.iterchildren("*") if local(k) != "oMathPr"]
    if not structures:
        raise ValueError("表示できる数式がありません。")
    first = structures[0]
    kind = local(first)
    if kind == "r":
        return ["text", operand(math)]
    if len(structures) != 1:
        raise ValueError("複合数式を含みます。")
    if kind == "d" and first.find("{*}e/{*}m") is not None:
        first = first.find("{*}e/{*}m")
        kind = "m"
    if kind == "m":
        rows = [[operand(e) for e in row.findall("{*}e")] for row in first.findall("{*}mr")]
        if not rows or not rows[0] or any(len(r) != len(rows[0]) for r in rows):
            raise ValueError("行列を読み取れません。")
        return ["matrix", rows]
    if kind not in PARTS:
        raise ValueError("表示対象外の数式構造です。")
    values = [operand(first.find("{*}" + k)) for k in PARTS[kind]]
    if kind == "nary":
        values.insert(0, w.attr(first.find("{*}naryPr/{*}chr"), "val", "∫"))
    return [kind, *values]


def describe(doc, indices):
    results = []
    positions = {doc.paragraph(i): i for i in indices}
    for i, math in enumerate(equations(doc), 1):
        p = next(math.iterancestors(q(doc.ns, "p")), None)
        if p not in positions:
            continue
        leaves = [n.text or "" for n in math.iter(q(ns(doc), "t"))]
        preview = None
        if len(leaves) <= 256 and sum(map(len, leaves)) < 4000:
            try:
                preview = formula(math)
            except ValueError:
                preview = None
        results.append(
            dict(target=str(i), paragraph=positions[p], formula=preview, leaves=[t[:100] for t in leaves[:256]])
        )
        if len(results) >= 50:
            break
    return results


def convert(doc, target, opts, *, preview):
    from packages.model.src import office_math_picture, office_media

    math = pick(doc, target)
    p = math.getparent()
    if local(p) != "p" or next(math.iterancestors("{*}AlternateContent"), None) is not None:
        raise ValueError("独立した行内数式を選択してください。")
    expr = formula(math)
    encoded, width, height = office_math_picture.raster(expr)
    fingerprint = digest(doc.pkg.raw + str(target).encode() + encoded.encode())
    if not preview:
        if fingerprint != opts.get("cells"):
            raise ValueError("変換後の画像と編集できなくなる範囲を確認してください。")
        picture = office_media.add_picture(
            doc,
            doc.paragraphs.index(p) + 1,
            encoded,
            {
                "name": "数式の静止画",
                "width": str(width),
                "height": str(height),
                "ratio": "0",
                "alt": str(expr)[:250],
            },
        )
        p.replace(math, picture.getparent().getparent())
    return {
        "cells": fingerprint,
        "source": f"数式{target}を画像に変換します。この版では式の各要素を再編集できなくなります。変換前の版は保持されます。",
        "image": "data:image/png;base64," + encoded,
    }

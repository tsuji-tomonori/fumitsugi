"""Wordの要素順、書式継承と文字範囲を扱う。"""

from copy import deepcopy
from decimal import Decimal

import regex
from lxml import etree as xml

from packages.model.src.office_create import word_text
from packages.model.src.office_elements import dimension, ordered
from packages.model.src.office_package import local, q

RPR = """
rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint
noProof snapToGrid vanish webHidden color spacing w kern position sz szCs highlight u
effect bdr shd fitText vertAlign rtl cs em lang eastAsianLayout specVanish oMath rPrChange
""".split()
PPR = """
pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers
pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct
autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing
mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl
divId cnfStyle rPr sectPr pPrChange
""".split()
SECT = """
headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders
lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter
docGrid printerSettings sectPrChange
""".split()
STYLE = """
name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed
qFormat locked personal personalCompose personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr
""".split()
GRAPHEME = regex.compile(r"\X")


def characters(text):
    return GRAPHEME.findall(text)


def boundary(text, index):
    if (
        index < 0
        or index > len(text)
        or (index not in {0, len(text)} and not any(m.end() == index for m in GRAPHEME.finditer(text)))
    ):
        raise ValueError("選択範囲が文字の途中です。")


def span(text, selection):
    if not selection:
        return 0, len(text)
    first, _, end = selection.partition(":")
    a, b = int(first), int(end or first)
    chars = characters(text)
    if not 1 <= a <= b <= len(chars):
        raise ValueError("文字範囲は先頭を1とする開始位置と終了位置で指定してください。")
    return len("".join(chars[: a - 1])), len("".join(chars[:b]))


def twips(value, low: float = 0, high: float = 1584):
    return str(round(Decimal(dimension(value, low, high)) * 20))


def attr(node, key="val", default=None):
    if node is None:
        return default
    return node.get(q(xml.QName(node).namespace, key), default)


def put(node, **attrs):
    ns = xml.QName(node).namespace
    for key, value in attrs.items():
        if value is None:
            node.attrib.pop(q(ns, key), None)
        else:
            node.set(q(ns, key), str(value))
    return node


def remove(node):
    if node is not None:
        node.getparent().remove(node)


def on(node, key="val", default=False):
    if node is None:
        return default
    return attr(node, key, "1") not in {"off", "false", "0"}


def set_prop(parent, name, order=RPR, **attrs):
    return put(ordered(parent, name, order), **attrs)


def properties(parent, tag):
    if local(parent) == "style":
        return ordered(parent, tag, STYLE)
    item = parent.find("{*}" + tag)
    if item is None:
        item = xml.Element(q(xml.QName(parent).namespace, tag))
        parent.insert(0, item)
    return item


def style_key(doc, kind="paragraph"):
    return next((k for k, s in doc.styles.items() if k in doc.defaults and attr(s, "type") == kind), "")


def hierarchy(doc, key):
    visited: set[str] = set()
    while key and key in doc.styles:
        if key in visited or len(visited) >= 32:
            raise ValueError("スタイルの継承が循環しているか深すぎます。")
        visited.add(key)
        style = doc.styles[key]
        yield style
        key = doc.val(style, "{*}basedOn")


def style_properties(doc, p, r=None):
    tag = "rPr" if r is not None else "pPr"
    if r is not None:
        yield r.find("{*}rPr")
        for style in hierarchy(doc, doc.val(r, "{*}rPr/{*}rStyle")):
            yield style.find("{*}rPr")
    else:
        yield p.find("{*}pPr")
    name = doc.val(p, "{*}pPr/{*}pStyle") or style_key(doc)
    for style in hierarchy(doc, name):
        yield style.find("{*}" + tag)
    for path in doc.pkg.targets(doc.pkg.main, "styles"):
        yield doc.pkg.trees[path].find("{*}docDefaults/{*}" + tag + "Default/{*}" + tag)


def effective(doc, p, r=None):
    found: dict[str, xml._Element] = {}
    for props in style_properties(doc, p, r):
        if props is not None:
            for node in props.iterchildren("*"):
                tag = local(node)
                if tag in {"rFonts", "spacing", "ind"} and tag in found:
                    combined = deepcopy(found[tag])
                    for key, value in node.attrib.items():
                        part = xml.QName(key).localname
                        if tag == "rFonts":
                            family = part.removesuffix("Theme")
                            if attr(combined, family) or attr(combined, family + "Theme"):
                                continue
                        if (
                            tag == "ind"
                            and part in {"firstLine", "hanging"}
                            and (attr(combined, "firstLine") or attr(combined, "hanging"))
                        ):
                            continue
                        if key not in combined.attrib:
                            combined.set(key, value)
                    found[tag] = combined
                else:
                    found.setdefault(tag, node)
    return found


def heading_style(doc, level):
    return next(
        (key for key, node in doc.styles.items() if doc.val(node, "{*}pPr/{*}outlineLvl") == str(level - 1)), None
    )


def set_heading(doc, p, level):
    props = properties(p, "pPr")
    key = heading_style(doc, level) if level else None
    for tag in ("pStyle", "outlineLvl"):
        remove(props.find("{*}" + tag))
    if key:
        set_prop(props, "pStyle", PPR, val=key)
    elif level:
        set_prop(props, "outlineLvl", PPR, val=level - 1)


def fragment(run, text):
    new = deepcopy(run)
    for part in list(new):
        if local(part) != "rPr":
            new.remove(part)
    word_text(new, text)
    return new


def selected(doc, p, index, selection, *, split=True, allow=()):
    if set(doc.blocks.get(index, ())) - set(allow):
        raise ValueError("複合要素がある段落は専用の操作で変更してください。")
    a, b = span(doc.lines[index], selection)
    offset = 0
    items = []
    for run in p.findall("{*}r"):
        text = doc.text(run)
        start, end = max(a - offset, 0), min(b - offset, len(text))
        offset += len(text)
        if end <= start:
            continue
        if any(local(k) not in {"t", "rPr"} for k in run.iterchildren("*")):
            raise ValueError("通常の文字列の範囲を指定してください。")
        if split and (start > 0 or end < len(text)):
            if start:
                run.addprevious(fragment(run, text[:start]))
            if end < len(text):
                run.addnext(fragment(run, text[end:]))
            part = fragment(run, text[start:end])
            p.replace(run, part)
            run = part
        items.append(run)
    if not items or offset != len(doc.lines[index]):
        raise ValueError("選択した文字列と元の段落が一致しません。")
    return items

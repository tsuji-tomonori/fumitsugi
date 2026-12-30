"""Wordの要素順、書式継承と文字範囲を扱う。"""

from copy import deepcopy
from decimal import Decimal

import regex
from lxml import etree as xml

from packages.model.src.office_create import SPACE, child, word_text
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


def run_text(run):
    return "".join(n.text or "" for n in run.iterchildren("{*}t"))


def edit_text(p, old, new):
    if len(new) > 32767:
        raise ValueError("長い段落を分割してください。")
    if new == old:
        return
    start = 0
    while start < min(len(old), len(new)) and old[start] == new[start]:
        start += 1
    end = len(old)
    right = len(new)
    while end > start and right > start and old[end - 1] == new[right - 1]:
        end -= 1
        right -= 1
    if not old.isascii() or not new.isascii():
        before = {n.end() for n in GRAPHEME.finditer(old)}
        after = {n.end() for n in GRAPHEME.finditer(new)}
        while start and (start not in before or start not in after):
            start -= 1
        while end < len(old) and ((end and end not in before) or (right and right not in after)):
            end += 1
            right += 1
    nodes = p.findall("{*}r/{*}t")
    if "".join(n.text or "" for n in nodes) != old:
        raise ValueError("単純な文字列だけを選択してください。")
    value = new[start:right]
    if not nodes:
        word_text(child(p, "r"), value)
        return
    offset = 0
    inserted = False
    for n in nodes:
        original = n.text or ""
        last = offset + len(original)
        if (
            last > start
            and offset < end
            or not inserted
            and offset <= start <= last
            and (start == end or start < last)
        ):
            prefix = original[: max(0, start - offset)]
            suffix = original[max(0, end - offset) :]
            n.text = prefix + ("" if inserted else value) + suffix
            n.set(SPACE, "preserve")
            inserted = True
        offset = last


def paragraph_range(region, total):
    value = region.upper().replace("P", "")
    start, sep, end = value.partition(":")
    low = int(start)
    high = int(end) if sep and end else total if sep else low
    if not 1 <= low <= high <= total:
        raise ValueError("実在する段落の範囲を指定してください。")
    return range(low, high + 1)


def format_number(page, style):
    if style in {"lowerRoman", "upperRoman"} and 1 <= page < 4000:
        text = ""
        for amount, letter in (
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ):
            text += letter * (page // amount)
            page %= amount
        return text if style == "upperRoman" else text.lower()
    if style == "japaneseCounting" and 1 <= page < 10000:
        result = ""
        for value, sign in ((1000, "千"), (100, "百"), (10, "十"), (1, "")):
            digit, page = divmod(page, value)
            if digit:
                result += ("" if digit == 1 and sign else "〇一二三四五六七八九"[digit]) + sign
        return result
    return str(page)

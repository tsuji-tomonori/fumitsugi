"""Wordの節区切り、用紙とヘッダー・フッターの関連付け。"""

import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_elements import choice, dimension, integer, limited, ordered, part_name
from packages.model.src.office_package import WORD, local, q
from packages.model.src.office_pdf import MM, PAPERS

BREAKS = {
    "page": "改ページ",
    "column": "段区切り",
    "nextPage": "次のページ",
    "continuous": "連続",
    "evenPage": "偶数ページ",
    "oddPage": "奇数ページ",
}
DIRECTION = {"lrTb": "横書き", "tbRl": "縦書き"}
NUMBER = {
    "decimal": "算用数字",
    "lowerRoman": "ローマ数字 小文字",
    "upperRoman": "ローマ数字 大文字",
    "japaneseCounting": "漢数字",
}
PLACEMENT = {"default": "通常・奇数ページ", "even": "偶数ページ", "first": "先頭ページ"}
STORIES = {"header": "ヘッダー", "footer": "フッター"}
MARGINS = ("top", "right", "bottom", "left", "gutter", "header", "footer")
V = "urn:schemas-microsoft-com:vml"
OFFICE = "urn:schemas-microsoft-com:office:office"
SETTINGS = """
writeProtection view zoom removePersonalInformation removeDateAndTime doNotDisplayPageBoundaries
displayBackgroundShape printPostScriptOverText printFractionalCharacterWidth printFormsData
embedTrueTypeFonts embedSystemFonts saveSubsetFonts saveFormsData mirrorMargins alignBordersAndEdges
bordersDoNotSurroundHeader bordersDoNotSurroundFooter gutterAtTop hideSpellingErrors hideGrammaticalErrors
activeWritingStyle proofState formsDesign attachedTemplate linkStyles stylePaneFormatFilter
stylePaneSortMethod documentType mailMerge revisionView trackRevisions doNotTrackMoves doNotTrackFormatting
documentProtection autoFormatOverride styleLockTheme styleLockQFSet defaultTabStop autoHyphenation
consecutiveHyphenLimit hyphenationZone doNotHyphenateInCaps showEnvelope summaryLength clickAndTypeStyle
defaultTableStyle evenAndOddHeaders bookFoldRevPrinting bookFoldPrinting bookFoldPrintingSheets
drawingGridHorizontalSpacing drawingGridVerticalSpacing displayHorizontalDrawingGridEvery
displayVerticalDrawingGridEvery doNotUseMarginsForDrawingGridOrigin drawingGridHorizontalOrigin
drawingGridVerticalOrigin doNotShadeFormData noPunctuationKerning characterSpacingControl
printTwoOnOne strictFirstAndLastChars noLineBreaksAfter noLineBreaksBefore savePreviewPicture
doNotValidateAgainstSchema saveInvalidXml ignoreMixedContent alwaysShowPlaceholderText doNotDemarcateInvalidXml
saveXmlDataOnly useXSLTWhenSaving saveThroughXslt showXMLTags alwaysMergeEmptyNamespace updateFields
hdrShapeDefaults footnotePr endnotePr compat docVars rsids mathPr uiCompat97To2003 attachedSchema
themeFontLang clrSchemeMapping doNotIncludeSubdocsInStats doNotAutoCompressPictures forceUpgrade
captions readModeInkLockDown smartTagType schemaLibrary shapeDefaults doNotEmbedSmartTags decimalSymbol listSeparator
""".split()


def settings(doc):
    pkg = doc.pkg
    paths = pkg.targets(pkg.main, "settings")
    if paths:
        return pkg.edit(paths[0])
    tree = xml.Element(q(doc.ns, "settings"), nsmap={"w": doc.ns})
    name = pkg.main.rpartition("/")[0] + "/settings.xml"
    pkg.attach(pkg.main, name, tree, WORD + "settings+xml", "settings")
    return tree


def sections(doc):
    return [*doc.body.findall("{*}p/{*}pPr/{*}sectPr"), doc.body.find("{*}sectPr")]


def get(doc, index, *, edit=False):
    all_sections = sections(doc)
    offset = integer(index, 1, len(all_sections)) - 1
    section = all_sections[offset]
    if edit:
        doc.pkg.edit(doc.pkg.main)
        if section is None:
            section = child(doc.body, "sectPr")
    return section


def which(doc, p):
    while p.getparent() is not None and p.getparent() != doc.body:
        p = p.getparent()
    index = 1
    for line in doc.body.iterchildren("*"):
        if line == p:
            return index
        if line.find("{*}pPr/{*}sectPr") is not None:
            index += 1
    raise ValueError("節を特定できません。")


def split(doc, target, kind):
    choice(kind, BREAKS)
    anchor = doc.paragraph(target)
    if anchor.getparent() != doc.body or anchor.find("{*}pPr/{*}sectPr") is not None:
        raise ValueError("本文内の節区切りのない段落を指定してください。")
    doc.pkg.edit(doc.pkg.main)
    if kind in {"column", "page"}:
        word_child(child(anchor, "r"), "br", type=kind)
        return
    old = get(doc, which(doc, anchor), edit=True)
    before = deepcopy(old)
    props = w.properties(anchor, "pPr")
    props.replace(ordered(props, "sectPr", w.PPR), before)
    for tag in ("headerReference", "footerReference", "pgNumType"):
        for n in old.findall("{*}" + tag):
            old.remove(n)
    w.set_prop(old, "type", w.SECT, val=kind)


def length(mm):
    return int(round(float(dimension(mm, 0, 1000)) * MM * 20))


def measure(section):
    size = section.find("{*}pgSz") if section is not None else None
    margins = section.find("{*}pgMar") if section is not None else None
    a, b = (int(w.attr(size, k, d)) / 20 for k, d in (("w", 11906), ("h", 16838)))
    top, right, bottom, left, gutter, head, foot = (
        int(w.attr(margins, k, default)) / 20
        for k, default in zip(MARGINS, (1440, 1440, 1440, 1440, 0, 720, 720), strict=True)
    )
    return {
        "width": a,
        "height": b,
        "top": top,
        "right": right,
        "bottom": bottom,
        "left": left,
        "gutter": gutter,
        "header": head,
        "footer": foot,
    }


def page(doc, target, opts):
    section = get(doc, target, edit=True)
    prior = measure(section)
    if opts.get("paper") or opts.get("orientation"):
        if paper := opts.get("paper"):
            width, height = map(length, PAPERS[choice(paper, PAPERS)])
        else:
            width, height = sorted([round(prior["width"] * 20), round(prior["height"] * 20)])
        orient = choice(
            opts.get("orientation", "landscape" if prior["width"] > prior["height"] else "portrait"),
            {"portrait", "landscape"},
        )
        if orient == "landscape":
            width, height = height, width
        w.set_prop(section, "pgSz", w.SECT, w=width, h=height, orient=orient, code=None)
    if any(name in opts for name in MARGINS):
        values = {k: length(opts[k]) if k in opts else round(prior[k] * 20) for k in MARGINS}
        w.set_prop(section, "pgMar", w.SECT, **values)
    region = measure(section)
    if (
        region["width"] - region["left"] - region["right"] - region["gutter"] < 36
        or region["height"] - region["top"] - region["bottom"] < 36
    ):
        raise ValueError("用紙に対して余白が大きすぎます。")
    if {"columns", "gap", "separator"} & opts.keys():
        count = integer(opts.get("columns", option(section, "cols", "num", "1")), 1, 8)
        gap = length(opts["gap"]) if "gap" in opts else int(str(option(section, "cols", "space", length(8))))
        if (
            region["width"] - region["left"] - region["right"] - region["gutter"]
            < (count - 1) * gap / 20 + count * 25
        ):
            raise ValueError("段数と段間隔を小さくしてください。")
        cols = w.set_prop(
            section,
            "cols",
            w.SECT,
            num=count,
            space=gap,
            equalWidth=1,
            sep=choice(
                opts.get("separator", "1" if option(section, "cols", "sep") in {"1", "true", "on"} else "0"),
                {"0", "1"},
            ),
        )
        for col in list(cols):
            cols.remove(col)
    if orientation := opts.get("direction"):
        w.set_prop(section, "textDirection", w.SECT, val=choice(orientation, DIRECTION))
    if "start" in opts or "number" in opts:
        n = w.set_prop(section, "pgNumType", w.SECT, fmt=choice(opts.get("number", "decimal"), NUMBER))
        if "start" in opts:
            w.put(n, start=None if opts["start"] == "-" else integer(opts["start"], 0, 32767))
    if "first" in opts:
        w.set_prop(section, "titlePg", w.SECT, val=choice(opts["first"], {"0", "1"}))
    for key, tag in (("mirror", "mirrorMargins"), ("even", "evenAndOddHeaders")):
        if key in opts:
            w.set_prop(settings(doc), tag, SETTINGS, val=choice(opts[key], {"0", "1"}))
    if "lines" in opts:
        n = integer(opts["lines"], 0, 100)
        if n:
            w.set_prop(section, "lnNumType", w.SECT, countBy=n, start=0, restart="newPage")
        else:
            w.remove(section.find("{*}lnNumType"))
    if border := opts.get("pageBorder"):
        if border == "none":
            w.remove(section.find("{*}pgBorders"))
        else:
            group = w.set_prop(section, "pgBorders", w.SECT, offsetFrom="page")
            for edge in ("top", "left", "bottom", "right"):
                w.set_prop(
                    group,
                    edge,
                    ["top", "left", "bottom", "right"],
                    val=choice(border, {"single", "double", "dotted"}),
                    sz=6,
                    space=20,
                    color="505050",
                )


def reference(section, kind, placement):
    if section is None:
        return None
    return next((n for n in section.findall("{*}" + kind + "Reference") if w.attr(n, "type") == placement), None)


def linked(doc, index, kind, placement):
    for n in reversed(sections(doc)[:index]):
        item = reference(n, kind, placement)
        if item is not None:
            rid = item.get(q(doc.pkg.namespaces["r"], "id"))
            return doc.pkg.links[doc.pkg.main][rid][1]
    return None


def watermark(root, label):
    p = child(root, "p")
    vml = child(child(p, "r"), "pict")
    style = "position:absolute;margin-left:0;margin-top:0;width:240pt;height:90pt;rotation:315;z-index:-251654144;mso-position-horizontal:center;mso-position-horizontal-relative:margin;mso-position-vertical:center;mso-position-vertical-relative:margin"
    base = xml.SubElement(
        vml,
        q(V, "shapetype"),
        nsmap={"v": V, "o": OFFICE},
        id="_x0000_t136",
        coordsize="21600,21600",
        adj="10800",
        path="m@7,l@8,m@5,21600l@6,21600e",
    )
    base.set(q(OFFICE, "spt"), "136")
    equations = xml.SubElement(base, q(V, "formulas"))
    for formula in (
        "sum #0 0 10800",
        "prod #0 2 1",
        "sum 21600 0 @1",
        "sum 0 0 @2",
        "sum 21600 0 @3",
        "if @0 @3 0",
        "if @0 21600 @1",
        "if @0 0 @2",
        "if @0 @4 21600",
    ):
        xml.SubElement(equations, q(V, "f"), eqn=formula)
    xml.SubElement(base, q(V, "path"), textpathok="t")
    xml.SubElement(base, q(V, "textpath"), on="t", fitshape="t")
    shape = xml.SubElement(
        vml,
        q(V, "shape"),
        nsmap={"v": V, "o": OFFICE},
        id="PowerPlusWaterMarkObject0001",
        type="#_x0000_t136",
        style=style,
        fillcolor="#C6C6C6",
        stroked="f",
    )
    xml.SubElement(shape, q(V, "fill"), opacity=".4")
    xml.SubElement(
        shape,
        q(V, "textpath"),
        style='font-family:"Yu Gothic";v-text-kern:t',
        trim="t",
        fitpath="t",
        string=limited(label, 80),
    )


def populate(root, value, opts):
    line = child(root, "p")
    word_child(child(line, "pPr"), "jc", val=choice(opts.get("align", "center"), {"left", "center", "right"}))
    for part in re.split(r"(\{PAGE\}|\{NUMPAGES\}|\{SECTIONPAGES\})", value):
        if part in {"{PAGE}", "{NUMPAGES}", "{SECTIONPAGES}"}:
            field = word_child(line, "fldSimple", instr=" " + part[1:-1] + " ")
            word_text(child(field, "r"), "1")
        elif part:
            word_text(child(line, "r"), part)
    if opts.get("watermark"):
        watermark(root, opts["watermark"])


def header(doc, target, value, opts):
    kind = choice(opts["story"], STORIES)
    placement = choice(opts.get("placement", "default"), PLACEMENT)
    action = choice(opts.get("action", "set"), {"set", "unlink", "inherit", "blank"})
    index = int(target)
    section = get(doc, index, edit=True)
    pkg = doc.pkg
    ref = reference(section, kind, placement)
    path = linked(doc, index, kind, placement)
    if action == "inherit" and index == 1:
        raise ValueError("第1節は前節と連動できません。")
    existing = pkg.trees[path] if path else None
    if action == "unlink" and ref is not None:
        raise ValueError("この節はすでに独立しています。")
    if ref is not None:
        rid = ref.get(q(pkg.namespaces["r"], "id"))
        total = sum(n.get(q(pkg.namespaces["r"], "id")) == rid for n in doc.root.iter("{*}" + kind + "Reference"))
        if total == 1:
            if existing is not None and any(
                local(n) in {"drawing", "sdt", "tbl", "object"} for n in existing.iter("*")
            ):
                raise ValueError("図・表を含む欄はWordで編集してください。")
            pkg.remove_part(pkg.main, path)
        section.remove(ref)
    if action == "inherit":
        return
    if action == "unlink" and existing is not None:
        if pkg.links.get(path):
            raise ValueError("関連部品があるため複製できません。")
        part = deepcopy(existing)
    else:
        name = "hdr" if kind == "header" else "ftr"
        part = xml.Element(q(doc.ns, name), nsmap={"w": doc.ns})
        populate(part, value if action == "set" else "", opts)
    rid = pkg.attach(pkg.main, part_name(pkg, "", kind), part, WORD + kind + "+xml", kind)
    ref = ordered(section, kind + "Reference", w.SECT, multiple=True)
    w.put(ref, type=placement)
    ref.set(q(pkg.namespaces["r"], "id"), rid)
    if placement == "first":
        w.set_prop(section, "titlePg", w.SECT, val=1)
    if placement == "even":
        w.set_prop(settings(doc), "evenAndOddHeaders", SETTINGS, val=1)


def switch(doc, key):
    return any(w.on(doc.pkg.trees[path].find("{*}" + key)) for path in doc.pkg.targets(doc.pkg.main, "settings"))


def option(section, tag, name="val", default=None):
    return w.attr(section.find("{*}" + tag), name, default) if section is not None else default


def next_page(page, section, parity):
    kind = option(section, "type", default="nextPage")
    if kind == "continuous":
        return page
    current = page + 1
    side = {"evenPage": 0, "oddPage": 1}.get(str(kind))
    start = option(section, "pgNumType", "start")
    if side is None and parity and start is not None:
        side = int(start) % 2
    return current + int(side is not None and side != current % 2)

"""新しく入力した式の拡張識別子と動的配列のメタデータを組み立てる。"""

from lxml import etree as xml

from packages.model.src.office_create import bounds, child, coords
from packages.model.src.office_formula import tokens
from packages.model.src.office_functions import EXCEL_2019_ERRORS
from packages.model.src.office_package import SHEET, q

FUTURE = frozenset(
    "IFS CONCAT MAXIFS MINIFS XLOOKUP XMATCH IFNA TEXTJOIN TEXTSPLIT TEXTBEFORE TEXTAFTER "
    "STDEV.S FILTER SORT SORTBY UNIQUE SEQUENCE LET LAMBDA ANCHORARRAY SINGLE".split()
)
DYNAMIC = frozenset("FILTER SORT SORTBY UNIQUE SEQUENCE TEXTSPLIT LAMBDA ANCHORARRAY".split())
XDA = "http://schemas.microsoft.com/office/spreadsheetml/2017/dynamicarray"


def enclosing_table(book, key):
    row, col = coords(key[1])
    for name, (sheet, area, _, _) in book.tables.items():
        top, left, bottom, right = bounds(area)
        if key[0] == sheet and top < row <= bottom and left <= col <= right:
            return name
    return ""


def unavailable(formula):
    calls = tokens(formula)
    return sorted(
        {
            name
            for i, (kind, text, *_) in enumerate(calls[:-1])
            if kind == "name"
            and calls[i + 1][1] == "("
            and (name := text.upper().removeprefix("_XLFN.").removeprefix("_XLWS.")) in EXCEL_2019_ERRORS
        }
    )


def native_formula(source, table_name=""):
    components = tokens(source)
    parts = []
    offset = 0
    dynamic = False
    parameters = set()
    stack = []
    for i, (kind, text, start, end) in enumerate(components):
        parts.append(source[offset:start])
        name = text.upper().removeprefix("_XLFN.").removeprefix("_XLWS.")
        previous = components[i - 1][1].upper() if i else ""
        following = components[i + 1][1] if i + 1 < len(components) else ""
        if kind == "table":
            label, _, items = text.partition("[")
            label = label or table_name
            if not label:
                raise ValueError("構造化参照のテーブル名を指定してください。")
            if items.startswith("@"):
                column = items[1:-1].removeprefix("[").removesuffix("]")
                items = "[#This Row],[" + column + "]]"
            text = label + "[" + items
        if text == "(":
            stack.append(previous.removeprefix("_XLFN."))
        elif text == ")" and stack:
            stack.pop()
        if kind == "name" and following == "(" and name in FUTURE:
            text = "_xlfn." + ("_xlws." if name in {"FILTER", "SORT"} else "") + name
            dynamic |= name in DYNAMIC
        elif kind == "name" and "LAMBDA" in stack and not name.startswith("_XLPM."):
            if stack[-1] == "LAMBDA" and following == ",":
                parameters.add(name)
            if name in parameters:
                text = "_xlpm." + text
        if text == "#" and i and components[i - 1][0] == "cell":
            n = 4 if i > 1 and components[i - 2][0] == "qualifier" else 2
            parts.insert(len(parts) - n, "_xlfn.ANCHORARRAY(")
            text = ")"
            dynamic = True
        if text == "@" and following and components[i + 1][0] in ("cell", "qualifier"):
            if i != 0:
                raise ValueError("式中の暗黙の交差はSINGLE関数で指定してください。")
            rest = source[end:]
            if any(c[0] == "op" and c[1] != ":" for c in components[i + 1 :]):
                raise ValueError("暗黙の交差の範囲を確認してください。")
            return "_xlfn.SINGLE(" + rest + ")", False
        parts.append(text)
        offset = end
    result = "".join(parts) + source[offset:]
    if len(result) > 8192:
        raise ValueError("Excelで保存する式は拡張名を含め8,192文字以内です。")
    return result, dynamic


def metadata(book):
    pkg = book.pkg
    paths = pkg.targets(pkg.main, "sheetMetadata")
    if paths:
        meta = pkg.trees[paths[0]]
        types = meta.findall("{*}metadataTypes/{*}metadataType")
        for index, group in enumerate(meta.findall("{*}cellMetadata/{*}bk"), 1):
            item = group.find("{*}rc")
            if item is not None and types[int(item.attrib["t"]) - 1].get("name") == "XLDAPR":
                return str(index)
        raise ValueError("既存のセルメタデータと動的配列を統合できません。")
    meta = xml.Element(q(book.x, "metadata"), nsmap={None: book.x, "xda": XDA})
    flags = (
        "copy pasteAll pasteValues merge splitFirst rowColShift clearFormats clearComments assign coerce cellMeta"
    )
    child(
        child(meta, "metadataTypes", count=1),
        "metadataType",
        name="XLDAPR",
        minSupportedVersion=120000,
        **dict.fromkeys(flags.split(), 1),
    )
    entry = child(child(meta, "futureMetadata", name="XLDAPR", count=1), "bk")
    ext = child(child(entry, "extLst"), "ext", uri="{bdbb8cdc-fa1e-496e-a857-3c3f30c029c3}")
    xml.SubElement(ext, q(XDA, "dynamicArrayProperties"), fDynamic="1", fCollapsed="0")
    child(child(child(meta, "cellMetadata", count=1), "bk"), "rc", t=1, v=0)
    pkg.attach(
        pkg.main, pkg.main.rpartition("/")[0] + "/metadata.xml", meta, SHEET + "sheetMetadata+xml", "sheetMetadata"
    )
    return "1"

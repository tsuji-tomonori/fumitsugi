"""新規作成と配布用の最小構成。原本の部品や関連先を配布物へコピーしない。"""

import re
from decimal import Decimal

from lxml import etree as xml

from packages.model.src.office_package import (
    CT,
    FORMATS,
    PREFIX,
    REL,
    SHEET,
    STRICT,
    WORD,
    R,
    W,
    X,
    archive,
    q,
    relation_file,
    serialize,
)

SPACE = "{http://www.w3.org/XML/1998/namespace}space"
SHEET_TITLE = re.compile(r"[^\\/?*\[\]:\x00-\x1f]{1,31}")
ADDRESS = re.compile(r"\$?([A-Z]{1,3})\$?([1-9][0-9]{0,6})", re.ASCII)
XLSX_ROWS, XLSX_COLS = 1048576, 16384


def sheet_title(name):
    if (
        not SHEET_TITLE.fullmatch(name)
        or name != name.strip("'")
        or not name.strip()
        or name.casefold() == "history"
    ):
        raise ValueError("シート名は31文字以内で、予約文字や先頭・末尾の引用符を避けてください。")
    return name


def coords(ref):
    if not (match := ADDRESS.fullmatch(ref.upper())):
        raise ValueError("セルはA1形式で指定してください。")
    column = 0
    for char in match[1]:
        column = column * 26 + ord(char) - 64
    row = int(match[2])
    if row > XLSX_ROWS or column > XLSX_COLS:
        raise ValueError("Excelのシート範囲を超えています。")
    return row, column


def address(row, column):
    if not 1 <= row <= XLSX_ROWS or not 1 <= column <= XLSX_COLS:
        raise ValueError("Excelのシート範囲を超えています。")
    label = ""
    while column:
        column, digit = divmod(column - 1, 26)
        label = chr(65 + digit) + label
    return label + str(row)


def bounds(ref, maximum=250_000):
    first, _, last = ref.partition(":")
    r1, c1 = coords(first)
    r2, c2 = coords(last or first)
    if r2 < r1 or c2 < c1 or (r2 - r1 + 1) * (c2 - c1 + 1) > maximum:
        raise ValueError("範囲の順序またはセル数を確認してください。")
    return r1, c1, r2, c2


def quoted(name):
    return "'" + name.replace("'", "''") + "'!"


def child(parent, tag, **attrs):
    node = xml.SubElement(parent, q(xml.QName(parent).namespace, tag))
    node.attrib.update({k: str(v) for k, v in attrs.items()})
    return node


def word_child(parent, tag, **attrs):
    ns = xml.QName(parent).namespace
    node = xml.SubElement(parent, q(ns, tag))
    node.attrib.update({q(ns, k): str(v) for k, v in attrs.items()})
    return node


def text_node(parent, value):
    node = child(parent, "t")
    node.set(SPACE, "preserve")
    node.text = value
    return node


def word_text(run, value):
    for index, part in enumerate(re.split(r"([\n\t])", value)):
        if index % 2:
            child(run, "tab" if part == "\t" else "br")
        elif part:
            text_node(run, part)


def inline(cell, value):
    if isinstance(value, bool):
        cell.set("t", "b")
        child(cell, "v").text = "1" if value else "0"
    elif type(value) in (int, float, Decimal):
        cell.set("t", "n")
        child(cell, "v").text = str(value)
    elif value is not None:
        cell.set("t", "inlineStr")
        text_node(child(cell, "is"), str(value))


def relationships(entries):
    tree = xml.Element(q(REL, "Relationships"), nsmap={None: REL})
    for i, (kind, target) in enumerate(entries, 1):
        child(tree, "Relationship", Id=f"rId{i}", Type=R + "/" + kind, Target=target)
    return tree


def manifest(types):
    root = xml.Element(q(CT, "Types"), nsmap={None: CT})
    child(
        root, "Default", Extension="rels", ContentType="application/vnd.openxmlformats-package.relationships+xml"
    )
    child(root, "Default", Extension="xml", ContentType="application/xml")
    for name, value in types.items():
        child(root, "Override", PartName="/" + name, ContentType=value)
    return root


def build(main, fmt, tree, parts):
    types = {main: FORMATS[fmt]}
    files = {main: serialize(tree), "_rels/.rels": serialize(relationships([("officeDocument", main)]))}
    rels = []
    folder = main.rsplit("/", 1)[0] + "/"
    for kind, path, mime, node in parts:
        rels.append((kind, path))
        types[folder + path] = mime
        files[folder + path] = serialize(node)
    files[relation_file(main)] = serialize(relationships(rels))
    files["[Content_Types].xml"] = serialize(manifest(types))
    return archive(files)


def workbook(sheets):
    root = xml.Element(q(X, "workbook"), nsmap={None: X, "r": R})
    collection = child(root, "sheets")
    parts = []
    for i, (name, rows) in enumerate(sheets.items(), 1):
        node = child(collection, "sheet", name=sheet_title(name), sheetId=i)
        node.set(q(R, "id"), f"rId{i}")
        page = xml.Element(q(X, "worksheet"), nsmap={None: X, "r": R})
        data = child(page, "sheetData")
        for r, values in enumerate(rows, 1):
            row = child(data, "row", r=r)
            for c, value in enumerate(values, 1):
                if value is not None:
                    inline(child(row, "c", r=address(r, c)), value)
        parts.append(("worksheet", f"worksheets/sheet{i}.xml", SHEET + "worksheet+xml", page))
    child(root, "calcPr", calcId=0, fullCalcOnLoad=1)
    return build("xl/workbook.xml", "xlsx", root, parts)


def styles():
    root = xml.Element(q(W, "styles"), nsmap={"w": W})
    for i in range(10):
        key = "Heading" + str(i) if i else "Normal"
        node = word_child(root, "style", type="paragraph", styleId=key)
        word_child(node, "name", val="heading " + str(i) if i else key)
        if i:
            word_child(node, "basedOn", val="Normal")
            word_child(node, "next", val="Normal")
            word_child(node, "qFormat")
            par = word_child(node, "pPr")
            word_child(par, "keepNext")
            word_child(par, "outlineLvl", val=i - 1)
        else:
            node.set(q(W, "default"), "1")
        prop = word_child(node, "rPr")
        word_child(prop, "rFonts", ascii="Calibri", eastAsia="游明朝")
        if i:
            word_child(prop, "b")
        word_child(prop, "sz", val=max(22, 36 - 3 * i) if i else 21)
    return root


def document(paragraphs):
    root = xml.Element(q(W, "document"), nsmap={"w": W, "r": R})
    body = child(root, "body")
    for level, text in paragraphs:
        p = child(body, "p")
        if level:
            word_child(child(p, "pPr"), "pStyle", val=f"Heading{level}")
        word_text(child(p, "r"), text)
    section = child(body, "sectPr")
    word_child(section, "pgSz", w=11906, h=16838)
    word_child(section, "pgMar", top=1440, right=1440, bottom=1440, left=1440, header=720, footer=720, gutter=0)
    return build("word/document.xml", "docx", root, [("styles", "styles.xml", WORD + "styles+xml", styles())])


def blank(fmt):
    if fmt == "xlsx":
        return workbook({"Sheet1": [[""]]})
    if fmt == "docx":
        return document([(0, "")])
    raise ValueError("新規作成は xlsx または docx を選んでください。")


PROPERTY = "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
VT = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
BASE = "FumitsugiBase"


def base_version(pkg, identifier=None):
    value = custom_property(pkg, BASE, identifier)
    if value is not None and not re.fullmatch("[0-9a-f]{64}", value):
        raise ValueError("基準版の記録が壊れています。")
    return value


def custom_property(pkg, name, identifier=None):
    paths = pkg.targets("", "custom-properties")
    if len(paths) > 1:
        raise ValueError("文書プロパティが重複しています。")
    if not paths and identifier is None:
        return None
    prop, vt = (
        (STRICT + "officeDocument/customProperties", STRICT + "officeDocument/docPropsVTypes")
        if pkg.strict
        else (PROPERTY, VT)
    )
    if paths:
        tree = pkg.trees[paths[0]]
        if tree.tag != q(prop, "Properties"):
            raise ValueError("文書プロパティの形式が一致しません。")
    else:
        tree = xml.Element(q(prop, "Properties"), nsmap={None: prop, "vt": vt})
        pkg.attach("", "docProps/custom.xml", tree, PREFIX + "custom-properties+xml", "custom-properties")
    matches = [node for node in tree if node.get("name") == name]
    if len(matches) > 1:
        raise ValueError("基準版の記録が重複しています。")
    if identifier is None:
        if not matches:
            return None
        return matches[0].findtext(q(vt, "lpwstr"), "")
    if paths:
        pkg.edit(paths[0])
    if matches:
        tree.remove(matches[0])
    pid = max((int(p.attrib["pid"]) for p in tree), default=1) + 1
    node = child(tree, "property", fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}", pid=str(pid), name=name)
    xml.SubElement(node, q(vt, "lpwstr")).text = identifier
    return identifier

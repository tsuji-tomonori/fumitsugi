"""比較対象を1か所ずつ変える。製品側の検査・変換コードは使わない。"""

from io import BytesIO

from docx import Document
from docx.enum.text import WD_BREAK
from lxml import etree as xml
from openpyxl import Workbook
from openpyxl.drawing.image import Image

from tests.office_fixtures import export, files, pack_document, package, png


def regulation():
    doc = Document()
    doc.add_heading("出張規程", level=1)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_heading("申請期限", level=2)
    doc.add_paragraph("出張の3営業日前に申請します。")
    return pack_document(doc)


def image_only(raw):
    pieces = files(raw)
    book = Workbook()
    book.active.add_image(Image(BytesIO(png())), "C4")
    picture = files(export(book))
    for name in ("xl/drawings/drawing1.xml", "xl/drawings/_rels/drawing1.xml.rels", "xl/media/image1.png"):
        pieces[name] = picture[name]
    del pieces["xl/charts/chart1.xml"]
    key = "[Content_Types].xml"
    types = xml.fromstring(pieces[key])
    types.remove(next(n for n in types if n.get("PartName") == "/xl/charts/chart1.xml"))
    types.insert(0, next(n for n in xml.fromstring(picture[key]) if n.get("Extension") == "png"))
    pieces[key] = xml.tostring(types)
    return package(pieces)


def corrupt(raw, kind):
    if kind == "picture":
        return image_only(raw)
    parts = files(raw)
    if kind in ("value", "type"):
        name = "xl/worksheets/sheet1.xml"
        tree = xml.fromstring(parts[name])
        cell = tree.find(".//{*}c[@r='E4']")
        if kind == "value":
            cell.remove(cell.find("{*}f"))
        else:
            cell.set("t", "str")
    elif kind == "cache":
        name = "xl/pivotCache/pivotCacheRecords1.xml"
        tree = xml.fromstring(parts[name])
        tree[2][2].set("v", "3")
    elif kind == "relation":
        name = "xl/drawings/_rels/drawing1.xml.rels"
        tree = xml.fromstring(parts[name])
        tree[0].set("Target", "/xl/charts/missing.xml")
    elif kind == "comment":
        name = "word/comments.xml"
        tree = xml.fromstring(parts[name])
        tree.remove(tree[0])
    else:
        name = "word/document.xml"
        tree = xml.fromstring(parts[name])
        if kind == "number":
            level = tree.find(".//{*}numPr/{*}ilvl")
            level.set(next(iter(level.attrib)), "0")
        elif kind == "pages":
            line = tree.find(".//{*}br")
            line.getparent().remove(line)
        else:
            raise ValueError("検査対象を指定してください。")
    parts[name] = xml.tostring(tree, encoding="UTF-8")
    return package(parts)

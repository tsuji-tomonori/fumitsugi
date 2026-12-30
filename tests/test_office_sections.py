"""Wordの節と印刷範囲を変更し、固定位置と出力紙面を照合する。"""

import base64
from io import BytesIO

from docx import Document
from pypdf import PdfReader

from packages.model.src import office_sections as sections
from packages.model.src import office_word as w
from packages.model.src.office_create import document
from packages.model.src.office_paper import format_number
from packages.model.src.office_pdf import MM
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, roundtrip, section_policy


def basic():
    return opened(document([(0, "甲"), (0, "乙"), (0, "丙")]), "docx")


def test_office_474_1_sections(client, expected_error):
    """ページ表示と連続表示に使う節別の用紙・縦横・余白・綴じ代・見開き・段組みと6種類の区切りを指定できる。"""
    d = section_policy()
    assert "pageSetup" in roundtrip(client, d)["commands"]
    native = Document(BytesIO(d.pkg.raw))
    assert len(native.sections) == 3
    body, appendix = native.sections[1:]
    assert round(body.page_width.mm) == round(appendix.page_height.mm) == 210
    assert round(body.page_height.mm) == round(appendix.page_width.mm) == 297
    assert [
        round(v.mm)
        for v in (body.left_margin, body.top_margin, body.right_margin, body.bottom_margin, body.gutter)
    ] == [20, 25, 20, 25, 5]
    assert d.pages == [1, 3, 3, 4] and d.vertical == set()
    assert w.attr(d.sections[1].find("{*}cols"), "num") == "2"
    assert sections.switch(d, "mirrorMargins")
    for kind, count in {
        "column": 1,
        "page": 2,
        "oddPage": 3,
        "evenPage": 2,
        "nextPage": 2,
        "continuous": 1,
    }.items():
        d = edit(basic(), "pageSetup", 1, columns=2, gap=6, top=10, bottom=10)
        d = edit(d, "pageSetup", 1, separator=1)
        d = edit(d, "sectionBreak", 1, **{"break": kind})
        pages = d.paper("-")["pages"]
        assert len(pages) == count == d.page_count
        assert d.pages == [1, count, count]
        if kind == "column":
            first, next_col, _ = pages[0]["anchors"]
            assert first[2] == next_col[2] and next_col[1] > 300
            assert w.on(d.sections[0].find("{*}cols"), "sep")
        if kind == "continuous":
            d = edit(d, "pageSetup", 2, orientation="landscape", direction="tbRl")
            assert len(d.paper("-")["pages"]) == 2
        if kind == "oddPage":
            assert pages[1]["blank"]
            with expected_error(ValueError, match="節区切り"):
                edit(d, "sectionBreak", 1, **{"break": "page"})
    for options in (dict(columns=8, gap=100), dict(left=220), dict(top=290), dict(paper="変型"), dict(gutter=-2)):
        with expected_error(ValueError):
            edit(basic(), "pageSetup", 1, **options)


def content(page):
    return " ".join(row[3] for row in page["lines"])


def test_office_474_2_headers(client, expected_error):
    """奇偶・先頭別のヘッダーとフッターを連動・解除し、番号形式と開始・総数、行番号、透かしと罫線を切り替えられる。"""
    d = section_policy()
    assert "header" in roundtrip(client, d)["commands"]
    cover, blank, body, appendix = d.paper("-")["pages"]
    assert not blank["lines"] and content(cover) == "表紙"
    assert content(body) == "出張規程 2 五日前に申請 出張規程 1 / 4"
    assert body["watermark"] == "確認中" and len(body["boxes"]) == 2
    assert content(appendix) == "横別表 偶数 2"
    assert round(body["left"] / MM) == 25
    assert sections.linked(d, 3, "header", "default") == sections.linked(d, 2, "header", "default")
    d = edit(d, "header", 3, story="header", action="unlink")
    assert sections.linked(d, 3, "header", "default") != sections.linked(d, 2, "header", "default")
    with expected_error(ValueError, match="独立"):
        edit(d, "header", 3, story="header", action="unlink")
    with expected_error(ValueError, match="前節"):
        edit(d, "header", 1, story="footer", action="inherit")
    d = edit(d, "header", 3, story="header", action="inherit")
    d = edit(d, "pageSetup", 3, start=14, number="lowerRoman", first=1)
    d = edit(d, "header", 3, "別紙", story="header", placement="first", align="left")
    d = edit(d, "header", 3, "{PAGE}/{SECTIONPAGES}", story="footer", placement="first", align="right")
    assert "別紙 xiv/1" in content(d.paper("-")["pages"][-1])
    d = edit(d, "header", 3, story="header", placement="first", action="blank")
    d = edit(d, "pageSetup", 2, lines=0, pageBorder="none", mirror=0)
    d = edit(d, "pageSetup", 3, start="-", number="upperRoman")
    plan = d.paper("-")["pages"]
    assert content(plan[-1]) == "横別表 II/1"
    assert not plan[-2]["boxes"] and " 2 " not in content(plan[-2])
    assert (
        format_number(1234, "japaneseCounting") == "千二百三十四" and format_number(0, "japaneseCounting") == "0"
    )
    assert format_number(49, "upperRoman") == "XLIX"


def test_office_474_3_word_print(client):
    """見出しと次段落、段落の分割禁止、孤立行を紙面に反映し、印刷プレビューと同一の範囲・位置・ページ数でPDFを取得できる。"""
    d = section_policy()
    pages = d.paper("-")["pages"]
    anchors = [(i, x, y) for i, p in enumerate(pages, 1) for _, x, y in p["anchors"]]
    for (i, x, y), (j, a, b) in zip(
        anchors, [(1, 72, 72), (3, 70.8, 70.8), (3, 70.8, 98.4), (4, 72, 72)], strict=True
    ):
        assert i == j and ((x - a) ** 2 + (y - b) ** 2) ** 0.5 <= 2 * MM
    api = Client(client)
    api.load(d.pkg.raw, "docx")
    for area, count in (("-", 4), ("2:3", 1)):
        change = {"kind": "printPreview", "target": area}
        plan = api.run("analyze", change=change)["analysis"]
        assert len(plan["pages"]) == count
        change["options"] = {"confirm": plan["fingerprint"]}
        file = api.run("analyze", change=change, consent=True)["analysis"]["file"]
        check = PdfReader(BytesIO(base64.b64decode(file["data"])))
        assert len(check.pages) == count
        text = [p.extract_text().replace("\n", "") for p in check.pages]
        assert "五日前に申請" in "".join(text) and "確認中" in "".join(text)
        if area == "-":
            assert text[0] == "表紙" and not text[1] and "偶数 2" in text[3]
        else:
            assert "表紙" not in text[0] and "横別表" not in text[0]
    doc = opened(document([(0, "前"), (1, "見出し"), (0, "甲\n乙\n丙")]), "docx")
    doc = edit(doc, "pageSetup", 1, paper="A5", top=84, bottom=100)
    doc = edit(doc, "paragraphFormat", "1:3", line=24, lineRule="exact", keepNext=0, widowControl=0)
    assert content(doc.paper("-")["pages"][0]) == "前 見出し 甲"
    doc = edit(doc, "paragraphFormat", 3, widowControl=1)
    assert content(doc.paper("-")["pages"][0]) == "前 見出し"
    doc = edit(doc, "paragraphFormat", 2, keepNext=1)
    assert content(doc.paper("-")["pages"][0]) == "前"
    doc = edit(doc, "paragraphFormat", 3, widowControl=0, keepLines=1)
    assert content(doc.paper("-")["pages"][-1]) == "甲 乙 丙"

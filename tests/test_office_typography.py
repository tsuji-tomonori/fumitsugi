"""Wordでの再編集用に文字範囲、段落とスタイル定義を分ける。"""

from io import BytesIO

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_UNDERLINE

from packages.model.src import office_typography as typography
from packages.model.src.office_create import document
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, roundtrip, type_policy


def test_office_472_1_character_style(client, expected_error):
    """文字範囲に和欧フォント・サイズ・色・太字・斜体・下線・取り消し線・上下付き・マーカー・間隔・網掛け・罫線を設定し、混在を確認してコピー・解除できる。"""
    doc = type_policy()
    assert "font" in roundtrip(client, doc)["commands"]
    first, rest = Document(BytesIO(doc.pkg.raw)).paragraphs[1].runs
    assert first.text == "5営業日" and rest.text == "前に申請します。"
    assert first.bold and first.italic and first.font.strike and first.underline == WD_UNDERLINE.DOUBLE
    assert first.font.superscript and first.font.size.pt == 11.5 and first.font.name == "Calibri"
    assert str(first.font.color.rgb) == "003399" and not rest.font.superscript
    assert "混在" in typography.inspect(doc, "2", {})["source"]
    info = typography.inspect(doc, "2", {"span": "1:4"})["format"]
    assert info["highlight"] == "yellow" and info["shading"] == "CCFFEE" and info["border"] == "dashed"
    assert info["spacing"] == "40" and info["eastAsia"] == "游明朝"
    with expected_error(ValueError, match="混在"):
        edit(doc, "font", 4, action="copy", **{"from": "2"})
    doc = edit(doc, "font", 4, action="copy", **{"from": "2/1:2"})
    assert typography.inspect(doc, "4", {})["format"]["size"] == 11.5
    doc = edit(doc, "font", 4, action="clear")
    assert typography.inspect(doc, "4", {})["format"]["size"] == 10.5
    doc = edit(doc, "font", 4, span="1", vertAlign="subscript", width=90, b=0)
    assert Document(BytesIO(doc.pkg.raw)).paragraphs[3].runs[0].font.subscript
    for opts in (
        {"size": 12.3},
        {"span": "0:1"},
        {"span": "2:99"},
        {"width": 900},
        {"color": "orange"},
        {"u": "notSupported"},
    ):
        with expected_error(ValueError):
            edit(opened(doc.pkg.raw, "docx"), "font", 1, **opts)


def test_office_472_2_paragraph_style(client, expected_error):
    """段落の配置・左右インデント・字下げとぶら下げ・前後間隔・固定と倍数の行間・タブとリーダーを指定し、本文を変えずに設定を再利用できる。"""
    doc = type_policy()
    assert "paragraphFormat" in roundtrip(client, doc)["commands"]
    p = Document(BytesIO(doc.pkg.raw)).paragraphs[1]
    assert p.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY
    props = p.paragraph_format
    assert (props.left_indent.pt, props.right_indent.pt, props.first_line_indent.pt) == (20, 12, -10)
    assert (props.space_before.pt, props.space_after.pt, props.line_spacing.pt) == (6, 9, 18)
    assert [stop.position.pt for stop in props.tab_stops] == [72, 144]
    assert doc.lines[2] == p.text and "\t" not in doc.lines[2]
    doc = edit(doc, "paragraphFormat", 1, action="copy", **{"from": "2"})
    assert doc.heading(doc.paragraph(1)) == 1 and doc.view("1")["rows"][0]["layout"]["hanging"] == "200"
    for level in ("left", "center", "right", "distribute"):
        doc = edit(
            doc, "paragraphFormat", 1, align=level, firstLine=10, lineRule="auto", line="1.5", tabs="-", keepNext=1
        )
        r = doc.view("1")["rows"][0]
        assert r["layout"]["jc"] == level and r["layout"]["firstLine"] == "200" and "hanging" not in r["layout"]
    p = Document(BytesIO(doc.pkg.raw)).paragraphs[0]
    assert p.paragraph_format.line_spacing == 1.5 and len(p.paragraph_format.tab_stops) == 0
    for settings in (
        {"firstLine": 4, "hanging": 1},
        {"tabs": "45"},
        {"tabs": "30/left/dot,20/left/dot"},
        {"line": -1},
    ):
        with expected_error(ValueError):
            edit(opened(doc.pkg.raw, "docx"), "paragraphFormat", 2, **settings)


def test_office_472_3_inherit_and_override(client, expected_error):
    """標準と見出し1〜9を使い、基準と次のスタイル・テーマ・文字と段落の書式を継承して、一括変更・解除・取り消し後も直接指定を保つ。"""
    original = type_policy()
    doc = edit(original, "font", "Heading1", action="style", size=19)
    one, _, two, _ = doc.view("1:")["rows"]
    assert one["segments"][0]["style"]["size"] == 19
    assert [r["style"]["size"] for r in two["segments"]] == [13, 19]
    assert all(r["style"]["ascii"] == "Arial" for r in two["segments"])
    assert one["level"] == two["level"] == 1
    doc = edit(doc, "style", "TitleRule", "条文", action="modify", basedOn="Heading2", next="Normal")
    assert doc.heading(doc.paragraph(1)) == 2
    doc = edit(doc, "style", "Point", "要点", type="character", action="create")
    doc = edit(doc, "font", "Point", action="style", theme="major", size=14)
    doc = edit(doc, "style", 4, "Point", span="1:2", type="character", action="apply")
    assert typography.inspect(doc, "4", {"span": "1:2"})["format"]["eastAsiaTheme"] == "majorEastAsia"
    doc = edit(doc, "style", 4, span="1:2", type="character", action="reset")
    doc = edit(doc, "style", 1, action="reset")
    assert doc.heading(doc.paragraph(1)) == 0
    for key, settings in (
        ("Point", dict(action="create")),
        ("Heading2", dict(action="modify", basedOn="TitleRule")),
        ("TitleRule", dict(action="modify", next="Point")),
        ("Point", dict(action="modify", type="character", next="Normal")),
    ):
        with expected_error(ValueError):
            edit(opened(doc.pkg.raw, "docx"), "style", key, **settings)
    levels = opened(document([(i, str(i)) for i in range(10)]), "docx")
    assert [p["level"] for p in levels.view("1:")["rows"]] == list(range(10))
    flow = Client(client)
    flow.load(original.pkg.raw, "docx")
    flow.change("font", "Heading1", options={"action": "style", "size": "19"})
    assert flow.run("undo")["view"]["rows"][0]["segments"][0]["style"]["size"] == 16
    result = flow.run("redo")["view"]["rows"]
    assert result[0]["segments"][0]["style"]["size"] == 19 and result[2]["segments"][0]["style"]["size"] == 13

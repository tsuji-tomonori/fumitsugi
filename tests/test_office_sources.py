"""Wordの注、書誌情報と数式を編集後の参照先まで照合する。"""

from base64 import b64decode

from lxml import etree as xml

from packages.model.src import office_bibliography as bib
from packages.model.src import office_equation as eq
from packages.model.src import office_footnotes as notes
from packages.model.src import office_math_picture as graphic
from packages.model.src.office_create import child, document
from packages.model.src.office_package import Package, q
from packages.model.src.office_references import fields
from packages.model.src.office_workspace import opened, project
from tests.office_fixtures import (
    Client,
    citation_policy,
    edit,
    equation_policy,
    files,
    modify,
    note_policy,
    roundtrip,
)


def fresh(d):
    return opened(d.pkg.raw, "docx")


def test_office_479_1_footnotes(client, expected_error):
    """節ごとの脚注と文末脚注を移動・変換して番号と相互参照を更新し、連番、区切り線、注の本文と削除対象を確認できる。"""
    before = note_policy(after=False)
    assert fields(before)[0].display == "2"
    d = note_policy()
    assert "footnote" in roundtrip(client, d)["commands"]
    assert fields(d)[0].display == "1"
    assert [s["number"] for s in d.view("1:")["footnotes"]] == ["1", "1", "i", "2"]
    assert [s["section"] for s in d.view("1:")["footnotes"]] == [1, 2, 2, 2]
    assert "注記欄" in d.pkg.files["word/footnotes.xml"].decode()
    d = edit(d, "noteLayout", 2, type="footnote", restart="continuous", separator="standard")
    assert [s["number"] for s in d.view("4:")["footnotes"]] == ["2", "i", "3"]
    d = edit(d, "editFootnote", 1, action="convert")
    assert "文末脚注" == d.view("3")["footnotes"][0]["label"]
    assert fields(d)[0].display == "i" and d.lines[7] == "関連の注i"
    d = edit(d, "editFootnote", 1, "領収書を保存", action="edit")
    assert d.view("3")["footnotes"][0]["text"] == "領収書を保存"
    d = edit(d, "noteLayout", 1, type="endnote", number="upperRoman", start=3, separator="none")
    assert d.lines[7] == "関連の注III"
    d = edit(d, "editFootnote", 1, action="convert")
    with expected_error(ValueError, match="先に解除"):
        edit(fresh(d), "editFootnote", 1, action="remove")
    with expected_error(ValueError, match="参照を特定"):
        edit(fresh(d), "editFootnote", 1, action="unref", to=5)
    d = edit(d, "editFootnote", 1, action="unref", to=7)
    d = edit(d, "editFootnote", 1, action="remove")
    assert d.lines[7] == "関連の注" and len(d.view("1:")["footnotes"]) == 3
    d = edit(d, "bookmark", 5, "Note3", action="remove")
    d = edit(d, "editFootnote", 1, action="reference", to=2)
    assert d.view("5")["footnotes"][0]["jump"] == fields(d)[0].arg
    with expected_error(ValueError):
        edit(fresh(d), "footnote", 2, "複合フィールド")
    entry = next(notes.entries(d))
    child(entry[2], "p")
    with expected_error(ValueError, match="複数段落"):
        edit(d, "editFootnote", 1, "見直す", action="edit")
    with expected_error(ValueError, match="参照先"):
        broken = fresh(d)
        next(notes.entries(broken))[1].set(q(broken.ns, "id"), "999")
        list(notes.entries(broken))


def test_office_479_2_bibliography(client, expected_error):
    """文書内の引用タグごとに著者・題名・出版年・引用ページを管理し、出典の更新・重複と解除を各引用と文献一覧に反映できる。"""
    d = citation_policy()
    assert "cite" in roundtrip(client, d)["commands"]
    view = d.view("1:")["bibliography"]
    assert view["sources"] == [
        dict(target="Guide", author="経理課", year="2026", title="新しい旅費の手引", pages="10-30")
    ]
    assert [v["display"] for v in view["citations"]] == ["[経理課, 2026, p. 12]", "[経理課, 2026, p. 18]"]
    assert "新しい旅費の手引" in d.lines[4] and "2025" not in str(d.lines)
    assert [f.kind for f in fields(d)] == ["CITATION", "CITATION", "BIBLIOGRAPHY"]
    raw = project(d, None, "1:")[0]
    assert not any(k.startswith("customXml") for k in files(raw))
    assert "経理課".encode() not in files(raw)["word/document.xml"]
    for key, old, new in [
        ("item1.xml", b"APASixthEditionOfficeOnline.xsl", b"https://test.invalid/bad.xsl"),
        ("item1.xml", b"<b:Tag>", b"<b:URL/><b:Tag>"),
        ("itemProps1.xml", b"/bibliography", b"/other"),
    ]:
        assert Package(modify(d.pkg.raw, "customXml/" + key, old, new), "docx").locked
    for what, target, value, opts in [
        ("bibliography", "Guide", "", dict(action="remove")),
        ("bibliography", "1", "", {}),
        ("bibliography", "Other", "新しい旅費の手引", dict(author="経理課", year=2026)),
        ("cite", 2, "Guide", {}),
        ("cite", 3, "Unknown", {}),
        ("cite", 1, "Guide", dict(pages="a")),
        ("cite", 1, "Guide", dict(action="remove")),
    ]:
        with expected_error(ValueError):
            edit(fresh(d), what, target, value, **opts)
    d = edit(d, "bibliography", "Report", "年次資料", author="調査室", year=2023)
    d = edit(d, "cite", 1, "Report", pages=24)
    assert "調査室" in d.lines[4] and d.lines[4].count("旅費") == 1
    d = edit(d, "cite", 2, "Guide", action="remove")
    assert "経理課" not in d.lines[2] and "経理課" in d.lines[4]
    d = edit(d, "cite", 3, "Guide", action="remove")
    d = edit(d, "bibliography", "Guide", action="remove")
    assert "経理課" not in d.lines[4] and len(d.view("1:")["bibliography"]["sources"]) == 1
    d = citation_policy(numbered=True)
    assert d.lines[3].endswith("[1, p. 18]")
    assert d.view("1:")["bibliography"]["style"] == "IEEE"
    p = d.paragraph(4)
    closing = p[-1]
    end = xml.Element(p.tag)
    end.append(closing)
    p.addnext(end)
    from packages.model.src.office_word_table import table

    p.addnext(table(d.ns, [["[1]", "書誌情報"]], 4000))
    d.pkg.edit(d.pkg.main)
    edited = opened(d.pkg.save(), "docx")
    assert fields(edited)[-1].first != fields(edited)[-1].last
    edited = edit(edited, "bibliography", "Guide", "改訂版", author="総務課", year="2027")
    assert "改訂版" in edited.lines[6]
    edited = edit(edited, "bibliography", "-", action="style", style="APA")
    assert len(edited.paragraphs) == 4 and edited.lines[2].endswith("[総務課, 2027, p. 12]")
    tree = bib.storage(edited)
    child(tree, "Source")
    with expected_error(ValueError, match="出典タグ"):
        bib.index(tree)


def test_office_479_3_equations(client, expected_error):
    """分数・上下付き・根号・総和・積分・行列・ギリシャ文字の数式を部品のまま編集し、画像化で失う再編集性と変換後の画像を事前に確認できる。"""
    doc = equation_policy()
    forms = [n["formula"] for n in doc.view("1:")["equations"]]
    assert [r[0] for r in forms] == ["f", "sSub", "sSup", "sSubSup", "rad", "nary", "nary", "text", "matrix"]
    assert [forms[i][1] for i in (5, 6, 7)] == ["∑", "∫", "α+β=γ"]
    assert forms[8][1] == [["1", "2"], ["6", "4"]]
    assert len(eq.equations(doc)) == 9 and "media" not in "".join(doc.pkg.files)
    for expression in forms:
        png, w, h = graphic.raster(expression)
        assert w > 0 and h > 0 and b64decode(png).startswith(b"\x89PNG")
    changed = edit(doc, "mathPart", 9, 9, item=3)
    assert changed.view("9")["equations"][0]["formula"] == ["matrix", [["1", "2"], ["9", "4"]]]
    assert changed.view("1:8")["equations"] == doc.view("1:8")["equations"]
    for old, opts in [("1\t2\n3", {"type": "matrix"}), ("a", {"type": "frac"}), ("β", {"type": "invalid"})]:
        with expected_error(ValueError):
            edit(fresh(doc), "equation", 3, old, **opts)
    with expected_error(ValueError):
        graphic.raster(["text", "x" * 400])
    with expected_error(ValueError):
        graphic.raster(["text", "w" * 250])
    with expected_error(ValueError):
        graphic.raster(["text", "\U0010ffff"])
    malformed = opened(document([(0, "試験")]), "docx")
    complex_eq = xml.SubElement(malformed.paragraph(1), q(eq.MATH, "oMath"))
    with expected_error(ValueError):
        eq.formula(complex_eq)
    child(complex_eq, "func")
    assert malformed.view("1")["equations"][0]["formula"] is None
    child(complex_eq, "f")
    with expected_error(ValueError):
        eq.formula(complex_eq)
    with expected_error(ValueError):
        eq.operand(complex_eq)
    flow = Client(client)
    flow.load(doc.pkg.raw, "docx")
    result = flow.run("analyze", change=dict(kind="mathPicture", target="1"))["analysis"]
    assert "再編集" in result["source"] and result["image"].startswith("data:image/png;base64,")
    flow.change("mathPicture", 1, code=422)
    flow.change("mathPicture", 2, options={"cells": result["cells"]}, code=422)
    after = flow.change("mathPicture", 1, options={"cells": result["cells"]})["view"]
    assert len(after["equations"]) == 8 and len(after["illustrations"]) == 1
    assert len(flow.run("undo")["view"]["equations"]) == 9

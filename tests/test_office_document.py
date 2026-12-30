"""Word原本とMarkdownの編集範囲、構造と参照先の保全を検査する。"""

import base64
from io import BytesIO

from docx import Document
from docx.enum.section import WD_SECTION
from docx.shared import Cm
from lxml import etree as xml

from packages.model.src.office_create import document
from packages.model.src.office_workspace import inspect, opened
from tests.office_fixtures import Client, edit, files, pack_document, package, png


def policy():
    doc = Document()
    doc.add_heading("規程", level=1)
    text = doc.add_paragraph("経費は")
    text.add_run("5日").bold = True
    text.add_run("以内に清算します。")
    doc.add_table(rows=1, cols=1).cell(0, 0).text = "表の本体"
    doc.add_picture(BytesIO(png()), width=Cm(1))
    doc.add_section(WD_SECTION.NEW_PAGE)
    p = doc.add_paragraph("確認")
    doc.add_comment(p.runs, text="確認事項", author="校閲者")
    doc.sections[-1].header.paragraphs[0].text = "規程の見出し"
    return pack_document(doc)


def download(c, mode):
    return base64.b64decode(c.run(mode)["file"]["data"])


def test_office_471_1_document_structure(client):
    """既存Markdownと添付を変更せずにWordを別の下書きで作成・取込し、節・表・画像・スタイル・番号・校閲と部品の関連先を確認できる。"""
    c = Client(client)
    data = policy()
    body = {
        "expected": c.doc["sequence"],
        "title": "従来の文書",
        "sections": [{"heading": "原文", "text": "**出張**の手順"}],
        "attachments": [{"name": "表紙.docx", "data": base64.b64encode(data).decode()}],
    }
    rev = c.post(c.path + "/revisions", body, 201)["published"]
    assert c.run("open")["generation"] == 0
    created = c.run("create", format="docx")
    assert created["view"]["count"] == 1 and created["report"]["state"] == "原本と同一"
    loaded = c.load(data, "docx")
    view = loaded["view"]
    info = view["structure"]
    assert info["runs"] >= 8 and info["runProperties"] > 0 and info["styles"] > 10
    assert info["sections"] == 2 and view["tables"] == view["threads"] == 1
    assert {"numbering", "image", "styles", "comments", "header"} <= info["relationships"].keys()
    assert c.client.get(c.path + "/attachments/表紙.docx").content == data
    old = c.client.get(c.path).json()
    assert old["id"] == rev and old["sections"] == body["sections"]
    table = Document()
    table.add_table(rows=1, cols=1).cell(0, 0).text = "表だけ"
    loaded = c.load(pack_document(table), "docx")
    assert loaded["view"]["rows"][0]["text"] == "表だけ"


def test_office_471_2_markdown(client, expected_error):
    """見出し・太字・斜体・取消線を原文と整形表示で往復し、書き出し時の欠落を位置別に示して、表や画像の参照の移動・削除を拒否する。"""
    from packages.model.src import office_references as refs
    from packages.model.src.office_document import edit_text

    plain = opened(document([(0, "用語")]), "docx")
    text = plain.paragraph(1)
    edit_text(text, "用語", "用語")
    with expected_error(ValueError, match="分割"):
        edit_text(text, "用語", "長" * 32768)
    with expected_error(ValueError, match="単純"):
        edit_text(text, "別の文字列", "取り替え")
    with expected_error(ValueError, match="段落の範囲"):
        plain.markdown("0:2")
    plain.pkg.edit(plain.pkg.main)
    refs.simple(text, 'XE "用語"', "")
    assert inspect(plain.pkg.save(), "索引.docx")["locked"]
    data = policy()
    doc = opened(data, "docx")
    md = doc.markdown("1:")
    assert md["source"].startswith("# 規程\n\n経費は**5日**以内") and "［構造を保持 P3］" in md["source"]
    assert "画像 1件" in md["excluded"] and "ヘッダー 1件" in md["excluded"]
    before = xml.tostring(doc.tables[0])
    revised = (
        md["source"]
        .replace("# 規程", "## 出張規程")
        .replace("**5日**", "**7日**_以内_~~原則~~")
        .replace("~~以内", "~~")
    )
    doc = edit(doc, "markdown", "1:", revised)
    assert doc.markdown("1:")["source"] == revised and before == xml.tostring(doc.tables[0])
    native = Document(BytesIO(doc.pkg.raw))
    assert native.paragraphs[0].style.name == "Heading 2" and native.paragraphs[1].runs[1].bold
    assert native.paragraphs[1].runs[2].italic and native.paragraphs[1].runs[3].font.strike
    assert len(native.inline_shapes) == len(native.tables) == len(native.comments) == 1
    for target, text in (
        ("1:", revised.replace("P3", "P4")),
        ("1:", "上書き"),
        ("1", "別\n行"),
        ("2", "**未完"),
        ("1", "_**誤り_**"),
    ):
        with expected_error(ValueError):
            edit(opened(data, "docx"), "markdown", target, text)
    escaped = opened(document([(0, "[費用] * A_B #4"), (9, "深い見出し")]), "docx")
    assert escaped.markdown("2")["loss"][0]["features"] == ["outlineLvl"]
    copied = edit(escaped, "markdown", "1", escaped.markdown("1")["source"] + "です")
    assert copied.lines[1] == "[費用] * A_B #4です"
    c = Client(client)
    c.load(data, "docx")
    request = {"kind": "markdown", "target": "1:"}
    preview = c.run("analyze", change=request)["analysis"]
    request["options"] = {"confirm": preview["fingerprint"]}
    outgoing = c.run("analyze", change=request, consent=True)["analysis"]["file"]
    assert outgoing["name"].endswith(".md") and base64.b64decode(outgoing["data"]).decode() == md["source"]
    c.change("markdown", "1:", revised)
    c.run("analyze", 409, change=request, consent=True)
    c.actor("writer")
    c.run("analyze", 403, change=request, consent=True)


def test_office_471_3_immutable_word_parts(client):
    """原本と無変更の保存は同一で、単語の編集では本文以外の全部品を保ち、未知の依存や保存失敗の後も直前の版に戻せる。"""
    raw = policy()
    original = opened(raw, "docx")
    assert original.pkg.save() == raw
    flow = Client(client)
    flow.load(raw, "docx")
    result = flow.change("paragraph", 2, "経費は7日以内に清算します。")
    assert result["report"]["state"] == "原本から派生した版"
    assert download(flow, "original") == raw
    saved = files(download(flow, "editable"))
    assert all(
        saved[k] == v
        for k, v in files(raw).items()
        if k not in {"[Content_Types].xml", "_rels/.rels", "word/document.xml"}
    )
    assert Document(BytesIO(download(flow, "editable"))).paragraphs[1].runs[1].bold
    flow.change("paragraph", 3, "変換", code=422)
    assert flow.run("open")["view"]["rows"][1]["text"] == "経費は7日以内に清算します。"
    assert flow.run("undo")["report"]["state"] == "原本と同一"
    unknown = package(files(raw) | {"word/future.xml": b"<future/>"})
    assert inspect(unknown, "未知.docx")["unknown"]
    flow.load(unknown, "docx")
    flow.change("paragraph", 2, "編集", code=422)
    assert download(flow, "editable") == unknown
    flow.run("undo")
    assert download(flow, "original") == raw

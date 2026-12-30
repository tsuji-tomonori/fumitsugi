"""Wordの番号と参照の同一性を再配置・更新・削除後に照合する。"""

import base64
from io import BytesIO

from docx import Document

from packages.model.src import office_field_update
from packages.model.src import office_index as index
from packages.model.src import office_outline as outline
from packages.model.src import office_references as refs
from packages.model.src.office_create import child, document, word_child
from packages.model.src.office_workspace import opened, project
from tests.office_fixtures import Client, edit, outline_policy, roundtrip


def labels(doc):
    return [entry["label"] for entry in doc.numbers.values()]


def refresh(d, region="*", **opts):
    check = office_field_update.reproduce(d, region, opts, preview=True)
    return edit(d, "updateFields", region, cells=check["cells"], **opts)


def test_office_475_1_numbering(client, expected_error):
    """箇条書き、途中再開・継続と多段階番号を作成し、見出しと階層を変更しても第1章・第1条・(1)・アの対応を保つ。"""
    d = outline_policy()
    assert "numbering" in roundtrip(client, d)["commands"]
    assert labels(d) == ["第1章", "第1条", "第2章", "第1条", "(1)", "ア"]
    assert [e["level"] for e in d.view("1:")["chapters"]] == [1, 2, 1, 2, 3, 4]
    assert "第1章" in "".join(x[3] for x in d.paper("-")["pages"][1]["lines"])
    d = opened(document([(0, "箇条書き")] * 9), "docx")
    with expected_error(ValueError, match="継続"):
        edit(d, "numbering", 2, action="continue")
    d = edit(opened(d.pkg.raw, "docx"), "numbering", "1:2", format="bullet")
    d = edit(d, "numbering", "3:4", format="decimal", start=7)
    d = edit(d, "numbering", 5, action="continue")
    d = edit(d, "numbering", 6, action="restart", start=3)
    d = edit(d, "numbering", 7, action="continue", id="2")
    d = edit(d, "numbering", "8:9", format="nested", headings=1)
    d = edit(d, "numbering", 9, action="level", level=2, headings=1)
    assert labels(d) == ["・", "・", "7.", "8.", "9.", "3.", "10.", "1", "1.1"]
    native = Document(BytesIO(d.pkg.raw))
    assert native.paragraphs[-1].style.name == "Heading 2"
    assert native.paragraphs[-1]._p.pPr.numPr.ilvl.val == 1
    d = edit(d, "numbering", "8:9", action="clear")
    assert set(d.numbers) == set(range(1, 8))
    d = edit(d, "numbering", "8:9", format="kana", start=2, level=1)
    assert labels(d)[-2:] == ["イ", "ウ"]
    assert outline.convert(28, "lowerLetter") == "ab" and outline.convert(4, "upperRoman") == "IV"
    with expected_error(ValueError, match="目次"):
        edit(outline_policy(), "numbering", 2)
    marked = edit(opened(document([(1, "交通費"), (0, "説明"), (1, "宿泊費")]), "docx"), "comment", 2, "変更待ち")
    with expected_error(ValueError, match="校閲"):
        edit(marked, "chapter", 1, action="copy")
    with expected_error(ValueError):
        edit(opened(marked.pkg.raw, "docx"), "chapter", 2, action="move", before=3)


def test_office_475_2_contents(client, expected_error):
    """章を移動・複製し、見出し・ブックマーク・内部と外部のリンク、目次・図表番号と索引・相互参照の本文とページを更新できる。"""
    d = outline_policy()
    assert "updateFields" in roundtrip(client, d)["commands"]
    assert [d.lines[i] for i in range(2, 9)] == [
        "第1章 旅費\t2",
        "第1条 日当\t2",
        "第2章 総則\t3",
        "第1条 目的\t3",
        "(1) 対象者\t3",
        "表 1　旅費明細\t2",
        "目的, 3",
    ]
    assert d.markers["Travel"] == 9 and d.lines[13] == "申請ページ2" and d.lines[14] == "番号第1章"
    assert d.view("15")["links"][0]["target"] == 9 and not d.view("15")["links"][1]["target"]
    assert all(
        r["status"] in {"変更なし", "保持"}
        for r in office_field_update.reproduce(d, "*", {}, preview=True)["fields"]
    )
    raw, info = project(d, None, "15")
    assert info["sections"][0]["text"] == "関連移動外部"
    assert not any(rel.is_external for rel in Document(BytesIO(raw)).part.rels.values())
    d = edit(d, "paragraph", 9, "交通費")
    d = refresh(d)
    assert d.lines[2] == "第1章 交通費\t2" and d.lines[11] == "申請書は交通費"
    d = edit(d, "chapter", 9, action="copy")
    name = next(k for k in d.markers if k.endswith("_Travel"))
    copy = d.markers[name]
    assert copy == 21 and d.lines[copy] == "交通費"
    assert d.view(str(copy + 6))["links"][0]["target"] == copy
    d = edit(d, "paragraph", copy, "宿泊費")
    d = refresh(d)
    assert "申請書は交通費" in d.lines.values() and "申請書は宿泊費" in d.lines.values()
    with expected_error(ValueError, match="章の外"):
        edit(d, "chapter", d.markers[name], action="move", before=d.markers[name] + 1)
    d = opened(d.pkg.raw, "docx")
    d = edit(d, "chapter", d.markers[name], action="remove")
    assert name not in d.markers and d.markers["Travel"] > 1
    for url in (
        "file:///tmp/f",
        "#無効",
        "http://example.invalid/",
        "https://me:pass@example.invalid",
        "https://example.invalid/?key=secret",
    ):
        with expected_error(ValueError):
            edit(opened(d.pkg.raw, "docx"), "hyperlink", 1, "接続しない", url=url)
    with expected_error(ValueError, match="同名"):
        edit(d, "bookmark", 1, "travel")
    empty = opened(document([(0, ""), (0, "補足"), (0, "")]), "docx")
    toc = edit(empty, "contents", 1, type="TOC")
    assert refresh(toc).lines[1] == "該当なし"
    item = refs.fields(toc)[0]
    toc.paragraph(3).clear()
    assert index.link_target(toc, 3, iter([0])) is None
    with expected_error(ValueError, match="1,000"):
        index.render(toc, item, [{}] * 1001)
    item.command = r"TOC \h"
    assert index.collect(toc, item, [], {}) is None
    item.divider = None
    with expected_error(ValueError, match="構造"):
        index.validate(toc, item)
    for kind, reason in [
        ("text", "目次前後"),
        ("table", "表や入力欄"),
        ("review", "校閲"),
        ("lock", "ロック"),
        ("section", "節をまたぐ"),
    ]:
        sample = outline_policy()
        entry = refs.fields(sample)[0]
        top = sample.paragraph(entry.first)
        if kind == "text":
            child(top, "r")
            child(sample.paragraph(entry.last), "r")
        if kind == "table":
            child(sample.body, "sdt").append(top)
        if kind == "review":
            sample.blocks[entry.first] = {"commentReference"}
        if kind == "lock":
            from packages.model.src.office_word import put

            put(entry.start, fldLock=1)
        if kind == "section":
            child(top.find("{*}pPr"), "sectPr")
        with expected_error(ValueError, match=reason):
            index.validate(sample, entry)


def test_office_475_3_field_preview(client, expected_error):
    """更新前に命令・ロック・参照切れと差分を確認し、同じ版だけに適用する。承認版を開いても日付・ページ・番号と対象段落が変わらない。"""
    d = opened(document([(1, "総則"), (0, "作成日"), (0, "参照先"), (0, "頁"), (0, "全"), (1, "旅費")]), "docx")
    d = edit(d, "bookmark", 1, "Rule")
    for kind, target, value, options, reason in [
        ("bookmark", 2, "Rule", {"action": "remove"}, "位置"),
        ("bookmark", 2, "1test", {}, "先頭"),
        ("reference", 2, "", {"type": "REF", "name": "未登録"}, "参照先"),
        ("caption", 2, "見出し", {}, "空の段落"),
        ("indexEntry", 2, '"語"', {}, "用語"),
        ("contents", 1, "", {"type": "INDEX"}, "空の本文"),
    ]:
        with expected_error(ValueError, match=reason):
            edit(opened(d.pkg.raw, "docx"), kind, target, value, **options)
    missing = opened(d.pkg.raw, "docx")
    node = missing.root.find(".//{*}bookmarkEnd")
    node.getparent().remove(node)
    with expected_error(ValueError, match="終点"):
        refs.bookmark(missing, 1, "Rule", {"action": "remove"})
    blank = edit(opened(d.pkg.raw, "docx"), "append", 6, "")
    with expected_error(ValueError, match="同名"):
        edit(blank, "caption", 7, "", mark="Rule")
    locked = opened(document([(0, "本文")]), "docx")
    p = locked.paragraph(1)
    locked.pkg.edit(locked.pkg.main)
    refs.begin(p, "PAGE", locked=True)
    refs.end(p)
    field = refs.fields(opened(locked.pkg.save(), "docx"))[0]
    with expected_error(ValueError, match="ロック"):
        refs.erase(field)
    locked.pkg.edit(locked.pkg.main)
    word_child(child(p, "r"), "fldChar", fldCharType="begin")
    with expected_error(ValueError, match="閉じて"):
        opened(locked.pkg.save(), "docx")
    with expected_error(ValueError, match="更新できる"):
        refresh(opened(d.pkg.raw, "docx"))
    d = edit(d, "reference", 2, "初版", type="DATE", lock=1)
    d = edit(d, "reference", 3, type="REF", name="Rule")
    d = edit(d, "reference", 4, type="PAGE")
    d = edit(d, "reference", 5, type="NUMPAGES")
    d = edit(d, "hyperlink", 6, "移動", url="#Rule")
    before = d.pkg.raw
    opts = {"date": "2026-12-30"}
    proof = office_field_update.reproduce(d, "*", opts, preview=True)
    assert proof["fields"][0]["locked"] and proof["fields"][0]["before"] == "初版"
    assert proof["fields"][0]["code"].startswith("DATE") and "ロック中" in proof["source"]
    assert d.pkg.save() == before
    d = edit(d, "lockField", 1, lock=0)
    with expected_error(ValueError, match="再確認"):
        edit(d, "updateFields", "*", cells=proof["cells"], **opts)
    d = refresh(d, "2:4")
    assert d.lines[2] == "作成日初版" and d.lines[3] == "参照先総則"
    api = Client(client)
    api.load(d.pkg.raw, "docx")
    preview = api.run("analyze", change=dict(kind="updateFields", target="*", options=opts))["analysis"]
    assert preview["fields"][0]["after"] == "2026-12-30"
    old = api.generation
    api.change("updateFields", "*", code=422, options=opts)
    assert api.generation == old
    api.change("updateFields", "*", options=opts | {"cells": preview["cells"]})
    version = api.submit(api.prepare(None, "1:"))["published"]
    api.change("bookmark", 1, "Rule", options={"action": "remove"})
    data = api.run("analyze", change={"kind": "updateFields", "target": "*"})
    assert data["analysis"]["fields"][1]["status"] == "参照切れ"
    assert api.run("open")["view"]["links"][0]["kind"] == "参照切れ"
    for _ in range(2):
        check = opened(base64.b64decode(api.run("editable", revision=version)["file"]["data"]), "docx")
        assert check.markers["Rule"] == 1 and [f.display for f in refs.fields(check)] == [
            "2026-12-30",
            "総則",
            "1",
            "1",
        ]

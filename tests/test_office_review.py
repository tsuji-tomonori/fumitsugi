"""コメント、変更履歴と申請版を別々に照合する。"""

from copy import deepcopy
from io import BytesIO

from docx import Document

from packages.model.src.office_create import document
from packages.model.src.office_workspace import opened, project
from tests.office_fixtures import edit, pack_document, roundtrip


def test_office_478_1_comment_threads(client, expected_error):
    """範囲への指摘と返信を保ち、解決後も再開でき、対象を失ったコメントは別の段落に付け替えない。"""
    doc = Document()
    row = doc.add_paragraph("出張の")
    target = row.add_run("3営業日前")
    row.add_run("に申請します。")
    doc.add_comment(target, text="合成の指摘", author="合成校閲者")
    original = opened(pack_document(doc), "docx")
    key = original.review.summary()["comments"][0]["id"]
    reply = edit(original, "reply", key, "確認します")
    completed = edit(reply, "resolve", key)
    assert "reply" in roundtrip(client, completed)["commands"]
    result = completed.review.summary()
    assert result["threads"] == 2 and result["pending"] == 0
    parent, child = result["comments"]
    assert parent["resolved"] and parent["author"] == "合成校閲者"
    assert child["replyTo"] == key and child["anchored"] and child["date"].endswith("Z")
    fresh = edit(completed, "reopen", key)
    assert not fresh.review.summary()["comments"][0]["resolved"]
    assert [c.text for c in Document(BytesIO(fresh.pkg.raw)).comments] == ["合成の指摘", "確認します"]
    part = fresh.pkg.edit(fresh.pkg.main)
    for anchor in list(part.iter("{*}commentReference")):
        anchor.getparent().remove(anchor)
    missing = opened(fresh.pkg.save(), "docx")
    assert not any(row["anchored"] for row in missing.review.summary()["comments"])
    with expected_error(ValueError, match="返信先"):
        edit(missing, "reply", key, "別の段落に付けない")
    with expected_error(ValueError, match="コメントを選択"):
        edit(fresh, "resolve", "99")
    with expected_error(ValueError, match="4000文字"):
        edit(fresh, "comment", "1", " ")
    policy = opened(document([(1, "出張規程"), (0, "出張の3営業日前に申請します。")]), "docx")
    noted = edit(policy, "comment", "2", "期限を再確認")
    changed = edit(noted, "propose", "2", "5営業日", old="3営業日")
    assert changed.view("2", "before")["rows"][0]["text"] == "出張の3営業日前に申請します。"
    assert (
        changed.view("2", "markup")["rows"][0]["text"] == "出張の［削除 3営業日］［追加 5営業日］前に申請します。"
    )
    with expected_error(ValueError, match="採否"):
        project(changed, None, "1:")
    agreed = edit(edit(changed, "reply", "0", "採用します"), "accept", "*")
    assert agreed.lines[2] == "出張の5営業日前に申請します。"
    assert all(r["anchored"] for r in agreed.review.summary()["comments"])
    for old, new, why in [("5営業日", "5営業日", "既存"), ("見当たらない", "改訂", "一意")]:
        with expected_error(ValueError, match=why):
            edit(opened(agreed.pkg.raw, "docx"), "propose", 2, new, old=old)
    duplicate = opened(agreed.pkg.raw, "docx")
    comments = duplicate.review.part("comments")
    comments.append(deepcopy(comments[0]))
    with expected_error(ValueError, match="重複"):
        opened(duplicate.pkg.save(), "docx")
    orphan = opened(agreed.pkg.raw, "docx")
    comments = orphan.review.part("comments")
    comments.remove(comments[0])
    with expected_error(ValueError, match="関連先"):
        opened(orphan.pkg.save(), "docx")
    unassigned = opened(agreed.pkg.raw, "docx")
    with expected_error(ValueError, match="対象"):
        unassigned.review.add_comment("単独の注釈")
    for kind in ("commentsIds", "commentsExtensible"):
        unassigned.review.part(kind)
    unassigned.review.add_comment("公開前の確認", paragraph=unassigned.paragraph(1))
    ids = unassigned.review.part("commentsIds")
    metadata = unassigned.review.part("commentsExtensible")
    assert len(ids) == len(metadata) == 1 and set(ids[0].attrib.values()) & set(metadata[0].attrib.values())
    _, public = project(agreed, None, "1:")
    assert public["sections"][0]["text"] == "出張規程\n出張の5営業日前に申請します。"


def test_office_478_2_scope(client, expected_error):
    """挿入・削除・移動・書式・表の履歴を変更前・変更後・見え消しで確認し、作成者・種類と範囲で絞って一部を保留できる。"""
    from lxml import etree as xml

    from packages.model.src import office_tracking as track
    from packages.model.src.office_changes import change_list, decision
    from packages.model.src.office_opc import W
    from tests.office_fixtures import tracking_policy

    for sample, error in [
        ("<rPr><rPrChange/></rPr>", "変更前"),
        ("<pPr><ins/></pPr>", "段落境界"),
        ("<tbl><tr><trPr><ins/></trPr></tr></tbl>", "結合"),
        ("<p><ins><r><commentReference/></r></ins></p>", "コメント"),
    ]:
        root = xml.fromstring(f'<document xmlns="{W}">{sample}</document>')
        before = xml.tostring(root)
        with expected_error(ValueError, match=error):
            decision(change_list(root, W)[0], False, W)
        assert xml.tostring(root) == before

    d = tracking_policy()
    assert "reviewInfo" in roundtrip(client, d)["commands"]
    prior = d.view("1:", "before")["rows"]
    later = d.view("1:")["rows"]
    marked = d.view("1:", "markup")["rows"]
    assert prior[3]["text"] == "終章" and later[3]["text"] == "" and "移動元" in marked[3]["text"]
    assert prior[5]["text"] == "例外" and later[5]["text"] == "例外終章" and "移動先" in marked[5]["text"]
    assert "書式変更 月末" in marked[4]["text"] and "行追加 大阪" in marked[11]["text"]
    assert not prior[11]["text"] and later[11]["text"] == "大阪"
    assert later[4]["segments"][1]["style"]["color"] == "BB1122"
    assert "color" not in prior[4]["segments"][1]["style"]
    assert "領収書" in track.query(d, "P3", {"category": "del"})["source"]
    assert "行の追加" in track.query(d, "*", {"category": "table"})["source"]
    assert [r["id"] for r in d.review.summary()["changes"] if r["category"] == "move"] == ["8", "10"]
    with expected_error(ValueError, match="採否"):
        project(d, None, "12")
    for target, opts in [("*", dict(author="なし")), ("8,5", dict(category="move")), ("P1", {})]:
        with expected_error(ValueError, match="選択"):
            edit(d, "reject", target, **opts)
    reverted = edit(opened(d.pkg.raw, "docx"), "reject", "*")
    assert len(reverted.review.changes) == 0 and reverted.lines[4] == "終章"
    assert "大阪" not in reverted.lines.values()
    assert "3営業日" in reverted.lines[2] and "領収書" in reverted.lines[3]
    moved = edit(d, "accept", 8)
    assert not any(row["category"] == "move" for row in moved.review.summary()["changes"])
    assert moved.lines[6] == "例外終章" and moved.lines[4] == ""
    chosen = tracking_policy(decide=True)
    assert chosen.lines[2] == "申請は5営業日前まで" and chosen.lines[3] == "交通費は領収書を添付"
    assert len(chosen.review.changes) == 1 and chosen.review.summary()["changes"][0]["type"] == "rPrChange"
    final = edit(chosen, "accept", "*", category="format")
    erased = edit(final, "trackRow", "1/A3", action="del")
    assert erased.view("12", "before")["rows"][0]["text"] == "大阪" and not erased.lines[12]
    assert "大阪" in edit(opened(erased.pkg.raw, "docx"), "reject", "*").lines.values()
    erased = edit(erased, "accept", "*")
    assert "大阪" not in erased.lines.values()
    add = edit(erased, "propose", 4, "（改訂）")
    assert edit(add, "accept", "*").lines[4] == "終章（改訂）"
    delete = edit(erased, "propose", 6, "", old="例外")
    assert edit(delete, "reject", "*").lines[6] == "例外"
    for kind, i, options in [
        ("trackMove", 1, dict(to=1)),
        ("trackRow", "1/A2", dict(action="ins")),
        ("trackFormat", 4, {}),
    ]:
        with expected_error(ValueError):
            edit(opened(erased.pkg.raw, "docx"), kind, i, **options)


def test_office_478_3_compare(client, expected_error):
    """複数人から受け取った版の差分を照合し、重なる提案と認証者を区別して統合し、未処理の指摘と変更を申請前に確認できる。"""
    from base64 import b64decode

    from packages.model.src.office_comparison import compare, spans
    from tests.office_fixtures import Client, files

    raw = document([(1, "出張規程"), (0, "3営業日前。証憑は領収書。"), (0, "月末")])

    def source():
        return opened(raw, "docx")

    def reviewer(label, term, value):
        doc = source()
        doc.review.author = label
        return edit(doc, "propose", 2, value, old=term)

    first = reviewer("owner", "3営業日", "5営業日")
    second = reviewer("経理", "領収書", "利用明細")
    clash = reviewer("総務", "3営業日", "7営業日")
    session = Client(client, approval=True)
    session.load(raw, "docx")
    session.actor("writer")
    session.change("comment", "1", "見出しに注意", options={"span": "1:2"})
    for n, doc in enumerate((first, second, clash)):
        article = session.source(doc.pkg.raw, "docx")
        command = dict(kind="compare", target="*")
        detail = session.run("analyze", change=command, source=article)["analysis"]
        if n == 2:
            assert "cells" not in detail and detail["conflicts"] == 1
            assert "重なる" in detail["source"]
            break
        assert "外部表示" in detail["source"]
        session.change("compare", "*", source=article, code=422)
        seen = session.change("compare", "*", source=article, options={"cells": detail["cells"]})
        assert seen["history"][-1]["actor"] == "writer"
    assert len(seen["view"]["changes"]) == 4
    assert "5営業日" in seen["view"]["rows"][1]["text"] and "利用明細" in seen["view"]["rows"][1]["text"]
    session.change("accept", "*", options={"author": "owner"}, code=422)
    check = session.run(
        "analyze", change=dict(kind="reviewInfo", target="*", options={"author": "外部表示（owner）"})
    )
    assert "2件" in check["analysis"]["source"]
    session.change("accept", "*", options={"author": "外部表示（owner）"})
    session.change("reject", "*", options={"author": "外部表示（経理）"})
    session.change("propose", 3, "翌月", options={"old": "月末"})
    caution = session.run("preview", area="1:2")["preview"]
    assert caution["review"] == dict(unresolved=1, pending=2)
    assert not session.doc.get("released")
    session.actor("owner")
    submitted = session.submit(session.prepare(None, "1:2"))
    rev = submitted["draft"]
    session.run("distribution", 404, revision=rev)
    session.vote()
    session.actor("reader")
    output = files(b64decode(session.run("distribution", revision=rev)["file"]["data"]))
    assert not any("comment" in name.lower() for name in output)
    body = output["word/document.xml"].decode()
    assert "5営業日前。証憑は領収書。" in body
    assert not any(x in body for x in ["利用明細", "3営業日", "翌月", "見出しに注意", "<w:del ", "<w:ins "])
    longer = edit(source(), "append", 1, "追記")
    assert "増減" in compare(source(), longer, "*", {}, preview=True)["source"]
    assert "ありません" in compare(source(), source(), "*", {}, preview=True)["source"]
    for current, other in [(source(), None), (source(), longer)]:
        with expected_error(ValueError):
            compare(current, other, "*", {}, preview=False)
    assert list(spans("a" * 1300, "b" * 1300)) == [(0, 1300, "b" * 1300)]
    blank = opened(document([(1, "申請"), (0, "")]), "docx")
    filled = opened(document([(1, "申請書"), (0, "新規")]), "docx")
    check = compare(blank, filled, "*", {}, preview=True)
    compare(blank, filled, "*", {"cells": check["cells"]}, preview=False)
    compared = opened(blank.pkg.save(), "docx")
    assert compared.lines == {1: "申請書", 2: "新規"} and len(compared.review.changes) == 2
    assert list(edit(compared, "reject", "*").lines.values()) == ["申請", ""]
    other = edit(source(), "hyperlink", 2, "外部", url="https://example.invalid/")
    mismatch = compare(source(), other, "*", {}, preview=True)
    assert mismatch["conflicts"] == 1 and "構造" in mismatch["source"]

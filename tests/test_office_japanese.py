"""文字の境界、和文組版、ルビと縦中横を紙面とともに確かめる。"""

from io import BytesIO

from docx import Document

from packages.model.src import office_japanese as ja
from packages.model.src import office_word as w
from packages.model.src.office_create import document
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, japanese_policy, roundtrip


def lines(text, width=40, **opts):
    parts = [{"text": text, "style": {"size": 10}}]
    return ["".join(row["text"] for row in run) for run, _ in ja.wrap(parts, opts, width)]


def test_office_473_1_japanese_layout(client, expected_error):
    """和欧と数字の間隔、禁則・ぶら下げ、英単語の途中の折返し、文字幅と字数・行数のグリッドを指定し、PDF代替書体と改行の差を確認できる。"""
    assert lines("期間は「規定」") == ["期間は", "「規定」"]
    assert lines("期間は「規定」", kinsoku=False)[0].endswith("「")
    assert lines("通知済み。明日") == ["通知済", "み。明日"]
    assert lines("通知済み。明日", overflowPunct=True) == ["通知済み。", "明日"]
    assert lines("会社名ABC") == ["会社名", "ABC"]
    assert lines("会社名ABC", wordWrap=True, autoSpaceDE=False) == ["会社名AB", "C"]
    assert ja.gap("部", "A", {}, 10) == ja.gap("5", "円", {}, 10) == 2.5
    assert ja.gap("5", "円", {"autoSpaceDN": False}, 10) == 0
    doc = japanese_policy()
    assert "pageGrid" in roundtrip(client, doc)["commands"]
    layout = doc.view("1")["rows"][0]["layout"]
    assert layout["kinsoku"] and layout["autoSpaceDN"] and layout["overflowPunct"] and not layout["wordWrap"]
    grid = doc.sections[0].find("{*}docGrid")
    assert w.attr(grid, "type") == "linesAndChars" and 380 < int(w.attr(grid, "linePitch")) < 400
    preview = doc.paper("-")
    assert all(word in preview["source"] for word in ("游明朝", "平成角ゴシック", "改行"))
    assert len(preview["pages"]) == 2
    assert round(preview["pages"][0]["anchors"][1][2], 1) == 91.4
    doc = edit(doc, "pageGrid", 2, chars=36, lines=30)
    doc = edit(doc, "pageGrid", 2, action="clear")
    for options in (dict(chars=200, lines=35), dict(chars=30, lines=200), dict(chars=0, lines=0)):
        with expected_error(ValueError):
            edit(opened(doc.pkg.raw, "docx"), "pageGrid", 1, **options)


def test_office_473_2_vertical_ruby(client, expected_error):
    """縦書きと横書き、縦中横・ルビ・圏点・組み文字をWordの部品に保ち、異体字・絵文字・結合文字を文字単位で処理する。"""
    doc = japanese_policy()
    assert "ruby" in roundtrip(client, doc)["commands"]
    assert doc.vertical == {2} and doc.pages == [1, 1, 2, 2, 2]
    assert len(list(doc.body.iter("{*}eastAsianLayout"))) == 3
    parts = doc.view("3:5")["rows"]
    assert parts[0]["vertical"] and parts[0]["segments"][0]["ruby"] == "ふみつぎ"
    assert [r["text"] for r in parts[1]["segments"] if r["style"].get("vertical")] == ["12", "30"]
    assert parts[2]["segments"][0]["style"]["em"] == "circle"
    assert parts[2]["segments"][2]["style"]["combine"]
    assert len(Document(BytesIO(doc.pkg.raw)).sections) == 2
    doc = edit(doc, "ruby", 3, "かぶしきがいしゃ", span="3:6")
    assert doc.lines[3] == "文継株式会社" and len(list(doc.root.iter("{*}ruby"))) == 2
    with expected_error(ValueError, match="文字列"):
        edit(doc, "ruby", 3, "不可", span="1:2")
    with expected_error(ValueError, match="タブ"):
        edit(opened(doc.pkg.raw, "docx"), "ruby", 3, "ふ\tみ", action="edit")
    doc = edit(doc, "ruby", 3, action="remove", index=2)
    assert doc.lines[3] == "文継株式会社" and len(list(doc.root.iter("{*}ruby"))) == 1
    clusters = ["葛\U000e0100", "か\u3099", "👩🏽‍💻", "🇯🇵", "㍻", "Ａ", "B", "ｶﾞ", "ひ"]
    text = "".join(clusters)
    assert w.characters(text) == clusters
    d = opened(document([(0, text)]), "docx")
    styled = edit(d, "font", 1, span="1:4", color="123456")
    assert styled.view("1")["rows"][0]["segments"][0]["text"] == "".join(clusters[:4])
    for point in (1, 3, 5, 7):
        with expected_error(ValueError, match="文字の途中"):
            w.boundary(text, point)
    with expected_error(ValueError, match="書体"):
        styled.paper("-")


def test_office_473_3_reconversion(client):
    """再変換で結合文字を置き換え、親文字とルビをまとめて更新し、取り消しと再実行で対応を復元できる。"""
    flow = Client(client)
    flow.load(japanese_policy().pkg.raw, "docx")
    flow.change("paragraph", 3, "校正", code=422)
    data = flow.change("ruby", 3, "ぶんけい", options={"action": "edit", "base": "文系"})
    assert data["view"]["rows"][2]["text"] == "文系株式会社"
    for action, base, reading in (("undo", "文継", "ふみつぎ"), ("redo", "文系", "ぶんけい")):
        first = flow.run(action)["view"]["rows"][2]["segments"][0]
        assert first["text"] == base and first["ruby"] == reading
    text = "ふみか\u3099な"
    flow.change("paragraph", 1, text)
    assert flow.change("paragraph", 1, "ふみかな")["view"]["rows"][0]["text"] == "ふみかな"
    assert flow.run("undo")["view"]["rows"][0]["text"] == text

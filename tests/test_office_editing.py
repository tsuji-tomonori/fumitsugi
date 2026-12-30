"""Wordの対象範囲、文字境界と貼り付けた書式を照合する。"""

from io import BytesIO

from docx import Document
from lxml import etree as xml

from packages.model.src import office_proof as proof
from packages.model.src import office_search as search
from packages.model.src.office_create import document
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, pack_document, png, text_policy


def test_office_480_1_replace(client, expected_error):
    """本文・段落範囲で全半角、かな、英字大小、ワイルドカード、書式、タブや行と段落の区切りを指定し、一致件数を確認して一括置換と取り消しができる。"""
    d = text_policy()
    assert list(d.lines.values())[:5] == ["規程", "案内 と 申請書", "記録作成（月末）", "手続き", "ガイド"]
    assert [d.heading(p) for p in d.paragraphs][:3] == [1, 0, 2]
    assert d.replace("2:4", "記*）", "", {"style": "Heading2", "wildcard": "1"}, preview=True)["paragraphs"] == [3]
    assert d.replace("2:4", "ガイド", "", {}, preview=True)["count"] == 0
    opts = dict(color="7f0040", east="游ゴシック", b="1", i="0")
    assert d.replace("*", "経費", "", opts, preview=True)["paragraphs"] == [7]
    for extra in [dict(b="0"), dict(i="1"), dict(color="000000"), dict(east="明朝")]:
        assert d.replace("*", "経費", "", opts | extra, preview=True)["count"] == 0
    assert d.replace("*", "費照", "", opts, preview=True)["count"] == 0
    raw = document(
        [
            (1, "対象外"),
            (0, "ＡbC　ｶﾞｲﾄﾞ"),
            (2, "申請"),
            (1, "対象外"),
            (0, "abc がいど"),
            (2, "申請"),
            (0, "𝄞👩‍💻ば"),
        ]
    )
    d = opened(raw, "docx")
    assert d.replace("7", "👩", "", {}, preview=True)["count"] == 0
    assert d.replace("7", "?", "", {"wildcard": "1"}, preview=True)["count"] == 3
    assert search.decode("^^p\r\n^l^t") == "^p\n\n\t"
    for term in ("", "Ａ" * 501, "**"):
        with expected_error(ValueError):
            d.replace("*", term, "", {"wildcard": "1"}, preview=True)
    assert list(search.spans("?????", search.pattern("??", {}), {})) == [(0, 2), (2, 4)]
    assert search.pattern("字", {"wildcard": "1"}) == "字"
    assert list(search.spans("ßs", search.pattern("s", {"case": "1"}), {"case": "1"})) == [(1, 2)]

    class TimedOut:
        def finditer(self, text, *, timeout):
            assert timeout == 0.4
            raise TimeoutError

    with expected_error(ValueError, match="検索条件"):
        list(search.spans("検査", TimedOut(), {}))

    client_flow = Client(client)
    client_flow.load(raw, "docx")
    opts = dict(old="abc がいど^p申請", case="1", width="1", kana="1")
    data = dict(kind="replace", target="*", value="旅費^p明細", options=opts)
    preview = client_flow.run("analyze", change=data)["analysis"]
    assert preview["count"] == 2 and preview["paragraphs"] == [2, 5] and "¶" in preview["source"]
    opts.update(count="2", cells=preview["cells"])
    for tampered in [
        data | dict(value="別の値"),
        data | dict(target="2:3"),
        data | dict(options=opts | dict(count="1")),
    ]:
        client_flow.run("edit", 422, change=tampered)
    assert client_flow.generation == 1
    updated = client_flow.run("edit", change=data)["view"]
    assert [row["text"] for row in updated["rows"]] == [
        "対象外",
        "旅費",
        "明細",
        "対象外",
        "旅費",
        "明細",
        "𝄞👩‍💻ば",
    ]
    original = client_flow.run("undo")["view"]
    assert [row["text"] for row in original["rows"]] == list(d.lines.values())
    assert client_flow.run("redo")["view"] == updated
    same = xml.tostring(d.paragraph(4))
    changed = edit(d, "replace", "*", data["value"], **opts)
    assert xml.tostring(changed.paragraph(4)) == same
    assert [changed.heading(p) for p in changed.paragraphs] == [1, 0, 2, 1, 0, 2, 0]
    preview = changed.replace("*", "費^p明", "費^t詳^l", {}, preview=True)
    joined = edit(changed, "replace", "*", "費^t詳^l", old="費^p明", count=2, cells=preview["cells"])
    assert list(joined.lines.values()) == ["対象外", "旅費\t詳\n細", "対象外", "旅費\t詳\n細", "𝄞👩‍💻ば"]
    preview = joined.replace("1", "外", "^p", {}, preview=True)
    split = edit(joined, "replace", "1", "^p", old="外", count=1, cells=preview["cells"])
    assert [split.lines[n] for n in (1, 2, 3)] == ["対象", "", "旅費\t詳\n細"]
    large = opened(document([(0, "あ" * 20001)]), "docx")
    with expected_error(ValueError, match="件数"):
        large.replace("*", "あ", "", {}, preview=True)
    with expected_error(ValueError, match="長い段落"):
        too_big = large.replace("*", "ああ", "ああああ", {}, preview=True)
        edit(large, "replace", "*", "ああああ", old="ああ", count=10000, cells=too_big["cells"])


def test_office_480_2_proofread(client, expected_error):
    """文字数・語数・ページ数と編集記号を確認し、本文を外部に送らず誤字・重複・表記ゆれ・用語辞書の候補を無視、個別修正、再確認できる。"""
    d = edit(text_policy(), "paragraph", 5, "おねがします。手続。をを領収書　Word223")
    flow = Client(client)
    flow.load(d.pkg.raw, "docx")
    term = "領収書\t領収証"

    def check():
        return flow.run("analyze", change=dict(kind="proofread", target="4:5", value=term))["analysis"]

    result = check()
    assert (result["characters"], result["words"], result["pageCount"]) == (26, 17, 1)
    items = result["suggestions"]
    assert [o["kind"] for o in items] == ["重複", "用語辞書", "表記ゆれ", "誤字候補"]
    opts = dict(scope="4:5", key=items[1]["key"], action="ignore")
    flow.change("proofChange", "4", term, options=opts, code=422)
    flow.change("proofChange", "5", term, options=opts)
    assert check()["ignored"] == 1 and len(check()["suggestions"]) == 3
    flow.change("proofChange", "*", options=dict(action="reset"))
    assert check() == result
    opts["action"] = "apply"
    corrected = flow.change("proofChange", "5", term, options=opts)["view"]
    assert corrected["rows"][4]["text"] == "おねがします。手続。をを領収証　Word223"
    assert corrected["rows"][5]["text"] == "領収書"
    assert len(check()["suggestions"]) == 3 and check()["ignored"] == 0
    flow.change("proofChange", "5", term, options=opts, code=422)
    assert proof.dictionary("\n" + term) == {"領収書": "領収証"}
    for bad in ("一列", "同じ\t同じ", term + "\n" + term, "\n".join(f"{n}\t別" for n in range(101))):
        with expected_error(ValueError, match="用語"):
            proof.dictionary(bad)
    with expected_error(ValueError, match="絞って"):
        proof.check(edit(d, "paragraph", 2, "をを" * 501), "*", "")
    with expected_error(ValueError, match="選択"):
        proof.apply(d, "5", term, opts | dict(action="other"))
    assert proof.check(text_policy(), "*", "")["suggestions"] == []


def test_office_480_3_paste_accessibility(client, expected_error):
    """Wordの貼り付けを元書式・貼付先書式・文字のみから選び、キーとタッチで操作し、拡大・読み上げと見出し階層、代替テキスト、表見出しの点検ができる。"""
    d = text_policy()
    lines = Document(BytesIO(d.pkg.raw)).paragraphs
    assert lines[6].text == "経費照合改訂済" and lines[6].alignment == 1
    assert (
        lines[6].runs[0].bold
        and lines[6].runs[1].italic
        and lines[6].runs[2].font.strike
        and lines[6].runs[3].underline
    )
    assert lines[6].runs[0].font.size.pt == 14 and str(lines[6].runs[0].font.color.rgb) == "7F0040"
    assert lines[7].runs[0].bold and not lines[8].runs[0].bold
    assert proof.accessibility(d)["issues"] == 0
    changed = edit(d, "wordPaste", 7, "<i>。<br>次</i>", mode="source", action="append", html=1)
    assert changed.lines[7] == "経費照合改訂済。\n次"
    changed = edit(changed, "wordPaste", 1, "新規\r\n手引", mode="destination", action="replace")
    assert changed.lines[2] == "手引" and changed.heading(changed.paragraph(2)) == 1
    native = Document()
    native.add_heading("見出し", level=3)
    native.add_picture(BytesIO(png()))
    native.add_table(1, 1).cell(0, 0).text = "表"
    raw = pack_document(native)
    flow = Client(client)
    flow.load(raw, "docx")
    report = flow.run("analyze", change=dict(kind="accessibility", target="*"))["analysis"]
    assert report["issues"] == 3
    assert all(s in report["source"] for s in ["見出し階層が0から3", "図1　代替テキスト", "表1　先頭行"])
    native = opened(raw, "docx")
    assert not search.eligible(native, 2)
    with expected_error(ValueError):
        edit(native, "wordPaste", 3, "追加")
    for markup in [
        "<table><tr><td>表</td></tr></table>",
        "<img src='x'>",
        "<script>非表示</script>",
        "<div style='display:none'><p>秘密</p></div>",
        "<del>取り消し</del>",
        "<li><p>項目</p></li>",
        "<i>" * 34 + "文" + "</i>" * 34,
    ]:
        with expected_error(ValueError):
            edit(d, "wordPaste", 2, markup, mode="source", html=1)
    for opts in [dict(html=1), dict(mode="source")]:
        with expected_error(ValueError):
            edit(d, "wordPaste", 4, "文字", **opts)

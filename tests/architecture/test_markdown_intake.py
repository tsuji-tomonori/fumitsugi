"""Markdownと添付を編集へ引き渡す前の要件を検証する。"""

from packages.backend.src.schemas import Revision
from packages.frontend.src.web_app.actions.markdown_import import (
    check_files,
    draft_attachment_names,
    linked_file_problems,
    missing_links,
    office_attachments,
    outline,
    reader_ranges,
)
from packages.frontend.src.web_app.editor import sections
from packages.tools.build_frontend import editor_contract


def test_office_attachment_entry():
    """下書きのExcel・Word添付を選び直さずに取込画面で確認でき、紛らわしい同名ファイルは自動で選ばれない。"""
    files = ["旅費.xlsx", "申請.DOCX", "ひな形.xltx", "様式.dotx"]
    assert office_attachments(files) == {
        "旅費.xlsx": "xlsx",
        "申請.DOCX": "docx",
        "ひな形.xltx": "xlsx",
        "様式.dotx": "docx",
    }
    assert office_attachments(["旅費.xlsx", "旅費.XLSX", "説明.docx"]) == {"説明.docx": "docx"}
    assert office_attachments(["ガイド.docx", "カ\u3099イド.docx"]) == {}
    assert office_attachments(["表.xls", "書類.doc", "帳票.xlsm", "申請.docx.md", "dotx", ""]) == {}


def test_markdown_intake(expected_error):
    """取り込み先を確認してMarkdownと添付を選び、保存前に文書名・節・同梱した添付と同名を含むファイルごとのエラーを確認できる。"""
    limits = editor_contract()["IMPORT_LIMITS"]
    source = (
        "\ufeff\r\n# 国内出張ガイド\r\n\r\n旅費の精算は5営業日以内。\r\n"
        "## 添付\r\n|手順|担当|\r\n|---|---|\r\n|確認|経理|\r\n"
        "[取得](<添付/旅費 精算書.xlsx>)と`[扱わない](記事内の例.xlsx)`\r\n"
        "~~~md\r\n[引用した形式](例.xlsx)\r\n~~~"
    )
    title, body = outline(source, sections, limits)
    assert title == "国内出張ガイド"
    parsed = sections(body)
    assert [entry["heading"] for entry in parsed] == ["概要", "添付"]
    assert "|確認|経理|" in parsed[1]["text"]
    assert Revision(title=title, sections=parsed, expected=0).title == title
    name = "旅費 精算書.xlsx"
    assert missing_links(body, []) == [("添付/" + name, "リンク先の添付を追加してください。")]
    assert not missing_links(body, [name])
    assert len(missing_links(body + "\n[別](./別用途/旅費%20精算書.xlsx)", [name])) == 2
    assert list(reader_ranges("[取得](<./添付/旅費 精算書.xlsx>)", [name])) == [
        ("取得", "attachment", name, (1, 3))
    ]
    for text in (
        "[例](https://example.invalid/旅費%20精算書.xlsx)",
        "[例](../旅費%20精算書.xlsx)",
        "`[例](旅費%20精算書.xlsx)`",
    ):
        assert list(reader_ranges(text, [name])) == [(text, None, None, (0, len(text)))]
    assert check_files([("出張.md", 500), (name, 525000)], limits) == []
    oversized = check_files([("出張.md", 500), (name, 525001)], limits)
    assert [(problem.name, problem.index) for problem in oversized] == [(name, 1)]
    total = check_files([("出張.md", 500), ("A.xlsx", 500001), ("Ｂ.xlsx", 500000)], limits)
    assert [(problem.name, problem.index) for problem in total] == [("添付", None)]
    duplicates = check_files([("出張.md", 500), ("A.xlsx", 100), ("A.xlsx", 100), ("a.xlsx", 100)], limits)
    assert [(problem.name, problem.index) for problem in duplicates] == [("A.xlsx", 2), ("a.xlsx", 3)]
    # 配布版と同じ制約で、ファイル個別の上限と選択全体の上限を別々に確かめる。
    md_limit = limits["text_bytes"] + 4 * (limits["title"] + 8 + limits["sections"] * (limits["heading"] + 8))
    assert check_files([("出張.md", md_limit)], limits) == []
    (long_md,) = check_files([("出張.md", md_limit + 1)], limits)
    assert (long_md.name, long_md.index) == ("出張.md", 0)
    assert "Markdownが大きすぎます" in long_md.message
    (invalid_name,) = check_files([("出張.md", 500), ("..", 1)], limits)
    assert (invalid_name.name, invalid_name.index, invalid_name.message) == (
        "..",
        1,
        "ファイル名を変更してください。",
    )
    (missing_md,) = check_files([("資料.xlsx", 1)], limits)
    assert (missing_md.name, missing_md.index) == ("Markdown", None)
    multiple_md = check_files([("出張.md", 50), ("精算.md", 50)], limits)
    assert [(problem.name, problem.index, problem.message) for problem in multiple_md] == [
        ("出張.md", 0, ".mdファイルを1件だけ選んでください。"),
        ("精算.md", 1, ".mdファイルを1件だけ選んでください。"),
    ]
    permitted = [("出張.md", 50), *((f"資料{index}.xlsx", 1) for index in range(limits["attachments"]))]
    assert check_files(permitted, limits) == []
    (over_count,) = check_files([*permitted, ("最後.xlsx", 1)], limits)
    assert (over_count.name, over_count.index) == ("最後.xlsx", limits["attachments"] + 1)
    assert "添付は" in over_count.message

    for text in ("## 本文\n内容", "", "\n\n"):
        with expected_error(ValueError, match="先頭"):
            outline(text, sections, limits)
    title = "字" * limits["title"]
    assert outline("# " + title + "\n## 見出し\n内容", sections, limits)[0] == title
    with expected_error(ValueError, match="文書名"):
        outline("# " + title + "字", sections, limits)
    sections_at_limit = "\n".join(f"## 節{index}\n本文" for index in range(limits["sections"]))
    assert len(sections(outline("# 出張\n" + sections_at_limit, sections, limits)[1])) == limits["sections"]
    with expected_error(ValueError, match="本文は.*節以内"):
        outline("# 出張\n" + sections_at_limit + "\n## 更なる節\n本文", sections, limits)
    heading = "字" * limits["heading"]
    assert sections(outline("# 出張\n## " + heading + "\n内容", sections, limits)[1])[0]["heading"] == heading
    with expected_error(ValueError, match="見出し"):
        outline("# 出張\n## " + heading + "字\n本文", sections, limits)
    with expected_error(ValueError, match="各節の本文"):
        outline("# 文書名\n## 見出し\n" + "あ" * (limits["section"] + 1), sections, limits)
    # 各節の文字数内でも、日本語のUTF-8バイト数が全体上限を越える場合は別のエラー。
    long_body = "\n".join(
        f"## 大きな節{index}\n" + "字" * limits["section"] for index in range(limits["sections"])
    )
    with expected_error(ValueError, match="本文は.*バイト以内"):
        outline("# 文書名\n" + long_body, sections, limits)
    invalid_link = "[資料](<./%FF.xlsx>)"
    assert list(reader_ranges(invalid_link, ["資料.xlsx"])) == [(invalid_link, None, None, (0, len(invalid_link)))]


def test_intake_missing_attachment_recovery():
    """不足した添付はファイル選択を案内し、同じ名前へのあいまいな参照はMarkdownの行で知らせる。"""
    body = "[精算](./添付/旅費.xlsx)"
    (missing,) = linked_file_problems(body, ["担当メモ.txt"], 1)
    assert (missing.name, missing.index, missing.choose) == ("添付/旅費.xlsx", None, True)
    assert not linked_file_problems(body, ["旅費.xlsx"], 1)
    duplicate = ["旅費.xlsx", "旅費.XLSX"]
    assert not linked_file_problems(body, duplicate, 1)
    (other,) = linked_file_problems(body + "\n[行程](./旅行程.xlsx)", duplicate, 1)
    assert (other.name, other.choose) == ("旅行程.xlsx", True)
    assert list(reader_ranges(body, duplicate)) == [(body, None, None, (0, len(body)))]
    mixed = linked_file_problems(body + "\n[別の資料](./旧版/旅費.xlsx)\n[行程](./旅行程.xlsx)", ["旅費.xlsx"], 1)
    assert {(problem.name, problem.index, problem.choose) for problem in mixed} == {
        ("添付/旅費.xlsx", 1, False),
        ("旧版/旅費.xlsx", 1, False),
        ("旅行程.xlsx", None, True),
    }


def test_intake_preview_attachment_names():
    """保存前のプレビューは引継ぎ・取込み・追加から選んだ添付にだけMarkdownのリンクを結び付ける。"""
    imported = {"name": "精算表.xlsx", "size": 320, "data": "fixture"}
    text = "[現行](./手順.pdf) [精算](./精算表.xlsx) [補足](./補足.md)"
    names = draft_attachment_names(["手順.pdf"], [imported], iter(["補足.md"]))
    assert names == ["手順.pdf", "精算表.xlsx", "補足.md"]
    assert [name for _, kind, name, _ in reader_ranges(text, names) if kind == "attachment"] == names
    unchecked = draft_attachment_names(["手順.pdf"], [], iter(["補足.md"]))
    assert [name for _, kind, name, _ in reader_ranges(text, unchecked) if kind == "attachment"] == [
        "手順.pdf",
        "補足.md",
    ]
    assert missing_links(text, unchecked) == [("精算表.xlsx", "リンク先の添付を追加してください。")]

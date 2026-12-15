"""Markdownと添付を編集へ引き渡す前の要件を検証する。"""

import pytest

from packages.backend.src.schemas import Revision
from packages.frontend.src.web_app.editor import sections
from packages.frontend.src.web_app.markdown_import import (
    attachment_spans,
    check_files,
    draft_attachment_names,
    linked_file_problems,
    missing_links,
    outline,
)
from packages.tools.build_frontend import editor_contract


def test_markdown_intake():
    """文書名・節・同梱した添付を編集中に確認でき、同名を含む選択対象ごとにエラーが分かる。"""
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
    assert list(attachment_spans("[取得](<./添付/旅費 精算書.xlsx>)", [name])) == [("span", "取得", name)]
    for text in (
        "[例](https://example.invalid/旅費%20精算書.xlsx)",
        "[例](../旅費%20精算書.xlsx)",
        "`[例](旅費%20精算書.xlsx)`",
    ):
        assert list(attachment_spans(text, [name])) == [("span", text, None)]
    assert check_files([("出張.md", 500), (name, 525000)], limits) == []
    oversized = check_files([("出張.md", 500), (name, 525001)], limits)
    assert [(problem.name, problem.index) for problem in oversized] == [(name, 1)]
    total = check_files([("出張.md", 500), ("A.xlsx", 500001), ("Ｂ.xlsx", 500000)], limits)
    assert [(problem.name, problem.index) for problem in total] == [("添付", None)]
    duplicates = check_files([("出張.md", 500), ("A.xlsx", 100), ("A.xlsx", 100), ("a.xlsx", 100)], limits)
    assert [(problem.name, problem.index) for problem in duplicates] == [("A.xlsx", 2), ("a.xlsx", 3)]
    with pytest.raises(ValueError, match="先頭"):
        outline("## 本文\n内容", sections, limits)
    with pytest.raises(ValueError, match="本文"):
        outline("# 文書名\n## 見出し\n" + "あ" * 8001, sections, limits)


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
    assert list(attachment_spans(body, duplicate)) == [("span", body, None)]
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
    assert [name for _, _, name in attachment_spans(text, names) if name] == names
    unchecked = draft_attachment_names(["手順.pdf"], [], iter(["補足.md"]))
    assert [name for _, _, name in attachment_spans(text, unchecked) if name] == ["手順.pdf", "補足.md"]
    assert missing_links(text, unchecked) == [("精算表.xlsx", "リンク先の添付を追加してください。")]

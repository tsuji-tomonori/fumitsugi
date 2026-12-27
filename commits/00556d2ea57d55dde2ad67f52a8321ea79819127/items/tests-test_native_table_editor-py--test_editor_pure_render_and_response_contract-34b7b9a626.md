# 共通Markdown・引用の原文対応、安全リンク、下書き保存応答の純境界を実表示文字と独立期待値で照合する。

検査項目 `tests/test_native_table_editor.py::test_editor_pure_render_and_response_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L350 editor.inline("") == [] → [] == []
L351 editor.inline("前 **==強調==** ==**両方**== **太字** ==印== `コード` 後") == [
        ("span", "前 "),
        ("strong_mark", "強調"),
        ("span", " "),
        ("strong_mark", "両方"),
        ("span", " "),
        ("strong", "太字"),
        ("span", " "),
        ("mark", "印"),
        ("span", " "),
        ("code", "コード"),
        ("span", " 後"),
    ] → [('span', '前 ...', '太字'), ...] == [('span', '前 ...', '太字'), ...]
L364 editor.inline(r"\**原文**") == [("span", r"\**原文**")] → [('span', '\\**原文**')] == [('span', '\\**原文**')]
L366 (
        editor.markup_source("前 [**題**](" + safe + ") 後")
        == "前 " + " " * (len("[**題**](" + safe + ")")) + " 後"
    ) → '\u524d      ...       \u5f8c' == '\u524d      ...       \u5f8c'
L370 editor.body_inline("前 **[題](" + safe + ")** 後") == [
        ("span", "前 "),
        ("strong", "[題](" + safe + ")"),
        ("span", " 後"),
    ] → [('span', '前 ...'span', ' 後')] == [('span', '前 ...'span', ' 後')]
L375 list(editor.visual_inline("前 **[題](" + safe + ")** [添付](<./a b>) 後")) == [
        ("span", "前 ", None),
        ("link_strong", "題", safe),
        ("span", " ", None),
        ("link", "添付", "./a b"),
        ("span", " 後", None),
    ] → [('span', '前 ..., ' 後', None)] == [('span', '前 ..., ' 後', None)]
L382 list(editor.visual_inline("`[raw](" + safe + ")` [拒否](javascript:x)")) == [
        ("code", "[raw](" + safe + ")", None),
        ("span", " ", None),
        ("span", "[拒否](javascript:x)", None),
    ] → [('code', '[r...pt:x)', None)] == [('code', '[r...pt:x)', None)]
L387 not list(editor.unmasked_links("`[raw](" + safe + ")`")) → not []
L388 editor.combined_markup("span", "strong") == "strong" → 'strong' == 'strong'
L389 editor.combined_markup("strong", "code") == "code" → 'code' == 'code'
L390 editor.combined_markup("mark", "span") == "mark" → 'mark' == 'mark'
L391 editor.combined_markup("strong", "strong") == "strong" → 'strong' == 'strong'
L392 editor.combined_markup("mark", "strong") == "strong_mark" → 'strong_mark' == 'strong_mark'
L394 editor.external_href(url) == url → 'https://exam...invalid/a?b=c' == 'https://exam...invalid/a?b=c'
L394 editor.external_href(url) == url → 'http://example.invalid:80/' == 'http://example.invalid:80/'
L394 editor.external_href(url) == url → 'https://[::1]:443/' == 'https://[::1]:443/'
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L412 editor.external_href(url) is None → None is None
L413 editor.inline_link("添付", "./a b(1)") == "[添付](<./a b(1)>)" → '[\u6dfb\u4ed8](<./a b(1)>)' == '[\u6dfb\u4ed8](<./a b(1)>)'
L414 editor.inline_link("外部", safe) == "[外部](" + safe + ")" → '[\u5916\u90e...nvalid/a?b=c)' == '[\u5916\u90e...nvalid/a?b=c)'
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L428 editor.inline_link(label, target) is None → None is None
L437 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...e\u672c\u6587' == '## \u6982\u8...e\u672c\u6587'
L438 [kind for kind, _, _ in nodes] == [
        "h2",
        "p",
        "blank",
        "list",
        "list",
        "list",
        "h6",
        "raw",
        "table",
        "raw",
        "raw",
        "raw",
        "raw",
        "raw",
        "h2",
        "p",
    ] → ['h2', 'p', '..., 'list', ...] == ['h2', 'p', '..., 'list', ...]
L457 tags == ["h3", "p", "ul", "ol", "h6", "pre", "table", "p", "p", "p", "p", "p", "h3", "p"] → ['h3', 'p', '...', 'pre', ...] == ['h3', 'p', '...', 'pre', ...]
L458 editor.blocks("|項目|値|\n|---|:---:|\n|**確認**|A\\|B|")[0][1][1] == [
        [("strong", "確認")],
        [("span", "A|B")],
    ] → [[('strong', ...pan', 'A|B')]] == [[('strong', ...pan', 'A|B')]]
L462 list(editor.visual_blocks("```md\n## 内部")) == [("raw", "```md\n## 内部", None)] → [('raw', '```...## 内部', None)] == [('raw', '```...## 内部', None)]
L464 [part["heading"] for part in parts] == ["概要", "次"] → ['概要', '次'] == ['概要', '次']
L465 "## これは節ではない" in parts[0]["text"] → '## これは節ではない' in '本文\n\n- 一\n+ 二\n1. 三\n###### 深い見出し\n~~~raw\n## これは節ではない\n```\n~~~続き\n~~~\n|項目|値|\n|---|:---:|\n|**確認**|A\\|B|\n|列だけ|\n|壊れた|表|\n|--|--|\n> 注記\n<img src=x>'
L466 parts[1]["text"] == "次の本文" → '\u6b21\u306e\u672c\u6587' == '\u6b21\u306e\u672c\u6587'
期待した例外 ValueError → 各節に見出しと本文を入力してください。
期待した例外 ValueError → 各節に見出しと本文を入力してください。
期待した例外 ValueError → 各節に見出しと本文を入力してください。
期待した例外 ValueError → 各節に見出しと本文を入力してください。
L470 editor.validate_title(" 題名 ", 2) == "題名" → '\u984c\u540d' == '\u984c\u540d'
期待した例外 ValueError → 文書名は1〜2文字で入力してください。
期待した例外 ValueError → 文書名は1〜2文字で入力してください。
L482 editor.unique_quote(text, excerpt) == expected → None == None
L482 editor.unique_quote(text, excerpt) == expected → None == None
L482 editor.unique_quote(text, excerpt) == expected → None == None
L482 editor.unique_quote(text, excerpt) == expected → (1, 3) == (1, 3)
L483 editor.structured_quote("期限 **期限**", "**期限**", "p") == (3, 5) → (3, 5) == (3, 5)
L484 editor.structured_quote("- **確認** 次", "- **確認**", "ul") == (0, 2) → (0, 2) == (0, 2)
L485 editor.structured_quote("1. 確認書", "確認書", "ol") == (0, 3) → (0, 3) == (0, 3)
L486 editor.structured_quote("## 見出し", "見出し", "h3") == (0, 3) → (0, 3) == (0, 3)
L487 editor.structured_quote("```\n**原文**\n```", "**原文**", "pre") == (4, 10) → (4, 10) == (4, 10)
L488 editor.structured_quote("文字", "文字", "ul") == (0, 2) → (0, 2) == (0, 2)
L489 editor.structured_quote("**確認**", "**", "p") is None → None is None
L490 editor.quote_range("abcdef", "ab", 3, 5) is None → None is None
L491 editor.quote_range("前 **確認** 後", "確認") == (2, 4) → (2, 4) == (2, 4)
L492 editor.link_label_projection("**題**名") == ([("strong", "題"), ("span", "名")], None) → ([('strong', ..., '名')], None) == ([('strong', ..., '名')], None)
L493 editor.link_label_projection("**題**名", (2, 3)) == ([("strong", "題"), ("span", "名")], (0, 1)) → ([('strong', ...'名')], (0, 1)) == ([('strong', ...'名')], (0, 1))
L494 editor.link_label_projection("**題**名", (0, 2)) == ([("strong", "題"), ("span", "名")], None) → ([('strong', ..., '名')], None) == ([('strong', ..., '名')], None)
L495 editor.table_quotes(" | A\\|B |別| ", "A\\|B") == [(0, 3), None] → [(0, 3), None] == [(0, 3), None]
L496 editor.table_quotes("| A\\|B |別|", "\\") == [None, None] → [None, None] == [None, None]
L505 editor.suggestions("plan と企画は中止", groups) == {"tag1": "ＰＬＡＮ", "tag2": "企画"} → {'tag1': 'ＰＬＡＮ', 'tag2': '企画'} == {'tag1': 'ＰＬＡＮ', 'tag2': '企画'}
L506 editor.suggestions("旅費", groups) == {"tag2": "旅費"} → {'tag2': '旅費'} == {'tag2': '旅費'}
L507 editor.suggestions("該当なし", groups) == {} → {} == {}
L509 not editor.submitted_content_matches({"value": None}, {}) → not False
L510 not editor.submitted_content_matches({"hidden": True}, {}) → not False
L511 not editor.submitted_content_matches({"chart_views": [{}]}, {}) → not False
L512 not editor.submitted_content_matches({"a": 1}, []) → not False
L513 not editor.submitted_content_matches([1], {}) → not False
L514 not editor.submitted_content_matches([1], [True]) → not False
L515 not editor.submitted_content_matches([1], [1, 2]) → not False
L516 editor.submitted_content_matches({"hidden": False, "font": None, "removed_sheets": []}, {}) → True
L517 editor.submitted_content_matches({"value": 1}, {"value": 1.0}) → True
L518 editor.submitted_content_matches(True, True) → True
L531 editor.draft_response_matches(body, saved) → True
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L547 not editor.draft_response_matches(body, wrong) → not False
L550 editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"chart_views": []}}) → True
L551 not editor.draft_response_matches(sent, saved) → not False
L552 not editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}}) → not False
````

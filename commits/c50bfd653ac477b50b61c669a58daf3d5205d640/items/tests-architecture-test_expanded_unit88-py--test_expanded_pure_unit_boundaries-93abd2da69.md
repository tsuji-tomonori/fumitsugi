# 閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L17 menus["組織・管理"] == ["組織"] and "編集・公開" not in menus → (['組織'] == ['組織']
L18 navigation.menu(reader, [{"id": "project"}], [], [])["編集・公開"] == ["編集・承認", "レビュー"] → ['編集・承認', 'レビュー'] == ['編集・承認', 'レビュー']
L19 "閲覧状況" in navigation.menu(reader | {"auditor": True}, [], [], [])["組織・管理"] → '閲覧状況' in ['組織', '閲覧状況']
L20 navigation.decode("") == ("文書", "", {}) → ('文書', '', {}) == ('文書', '', {})
L21 navigation.decode("#/invalid") == (None, "", {}) → (None, '', {}) == (None, '', {})
L23 navigation.valid_detail("文書", document, {"revision": revision, "section": "12"}) → True
L24 not navigation.valid_detail("文書", document, {"revision": revision, "section": "0"}) → not False
L25 not navigation.valid_detail("文書", document, {"revision": revision}) → not False
L43 (filtered["number"], filtered["total"], filtered["rows"], filtered["permitted"]) == (
        1,
        1,
        [public[0]],
        [public[0]],
    ) → (1, 1, [{'id'... '公開'}, ...}]) == (1, 1, [{'id'... '公開'}, ...}])
L49 filtered["metrics"] is True and filtered["work"] is True → (True is True and True is True)
L50 filtered["spaces"] == ["p1", "p2"] → ['p1', 'p2'] == ['p1', 'p2']
L52 empty["number"] == 1 and empty["total"] == 0 and empty["rows"] == [] → (1 == 1 and 0 == 0 and [] == []
L54 (hidden["number"], hidden["total"], hidden["rows"]) == (0, 0, []) → (0, 0, []) == (0, 0, [])
L58 cards == [("閲覧承認", {"status": "承認待ち"})] and counts["すべて"] == 1 → ([('閲覧承認', {'status': '承認待ち'})] == [('閲覧承認', {'status': '承認待ち'})]
L66 editor.suggestions("abc と精算、不要です", tags) == {"tag": "ＡＢＣ"} → {'tag': 'ＡＢＣ'} == {'tag': 'ＡＢＣ'}
L67 editor.suggestions("関係なし", tags) == {} → {} == {}
L68 editor.suggestions("旅費", tags) == {"tag": "旅費"} → {'tag': '旅費'} == {'tag': '旅費'}
L69 editor.inline_link("上位", "./..") is None → None is None
L70 editor.inline_link("改行", "https://example.invalid/\nother") is None → None is None
L72 list(editor.visual_blocks(original)) == [("raw", original, None)] → [('raw', '~~~...\n終わり', None)] == [('raw', '~~~...\n終わり', None)]
L75 editor.external_href("https://example.test:65535/guide") == "https://example.test:65535/guide" → 'https://exam...t:65535/guide' == 'https://exam...t:65535/guide'
L77 editor.external_href(invalid) is None → None is None
L77 editor.external_href(invalid) is None → None is None
L77 editor.external_href(invalid) is None → None is None
L78 editor.external_href("https://[非表示]/path") is None → None is None
L79 editor.external_href("https://example.test/path" + chr(127)) is None → None is None
L80 editor.inline_link("参照", "./旅 費 (合成).xlsx") == "[参照](<./旅 費 (合成).xlsx>)" → '[\u53c2\u716...u6210).xlsx>)' == '[\u53c2\u716...u6210).xlsx>)'
L81 editor.inline_link("公開仕様", "https://example.test/guide") == "[公開仕様](https://example.test/guide)" → '[\u516c\u958...e.test/guide)' == '[\u516c\u958...e.test/guide)'
L89 editor.inline_link(label, target) is None → None is None
L89 editor.inline_link(label, target) is None → None is None
L89 editor.inline_link(label, target) is None → None is None
L89 editor.inline_link(label, target) is None → None is None
L89 editor.inline_link(label, target) is None → None is None
L90 list(
        editor.visual_inline(
            "前**太字**[参照](https://example.test/guide)[資料](<./旅 費.xlsx>)[拒否](javascript:alert)後"
        )
    ) == [
        ("span", "前", None),
        ("strong", "太字", None),
        ("link", "参照", "https://example.test/guide"),
        ("link", "資料", "./旅 費.xlsx"),
        ("span", "[拒否](javascript:alert)", None),
        ("span", "後", None),
    ] → [('span', '前'...', '後', None)] == [('span', '前'...', '後', None)]
L104 [editor.display_offset(source, offset) for offset in range(len(source) + 1)] == [
        0,
        1,
        1,
        1,
        2,
        3,
        3,
        3,
        4,
        4,
        4,
        5,
        5,
        5,
        6,
    ] → [0, 1, 1, 1, 2, 3, ...] == [0, 1, 1, 1, 2, 3, ...]
L121 editor.quote_range("**==中==**", "**==") is None → None is None
L122 editor.quote_range("前後", "前", 1) is None → None is None
L123 editor.quote_range("前**中**後", "**中", 0, 6) == (1, 2) → (1, 2) == (1, 2)
L124 editor.structured_quote("平文", "平文", "ul") == (0, 2) → (0, 2) == (0, 2)
L125 editor.structured_quote("平文", "平文", "h3") == (0, 2) → (0, 2) == (0, 2)
L126 editor.table_quotes("|A|B|", "|A|B|") == [(0, 1), (0, 1)] → [(0, 1), (0, 1)] == [(0, 1), (0, 1)]
L127 editor.table_quotes("区切りなし", "区切りなし") == [] → [] == []
L128 list(editor.visual_blocks("|A|\n|---|\n|B|")) == [
        ("table", "|A|\n|---|\n|B|", [["---"], [["A"], ["B"]]])
    ] → [('table', '|...A'], ['B']]])] == [('table', '|...A'], ['B']]])]
L138 asyncio.run(fetch_attachment(request, "known", "旅 費.txt", False, "")) == b"saved" → b'saved' == b'saved'
L139 requested == [("documents/known/attachments/%E6%97%85%20%E8%B2%BB.txt?workspace=false", True)] → [('documents/...false', True)] == [('documents/...false', True)]
L162 current == {"result": {"citations": [{"document": "own", "revision": "old"}], "answer": "保持"}} → {'result': {'...nswer': '保持'}} == {'result': {'...nswer': '保持'}}
L163 revoked == outdated == {"result": None, "unavailable": True} → {'result': No...ilable': True} == {'result': No...ilable': True}
L164 no_result == {"result": None, "error": "確認できません"} → {'result': No...r': '確認できません'} == {'result': No...r': '確認できません'}
L166 reader_state.hide_unconfirmed_reader_chat(evidence) → True
L167 current == {"result": None, "unavailable": True, "unverified": True} → {'result': No...rified': True} == {'result': No...rified': True}
L168 revoked == outdated == {"result": None, "unavailable": True} → {'result': No...ilable': True} == {'result': No...ilable': True}
L169 no_result == {"result": None, "error": "確認できません"} → {'result': No...r': '確認できません'} == {'result': No...r': '確認できません'}
L170 "reader_excerpt" not in evidence → 'reader_excerpt' not in {'reader_turns': [{'result': None, 'unavailable': True, 'unverified': True}, {'result': None, 'unavailable': True}, {'result': None, 'unavailable': True}, {'result': None, 'error': '確認できません'}], 'reader_question': '質問', 'other': 42}
L171 not reader_state.hide_unconfirmed_reader_chat({"reader_turns": [{"result": {"citations": []}}]}) → not False
L172 not reader_state.hide_unconfirmed_reader_chat({}) → not False
L173 reader_state.hide_unconfirmed_reader_chat({"reader_native": {"range": "A1"}}) → True
L175 evidence == {"other": 42} → {'other': 42} == {'other': 42}
L180 native_tables.split_cells("not-table") == [] → [] == []
L181 native_tables.split_cells("|A\\B|") == ["A\\B"] → ['A\\B'] == ['A\\B']
L182 native_tables.split_cells("|A\\|") == [] → [] == []
L183 native_tables.candidates("|一行|") == [] → [] == []
L184 native_tables.typed_cell("9" * 25, True) == {"kind": "text", "value": "9" * 25} → {'kind': 'tex...999999999999'} == {'kind': 'tex...999999999999'}
L185 native_tables.line_insert("", 0, identifier) == "## 概要\n" + marker → '## \u6982\u8...5b821f9793-->' == '## \u6982\u8...5b821f9793-->'
期待した例外 ValueError → 挿入位置を確認してください。
期待した例外 ValueError → コードブロックの外に表を置いてください。
期待した例外 ValueError → Markdown表の途中には別の表を挿入できません。
L194 native_tables.collect("本文", None, document) is None → None is None
期待した例外 ValueError → 対応する表がありません。表計算の編集画面で再取得してください。
L197 native_tables.collect("先頭行\n本文", native_tables.empty_book(document), document) == (
        [{"heading": "先頭行", "text": "本文"}],
        native_tables.empty_book(document),
    ) → ([{'heading':...cements': []}) == ([{'heading':...cements': []})
期待した例外 ValueError → 各節に見出し・本文または表を配置してください。
L206 formula_text({}) == "" and formula_text({"formula": None}) == "" → ('' == '' and '' == '')
L207 formula_text({"formula": "=SUM('明細'!A1)"}) == "=SUM('明細'!A1)" → "=SUM('\u660e\u7d30'!A1)" == "=SUM('\u660e\u7d30'!A1)"
期待した例外 ValueError → 戻せる操作がありません。
期待した例外 ValueError → シートを選択してください。
期待した例外 ValueError → 表示中のセルを選択してください。
期待した例外 ValueError → 表示中のセルを選択してください。
期待した例外 ValueError → 範囲の端を確認してください。
期待した例外 ValueError → 表示する行列を一つ以上残してください。
期待した例外 ValueError → 行列操作を確認してください。
L226 grid.table == before → {'id': 'aaaaa...'c1'}], ...}]} == {'id': 'aaaaa...'c1'}], ...}]}
L228 grid.cell(0, 0)["input"]["value"] == "日本A" → '\u65e5\u672cA' == '\u65e5\u672cA'
L230 grid.sheet["columns"][0]["size"] == 64 → 64 == 64
期待した例外 ValueError → 行列数の上限です。
L235 wide.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L241 grid.cell() == {} and grid.selection == "A1" → ({} == {}
L243 grid.table == multi and grid.sheet_index == 0 and grid.cell() == {} → ({'id': 'aaaaa...'c1'}], ...}]} == {'id': 'aaaaa...'c1'}], ...}]}
期待した例外 ValueError → 戻せる操作がありません。
L247 grid.sheet_index == 1 and grid.cell() == {} → (1 == 1 and {} == {}
L249 grid.cell()["input"]["value"] == "最初" → '\u6700\u521d' == '\u6700\u521d'
L250 grid.table["sheets"][1] == multi["sheets"][1] → {'id': 'secon...: 'c1'}], ...} == {'id': 'secon...: 'c1'}], ...}
```

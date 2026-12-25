# 閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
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
L80 asyncio.run(fetch_attachment(request, "known", "旅 費.txt", False, "")) == b"saved" → b'saved' == b'saved'
L81 requested == [("documents/known/attachments/%E6%97%85%20%E8%B2%BB.txt?workspace=false", True)] → [('documents/...false', True)] == [('documents/...false', True)]
L104 current == {"result": {"citations": [{"document": "own", "revision": "old"}], "answer": "保持"}} → {'result': {'...nswer': '保持'}} == {'result': {'...nswer': '保持'}}
L105 revoked == outdated == {"result": None, "unavailable": True} → {'result': No...ilable': True} == {'result': No...ilable': True}
L106 no_result == {"result": None, "error": "確認できません"} → {'result': No...r': '確認できません'} == {'result': No...r': '確認できません'}
L109 evidence == {"other": 42} → {'other': 42} == {'other': 42}
L114 native_tables.split_cells("not-table") == [] → [] == []
L115 native_tables.split_cells("|A\\B|") == ["A\\B"] → ['A\\B'] == ['A\\B']
L116 native_tables.split_cells("|A\\|") == [] → [] == []
L117 native_tables.candidates("|一行|") == [] → [] == []
L118 native_tables.typed_cell("9" * 25, True) == {"kind": "text", "value": "9" * 25} → {'kind': 'tex...999999999999'} == {'kind': 'tex...999999999999'}
L119 native_tables.line_insert("", 0, identifier) == "## 概要\n" + marker → '## \u6982\u8...556909c3dc-->' == '## \u6982\u8...556909c3dc-->'
L128 native_tables.collect("本文", None, document) is None → None is None
L131 native_tables.collect("先頭行\n本文", native_tables.empty_book(document), document) == (
        [{"heading": "先頭行", "text": "本文"}],
        native_tables.empty_book(document),
    ) → ([{'heading':...cements': []}) == ([{'heading':...cements': []})
L156 grid.table == before → {'id': 'aaaaa...'c1'}], ...}]} == {'id': 'aaaaa...'c1'}], ...}]}
L158 grid.cell(0, 0)["input"]["value"] == "日本A" → '\u65e5\u672cA' == '\u65e5\u672cA'
L160 grid.sheet["columns"][0]["size"] == 64 → 64 == 64
L165 wide.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L171 grid.cell() == {} and grid.selection == "A1" → ({} == {}
L175 grid.cell()["input"]["value"] == "最初" → '\u6700\u521d' == '\u6700\u521d'
```

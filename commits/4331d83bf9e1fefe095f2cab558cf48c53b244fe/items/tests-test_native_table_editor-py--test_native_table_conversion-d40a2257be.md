# 選択した表だけを変換し、列揃え、文字列001・式に見える文字、強調、空欄とエスケープを保つ。

検査項目 `tests/test_native_table_editor.py::test_native_table_conversion`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L30 first["raw"] == TABLE and second["raw"] == SECOND → ('|\u9805\u76e...|A\\|B|=1+2||' == '|\u9805\u76e...|A\\|B|=1+2||'
L34 converted == SOURCE.replace(TABLE, marker(table["id"])) → '## \u660e\u7...n\u5f8c\u6587' == '## \u660e\u7...n\u5f8c\u6587'
L35 SECOND in converted → '|別表|値|\n|---|---|\n|残す|2|' in '## 明細\n前文\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/a55644c0a2b3405c9f2b75f39634bc3b-->\n\n|別表|値|\n|---|---|\n|残す|2|\n後文'
L37 cells[3]["input"] == {"kind": "text", "value": "**日本語**"} → {'kind': 'tex...e': '**日本語**'} == {'kind': 'tex...e': '**日本語**'}
L38 cells[4]["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L39 cells[5]["input"] == {"kind": "number", "value": 15} → {'kind': 'num..., 'value': 15} == {'kind': 'num..., 'value': 15}
L40 cells[6]["input"] == {"kind": "text", "value": "A|B"} → {'kind': 'tex...value': 'A|B'} == {'kind': 'tex...value': 'A|B'}
L41 cells[7]["input"] == {"kind": "text", "value": "=1+2"} → {'kind': 'tex...alue': '=1+2'} == {'kind': 'tex...alue': '=1+2'}
L42 cells[8]["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L43 cells[4]["style"]["alignment"] == "right" and cells[5]["style"]["alignment"] == "center" → ('right' == 'right'
L45 saved["placements"] == [{"section": 1, "table": table["id"]}] → [{'section': ...5f39634bc3b'}] == [{'section': ...5f39634bc3b'}]
L46 source_with_markers(sections, saved) == converted → '## \u660e\u7...n\u5f8c\u6587' == '## \u660e\u7...n\u5f8c\u6587'
L47 markdown(table) == TABLE → '|\u9805\u76e...|A\\|B|=1+2||' == '|\u9805\u76e...|A\\|B|=1+2||'
L48 data["tables"] == [table] → [{'id': 'aaaa...c3'}], ...}]}] == [{'id': 'aaaa...c3'}], ...}]}]
```

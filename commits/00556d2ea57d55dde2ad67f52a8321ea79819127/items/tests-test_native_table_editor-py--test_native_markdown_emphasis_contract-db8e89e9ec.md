# 変換した文字列だけの部分強調を表示片にし、原本・数式・引用用文字列・再書出しを変えない。

検査項目 `tests/test_native_table_editor.py::test_native_markdown_emphasis_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L271 [markdown_cell_intent(cell) for cell in cells] == [
        True,
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        True,
    ] → [True, True, ...e, False, ...] == [True, True, ...e, False, ...]
L284 marked_text_runs(cells[0]) == [("span", "旅費"), ("strong", "重要"), ("span", "前後")] → [('span', '旅費...'span', '前後')] == [('span', '旅費...'span', '前後')]
L285 marked_text_runs(cells[1]) == [("span", "先"), ("mark", "確認"), ("span", "後")] → [('span', '先'...('span', '後')] == [('span', '先'...('span', '後')]
L286 marked_text_runs(cells[2]) == [("strong_mark", "同時")] → [('strong_mark', '同時')] == [('strong_mark', '同時')]
L287 marked_text_runs(cells[-1]) == [("strong", "<img onerror=試験>")] → [('strong', '...onerror=試験>')] == [('strong', '...onerror=試験>')]
L297 captured == [
        ("span", "先", {}),
        ("mark", "確認", {"data_native_emphasis": "mark"}),
        ("span", "後", {}),
        ("mark", "", {"data_native_emphasis": "mark"}),
        ("strong", "同時", {}),
        ("strong", "<img onerror=試験>", {}),
    ] → [('span', '先'...ror=試験>', {})] == [('span', '先'...ror=試験>', {})]
L305 all(not marked_text_runs(cell) for cell in cells[3:-1]) → True
L306 [display(cell) for cell in cells] == values → ['旅費**重要**前後'...valid/)', ...] == ['旅費**重要**前後'...valid/)', ...]
L307 [raw_text(cell) for cell in cells] == values → ['旅費**重要**前後'...valid/)', ...] == ['旅費**重要**前後'...valid/)', ...]
L308 cells[6]["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L309 cells[7]["input"] == {"kind": "text", "value": "=1+2"} → {'kind': 'tex...alue': '=1+2'} == {'kind': 'tex...alue': '=1+2'}
L310 cells[8]["input"] == {"kind": "number", "value": 15} → {'kind': 'num..., 'value': 15} == {'kind': 'num..., 'value': 15}
L311 markdown(table) == source → '|\u52170|\u5...a66\u9a13>**|' == '|\u52170|\u5...a66\u9a13>**|'
L312 table == original → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L315 display(old) == values[0] and not marked_text_runs(old) → ('\u65c5\u8cbb...*\u524d\u5f8c' == '\u65c5\u8cbb...*\u524d\u5f8c'
L322 display(formula) == values[0] and not marked_text_runs(formula) → ('\u65c5\u8cbb...*\u524d\u5f8c' == '\u65c5\u8cbb...*\u524d\u5f8c'
L324 display(number) == "12.5" and not marked_text_runs(number) → ('12.5' == '12.5'
L325 not markdown_emphasis_runs("**壊れた") → not []
L326 validate_style({"number_format": MARKDOWN_EMPHASIS}) == {"number_format": MARKDOWN_EMPHASIS} → {'number_form...-emphasis:v1'} == {'number_form...-emphasis:v1'}
期待した例外 ValueError → 書式の値を確認してください。
L334 not marked_text_runs(grid.cell()) and raw_text(grid.cell()) == values[0] → (not [] and '\u65c5\u8cbb...*\u524d\u5f8c' == '\u65c5\u8cbb...*\u524d\u5f8c'
L336 marked_text_runs(grid.cell()) == marked_text_runs(cells[0]) → [('span', '旅費...'span', '前後')] == [('span', '旅費...'span', '前後')]
L339 markdown_cell_intent(grid.cell()) and not marked_text_runs(grid.cell()) → (True and not [])
L340 raw_text(grid.cell()) == "001" → '001' == '001'
L342 not markdown_cell_intent(grid.cell()) → not False
L343 table == original → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
```

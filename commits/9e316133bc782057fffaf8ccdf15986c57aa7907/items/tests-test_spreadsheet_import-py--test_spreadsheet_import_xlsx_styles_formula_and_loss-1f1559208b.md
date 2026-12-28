# 実xlsxのシート選択・範囲、値・日付・書式・結合・罫線・寸法と対応式を復元し、未対応は明示する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L128 list(parsed.sheets) == ["明細 1", "別シート"] → ['明細 1', '別シート'] == ['明細 1', '別シート']
L129 parsed.suggested("明細 1") == "A1:D4" → 'A1:D4' == 'A1:D4'
L131 not preview["blocked"] → not False
L133 "D3" in issues and "C4" in issues and "D2" in issues and "グラフ" in issues → ('D3' in '明細 1 D2: グラフ・描画の定義を取り込まない（セル値だけ）\n明細 1!C4: 未対応の表示形式: 標準表示\n明細 1!D3: #NAME? 未対応・計算不能。確定済みセル値のみ' and 'C4' in '明細 1 D2: グラフ・描画の定義を取り込まない（セル値だけ）\n明細 1!C4: 未対応の表示形式: 標準表示\n明細 1!D3: #NAME? 未対応・計算不能。確定済みセル値のみ' and 'D2' in '明細 1 D2: グラフ・描画の定義を取り込まない（セル値だけ）\n明細 1!C4: 未対応の表示形式: 標準表示\n明細 1!D3: #NAME? 未対応・計算不能。確定済みセル値のみ' and 'グラフ' in '明細 1 D2: グラフ・描画の定義を取り込まない（セル値だけ）\n明細 1!C4: 未対応の表示形式: 標準表示\n明細 1!D
期待した例外 ValueError → 未対応項目と値の変換を確認し、同意または中止してください。
L137 lookup(sheet, 2, 1)["input"]["value"] == "001" → '001' == '001'
L138 lookup(sheet, 2, 2)["style"] == {
        "number_format": "group:2",
        "borders": {
            "bottom": {"color": "#112233", "line": "solid", "width": 1},
            "right": {"color": "#445566", "line": "double", "width": 3},
        },
    } → {'number_form...: '#112233'}}} == {'number_form... 'width': 3}}}
L145 lookup(sheet, 2, 2)["input"]["value"] == 12.5 → 12.5 == 12.5
L146 lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-01-01"} → {'kind': 'dat... '2024-01-01'} == {'kind': 'dat... '2024-01-01'}
L147 lookup(sheet, 3, 3)["formula"] == "=SUM(B2:B3)" and lookup(sheet, 3, 3)["result"]["value"] == 30 → ('=SUM(B2:B3)' == '=SUM(B2:B3)'
L148 lookup(sheet, 3, 4)["input"]["value"] == 77 and "formula" not in lookup(sheet, 3, 4) → (77 == 77 and 'formula' not in {'row': 'r3', 'column': 'c4', 'input': {'kind': 'number', 'value': 77}})
L149 lookup(sheet, 4, 4)["formula"] == "=D3*2" and lookup(sheet, 4, 4)["result"]["value"] == 154 → ('=D3*2' == '=D3*2'
L150 sheet["merges"] == [{"first_row": "r4", "last_row": "r4", "first_column": "c1", "last_column": "c2"}] → [{'first_row'...olumn': 'c2'}] == [{'first_row'...olumn': 'c2'}]
L151 sheet["columns"][0]["size"] == 117 → 117 == 117
L152 lookup(imp.accepted(parsed.preview("別シート", "A1"), True), 1, 1)["input"]["value"] == 99 → 99 == 99
L155 lookup(shifted, 2, 2)["formula"] == "=SUM(A1:A2)" → '=SUM(A1:A2)' == '=SUM(A1:A2)'
L156 lookup(shifted, 2, 2)["result"]["value"] == 30 → 30 == 30
L157 sha256(raw).hexdigest() == digest → '2c33282f7c15...fff6098750c29' == '2c33282f7c15...fff6098750c29'
L160 any("選択範囲外を含む結合" in issue for issue in subset["issues"]) → True
期待した例外 ValueError → 未対応項目と値の変換を確認し、同意または中止してください。
L163 lookup(imp.accepted(subset, True), 1, 1)["input"]["value"] == "結合" → '\u7d50\u5408' == '\u7d50\u5408'
L168 any("幅の上限外" in issue for issue in preview["issues"]) → True
L169 any("高さの上限外" in issue for issue in preview["issues"]) → True
L170 lookup(imp.accepted(preview, True), 1, 1)["input"]["value"] == 5 → 5 == 5
期待した例外 ValueError → 表示される行列を一つ以上選択してください。
期待した例外 ValueError → 表示される行列を一つ以上選択してください。
期待した例外 ValueError → Excel列幅の参照が不正です。
期待した例外 ValueError → ファイルに含まれるシートを選択してください。
```

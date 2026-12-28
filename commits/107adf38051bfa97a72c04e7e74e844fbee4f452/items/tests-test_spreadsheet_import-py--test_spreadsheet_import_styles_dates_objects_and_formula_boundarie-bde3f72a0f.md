# カスタム表示、色・配置・対角線、1904日付と参照範囲、未対応オブジェクトの位置を確認する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_styles_dates_objects_and_formula_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L381 lookup(result, 1, 1)["style"]["number_format"] == "percent:3" → 'percent:3' == 'percent:3'
L382 lookup(result, 1, 1)["style"]["background"] == "#123456" → '#123456' == '#123456'
L383 lookup(result, 1, 1)["style"]["foreground"] == "#abcdef" → '#abcdef' == '#abcdef'
L384 lookup(result, 1, 1)["style"]["vertical"] == "middle" → 'middle' == 'middle'
L385 lookup(result, 1, 1)["style"]["borders"]["diagonal_up"]["line"] == "dotted" → 'dotted' == 'dotted'
L386 lookup(result, 1, 2)["style"]["number_format"] == "currency:JPY:0" → 'currency:JPY:0' == 'currency:JPY:0'
L387 lookup(result, 1, 3)["input"] == {"kind": "datetime", "value": "1904-01-02T12:00:00"} → {'kind': 'dat...-02T12:00:00'} == {'kind': 'dat...-02T12:00:00'}
L388 lookup(result, 1, 4)["input"]["value"] == "12:00:00" → '12:00:00' == '12:00:00'
L389 lookup(result, 1, 5)["input"]["value"] == "1904-01-01T12:00:00" → '1904-01-01T12:00:00' == '1904-01-01T12:00:00'
L390 lookup(result, 2, 1)["style"]["number_format"] == "group:3" → 'group:3' == 'group:3'
L391 lookup(result, 2, 5)["input"]["value"] == 2 → 2 == 2
L392 lookup(result, 3, 1)["input"]["value"] == 5 and "formula" not in lookup(result, 3, 1) → (5 == 5 and 'formula' not in {'row': 'r3', 'column': 'c1', 'input': {'kind': 'number', 'value': 5}})
L393 lookup(result, 3, 2)["input"]["value"] == 6 and "formula" not in lookup(result, 3, 2) → (6 == 6 and 'formula' not in {'row': 'r3', 'column': 'c2', 'input': {'kind': 'number', 'value': 6}})
L394 lookup(result, 3, 3)["input"]["value"] == 7 and "formula" not in lookup(result, 3, 3) → (7 == 7 and 'formula' not in {'row': 'r3', 'column': 'c3', 'input': {'kind': 'number', 'value': 7}})
L395 result["rows"][0]["size"] == 24 → 24 == 24
L396 result["rows"][1]["hidden"] and result["columns"][-1]["hidden"] → (True and True)
L409 keyword in evidence → '外部リンク' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → 'A6:C10' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → 'conditionalFormatting' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → '位置不明' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → '再計算値' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → '既定幅' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → '既定色' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → 'フォントサイズ' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
L409 keyword in evidence → '未対応の塗りつぶし' in '外部リンク: 実行・取得せずリンク定義を取り込まない\n明細 1: グラフ・描画の位置不明、定義は取り込まない\n明細 1 A6:C10: ピボットの定義を取り込まない（セル値だけ）\n明細 1 A1:B2: conditionalF...選択範囲外への参照。確定済みセル値のみ\n明細 1!E1列: 幅の上限外、既定幅\n明細 1!D3: Excelの保存結果と再計算値が異なるため再計算値を使用\n明細 1!E3: Excelの保存結果と再計算値が異なるため再計算値を使用'
```

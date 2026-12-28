# 全表示型・日付時刻・罫線線種・配置の書式を実Excelで保持し、非対応の損失を明示する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 表示中の表を選択してください。
L235 "シート名" in str(p["issues"]) and "結合を解除" in str(p["issues"]) → ('シート名' in "['Excelのシート名を31文字以内・使用可能な文字へ変換', 'A6: 範囲外/非表示を含む結合を解除、見える起点値のみ']" and '結合を解除' in "['Excelのシート名を31文字以内・使用可能な文字へ変換', 'A6: 範囲外/非表示を含む結合を解除、見える起点値のみ']")
L236 exp.excel_sheet_name("'???'") == "___" → '___' == '___'
L237 exp.safe_source({"hidden": True}, (0, 0, 0, 0)) is False → False is False
L249 exp.excel_format(code) == expected → None == None
L249 exp.excel_format(code) == expected → '@' == '@'
L249 exp.excel_format(code) == expected → '0' == '0'
L249 exp.excel_format(code) == expected → '#,##0.000' == '#,##0.000'
L249 exp.excel_format(code) == expected → '0.0%' == '0.0%'
L249 exp.excel_format(code) == expected → '0.00' == '0.00'
L249 exp.excel_format(code) == expected → '\u20ac#,##0.0' == '\u20ac#,##0.0'
L249 exp.excel_format(code) == expected → None == None
L249 exp.excel_format(code) == expected → None == None
L258 exp.border_style({"line": kind, "width": width}) == expected → 'thin' == 'thin'
L258 exp.border_style({"line": kind, "width": width}) == expected → 'medium' == 'medium'
L258 exp.border_style({"line": kind, "width": width}) == expected → 'thick' == 'thick'
L258 exp.border_style({"line": kind, "width": width}) == expected → 'dashed' == 'dashed'
L258 exp.border_style({"line": kind, "width": width}) == expected → 'mediumDashed' == 'mediumDashed'
L258 exp.border_style({"line": kind, "width": width}) == expected → 'dotted' == 'dotted'
L303 cells[("r1", "c1")]["input"]["value"] == "12:30:00" → '12:30:00' == '12:30:00'
L304 cells[("r1", "c1")]["style"]["vertical"] == "middle" → 'middle' == 'middle'
L305 cells[("r1", "c2")]["input"]["value"] == "2026-01-01T12:00:00" → '2026-01-01T12:00:00' == '2026-01-01T12:00:00'
L306 cells[("r1", "c2")]["style"]["font"] == "mono" → 'mono' == 'mono'
L307 cells[("r1", "c3")]["input"]["value"] is True → True is True
L308 cells[("r1", "c4")]["input"]["kind"] == "error" → 'error' == 'error'
L309 cells[("r2", "c1")]["input"]["kind"] == "blank" → 'blank' == 'blank'
L310 cells[("r2", "c2")]["result"]["value"] == "abc" → 'abc' == 'abc'
L311 exp.excel_serial({"kind": "date", "value": "1900-02-28"}) == 59 → 59.0 == 59
L312 exp.excel_serial({"kind": "date", "value": "1900-03-01"}) == 61 → 61.0 == 61
L313 exp.excel_serial({"kind": "datetime", "value": "1900-03-01T12:00:00"}) == 61.5 → 61.5 == 61.5
期待した例外 ValueError → CSVの文字コード・区切りを選択してください。
```

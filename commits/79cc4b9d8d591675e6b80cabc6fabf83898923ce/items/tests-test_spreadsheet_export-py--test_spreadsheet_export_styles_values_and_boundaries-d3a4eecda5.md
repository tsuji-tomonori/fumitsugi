# 全表示型・日付時刻・罫線線種・配置の書式を実Excelで保持し、非対応の損失を明示する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L237 "シート名" in str(p["issues"]) and "結合を解除" in str(p["issues"]) → ('シート名' in "['Excelのシート名を31文字以内・使用可能な文字へ変換', 'A6: 範囲外/非表示を含む結合を解除、見える起点値のみ']" and '結合を解除' in "['Excelのシート名を31文字以内・使用可能な文字へ変換', 'A6: 範囲外/非表示を含む結合を解除、見える起点値のみ']")
L238 exp.excel_sheet_name("'???'") == "___" → '___' == '___'
L239 exp.safe_source({"hidden": True}, (0, 0, 0, 0)) is False → False is False
L251 exp.excel_format(code) == expected → None == None
L251 exp.excel_format(code) == expected → '@' == '@'
L251 exp.excel_format(code) == expected → '0' == '0'
L251 exp.excel_format(code) == expected → '#,##0.000' == '#,##0.000'
L251 exp.excel_format(code) == expected → '0.0%' == '0.0%'
L251 exp.excel_format(code) == expected → '0.00' == '0.00'
L251 exp.excel_format(code) == expected → '\u20ac#,##0.0' == '\u20ac#,##0.0'
L251 exp.excel_format(code) == expected → None == None
L251 exp.excel_format(code) == expected → None == None
L260 exp.border_style({"line": kind, "width": width}) == expected → 'thin' == 'thin'
L260 exp.border_style({"line": kind, "width": width}) == expected → 'medium' == 'medium'
L260 exp.border_style({"line": kind, "width": width}) == expected → 'thick' == 'thick'
L260 exp.border_style({"line": kind, "width": width}) == expected → 'dashed' == 'dashed'
L260 exp.border_style({"line": kind, "width": width}) == expected → 'mediumDashed' == 'mediumDashed'
L260 exp.border_style({"line": kind, "width": width}) == expected → 'dotted' == 'dotted'
L305 cells[("r1", "c1")]["input"]["value"] == "12:30:00" → '12:30:00' == '12:30:00'
L306 cells[("r1", "c1")]["style"]["vertical"] == "middle" → 'middle' == 'middle'
L307 cells[("r1", "c2")]["input"]["value"] == "2026-01-01T12:00:00" → '2026-01-01T12:00:00' == '2026-01-01T12:00:00'
L308 cells[("r1", "c2")]["style"]["font"] == "mono" → 'mono' == 'mono'
L309 cells[("r1", "c3")]["input"]["value"] is True → True is True
L310 cells[("r1", "c4")]["input"]["kind"] == "error" → 'error' == 'error'
L311 cells[("r2", "c1")]["input"]["kind"] == "blank" → 'blank' == 'blank'
L312 cells[("r2", "c2")]["result"]["value"] == "abc" → 'abc' == 'abc'
L313 exp.excel_serial({"kind": "date", "value": "1900-02-28"}) == 59 → 59.0 == 59
L314 exp.excel_serial({"kind": "date", "value": "1900-03-01"}) == 61 → 61.0 == 61
L315 exp.excel_serial({"kind": "datetime", "value": "1900-03-01T12:00:00"}) == 61.5 → 61.5 == 61.5
```

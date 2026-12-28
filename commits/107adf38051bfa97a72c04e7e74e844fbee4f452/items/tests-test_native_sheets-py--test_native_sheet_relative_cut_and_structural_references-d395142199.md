# 絶対・相対・範囲・名前付きの参照を別シートの行移動やコピーで正しく保持し、範囲外はREFにする。

検査項目 `tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L479 result(g) == 7 → 7 == 7
L480 workbook.copy_refs("='元'!B2:B3", g.table, (0, 0), (1, 1)) == "='元'!C3:C4" → "='\u5143'!C3:C4" == "='\u5143'!C3:C4"
L481 workbook.copy_refs("='元'!$B$2", g.table, (0, 0), (1, 1)) == "='元'!$B$2" → "='\u5143'!$B$2" == "='\u5143'!$B$2"
L482 workbook.copy_refs("='元'!$B2", g.table, (0, 0), (1, 1)) == "='元'!$B3" → "='\u5143'!$B3" == "='\u5143'!$B3"
L483 workbook.copy_refs("='元'!B$2", g.table, (0, 0), (1, 1)) == "='元'!C$2" → "='\u5143'!C$2" == "='\u5143'!C$2"
L484 workbook.copy_refs("='元'!E5", g.table, (0, 0), (1, 1)) == "=#REF!" → '=#REF!' == '=#REF!'
L485 workbook.copy_refs("='元'!E4:E5", g.table, (0, 0), (1, 0)) == "=#REF!" → '=#REF!' == '=#REF!'
L486 workbook.copy_refs("='不明'!B2", g.table, (0, 0), (1, 1)) == "=#REF!" → '=#REF!' == '=#REF!'
L487 workbook.copy_refs("=SUM('元'!'明細')", g.table, (0, 0), (1, 1)) == "=SUM('元'!'明細')" → "=SUM('\u5143...u660e\u7d30')" == "=SUM('\u5143...u660e\u7d30')"
L492 g.cell(0, 0)["formula"] == "=SUM('元'!B3:B4)" → "=SUM('\u5143'!B3:B4)" == "=SUM('\u5143'!B3:B4)"
L493 g.cell(0, 1)["formula"] == "='元'!$B$3" → "='\u5143'!$B$3" == "='\u5143'!$B$3"
L494 result(g) == 7 → 7 == 7
L496 layout.sheet(changed, target)["cells"][0]["formula"] == "=SUM('元'!C3:C4)" → "=SUM('\u5143'!C3:C4)" == "=SUM('\u5143'!C3:C4)"
期待した例外 ValueError → 範囲参照の一部だけを切り取れません。範囲全体を選択してください。
L504 result(g) == "#REF!" and result(g, 0, 2) == "#REF!" → ('#REF!' == '#REF!'
```

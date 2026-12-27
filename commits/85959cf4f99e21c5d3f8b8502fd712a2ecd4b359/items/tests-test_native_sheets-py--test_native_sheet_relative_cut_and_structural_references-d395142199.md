# 絶対・相対・範囲・名前付きの参照を別シートの行移動やコピーで正しく保持し、範囲外はREFにする。

検査項目 `tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L465 result(g) == 7 → 7 == 7
L466 workbook.copy_refs("='元'!B2:B3", g.table, (0, 0), (1, 1)) == "='元'!C3:C4" → "='\u5143'!C3:C4" == "='\u5143'!C3:C4"
L467 workbook.copy_refs("='元'!$B$2", g.table, (0, 0), (1, 1)) == "='元'!$B$2" → "='\u5143'!$B$2" == "='\u5143'!$B$2"
L468 workbook.copy_refs("='元'!$B2", g.table, (0, 0), (1, 1)) == "='元'!$B3" → "='\u5143'!$B3" == "='\u5143'!$B3"
L469 workbook.copy_refs("='元'!B$2", g.table, (0, 0), (1, 1)) == "='元'!C$2" → "='\u5143'!C$2" == "='\u5143'!C$2"
L470 workbook.copy_refs("='元'!E5", g.table, (0, 0), (1, 1)) == "=#REF!" → '=#REF!' == '=#REF!'
L471 workbook.copy_refs("='元'!E4:E5", g.table, (0, 0), (1, 0)) == "=#REF!" → '=#REF!' == '=#REF!'
L472 workbook.copy_refs("='不明'!B2", g.table, (0, 0), (1, 1)) == "=#REF!" → '=#REF!' == '=#REF!'
L473 workbook.copy_refs("=SUM('元'!'明細')", g.table, (0, 0), (1, 1)) == "=SUM('元'!'明細')" → "=SUM('\u5143...u660e\u7d30')" == "=SUM('\u5143...u660e\u7d30')"
L478 g.cell(0, 0)["formula"] == "=SUM('元'!B3:B4)" → "=SUM('\u5143'!B3:B4)" == "=SUM('\u5143'!B3:B4)"
L479 g.cell(0, 1)["formula"] == "='元'!$B$3" → "='\u5143'!$B$3" == "='\u5143'!$B$3"
L480 result(g) == 7 → 7 == 7
L482 layout.sheet(changed, target)["cells"][0]["formula"] == "=SUM('元'!C3:C4)" → "=SUM('\u5143'!C3:C4)" == "=SUM('\u5143'!C3:C4)"
期待した例外 ValueError → 範囲参照の一部だけを切り取れません。範囲全体を選択してください。
L490 result(g) == "#REF!" and result(g, 0, 2) == "#REF!" → ('#REF!' == '#REF!'
```

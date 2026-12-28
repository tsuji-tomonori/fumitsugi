# 集計・グラフ・ZIP展開を同じ上限で拒否し、正規化保存容量の近傍を独立に確認する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L235 result["matrix"][-1][1]["value"] == sum(n * 2 for n in range(2, FIXTURE_ROWS + 1)) → 1000998 == 1000998
L241 pivots.compute(sheet, p, b["tables"][0])["matrix"] == result["matrix"] → [[{'kind': 't... 'r7', ...]}]] == [[{'kind': 't... 'r7', ...]}]]
L241 pivots.compute(sheet, p, b["tables"][0])["matrix"] == result["matrix"] → [[{'kind': 't... 'r7', ...]}]] == [[{'kind': 't... 'r7', ...]}]]
期待した例外 ValueError → 集計結果が5,000セルを超えました。軸を折りたたんでください。
L248 len(charts.compute(b, chart)["items"]) == points → 4 == 4
L248 len(charts.compute(b, chart)["items"]) == points → 4 == 4
期待した例外 ValueError → グラフの点数が1,000を超えました。範囲を絞ってください。
期待した例外 ValueError → ファイルは1〜5,000,000バイト以内にしてください。
L264 imp.Xlsx(raw).sheets → {'明細 1': 'xl/worksheets/sheet1.xml', '別シート': 'xl/worksheets/sheet2.xml'}
期待した例外 ValueError → Excelの展開容量または構成が上限です。
L268 imp.Xlsx(raw).sheets → {'明細 1': 'xl/worksheets/sheet1.xml', '別シート': 'xl/worksheets/sheet2.xml'}
```

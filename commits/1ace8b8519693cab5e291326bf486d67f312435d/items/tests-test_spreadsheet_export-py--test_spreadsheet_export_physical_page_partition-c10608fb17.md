# 紙面の実測高から手動・自動改ページ、結合・見出し・グラフを一つの計画で欠落なく確定する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_physical_page_partition`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L447 plan["pages"] == [[0, 1], [0, 2, 3], [0, 4], [0, 5], [0]] → [[0, 1], [0, ..., [0, 5], [0]] == [[0, 1], [0, ..., [0, 5], [0]]
L448 plan["chart_pages"] == [[], [], [], [0], [1]] → [[], [], [], [0], [1]] == [[], [], [], [0], [1]]
L449 (projected, manual) == before → ({'rows': [0,..., [0, 4, 5]]}) == ({'rows': [0,..., [0, 4, 5]]})
L451 all(
        sum([30, 180, 70, 70, 150, 150][r] for r in rows) + sum([100, 190][i] for i in charts) <= budget
        for rows, charts in zip(plan["pages"], plan["chart_pages"])
    ) → True
L457 one["pages"] == [list(range(6)), [], []] → [[0, 1, 2, 3, 4, 5], [], []] == [[0, 1, 2, 3, 4, 5], [], []]
L458 one["chart_pages"] == [[], [0], [1]] → [[], [0], [1]] == [[], [0], [1]]
期待した例外 ValueError → 1行または結合セルが用紙の高さを超えます。用紙・向き・余白または範囲を変更してください。
期待した例外 ValueError → グラフが用紙の高さを超えます。用紙・向き・余白または範囲を変更してください。
期待した例外 ValueError → 用紙が小さすぎます。
期待した例外 ValueError → 紙面の高さを正しく測定できません。
期待した例外 ValueError → 紙面の高さを正しく測定できません。
期待した例外 ValueError → 紙面の高さを正しく測定できません。
期待した例外 ValueError → 紙面の行またはグラフに欠落があります。
```

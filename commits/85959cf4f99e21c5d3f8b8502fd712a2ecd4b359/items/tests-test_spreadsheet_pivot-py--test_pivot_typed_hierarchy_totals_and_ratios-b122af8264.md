# ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L37 [v["value"] for v in result["matrix"][0][1:]] == [3500, 2, 1750] → [3500, 2, 1750] == [3500, 2, 1750]
L38 result["matrix"][0][1]["rows"] == [g.sheet["rows"][i]["id"] for i in (1, 3)] → ['r2', 'r4'] == ['r2', 'r4']
L39 result["matrix"][-1][1]["value"] == 6500 → 6500 == 6500
L46 any("2024-01" in name for name in result["headers"]) → True
L47 any("小計" in row[0]["value"] for row in result["matrix"]) → True
L48 result["matrix"][-1][-1]["value"] == 1 → 1.0 == 1
L49 result["matrix"][-1][-1]["ratio"] → True
L51 len(p.compute(g.sheet, cfg)["matrix"]) == 1 → 1 == 1
L52 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
```

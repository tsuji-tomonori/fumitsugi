# グラフだけを本文で移動・複製・削除し、表の参照・元セル・コードブロックを保持する。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_body_reference_move_duplicate_delete_preserves_table`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L164 packed["chart_placements"] == [{"section": 1, "chart": conf["id"]}] → [{'section': ...dddd/chart1'}] == [{'section': ...dddd/chart1'}]
L167 packed["chart_placements"] == [{"section": 2, "chart": conf["id"]}] → [{'section': ...dddd/chart1'}] == [{'section': ...dddd/chart1'}]
L170 len(packed["chart_placements"]) == 2 → 2 == 2
L173 packed["tables"] == original → [{'id': 'dddd... ...], ...}]}] == [{'id': 'dddd... ...], ...}]}]
L174 packed["removed_charts"] == [conf["id"]] → ['ddddddddddd...ddddd/chart1'] == ['ddddddddddd...ddddd/chart1']
L175 len(packed["chart_views"]) == 1 → 1 == 1
期待した例外 ValueError → グラフの位置が不足・重複しています。専用操作を使ってください。
期待した例外 ValueError → グラフの位置が不足・重複しています。専用操作を使ってください。
```

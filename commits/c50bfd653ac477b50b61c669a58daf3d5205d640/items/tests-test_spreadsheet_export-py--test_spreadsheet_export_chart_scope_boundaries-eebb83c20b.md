# 明細型・指定範囲の画像、未対応/失効元/別シート集計の拒否を確認する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_chart_scope_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L328 exp.chart_scope(g.table, sheet, direct, selected) → True
L329 not exp.chart_scope(g.table, sheet, direct | {"sheet": "does-not-exist"}, selected) → not False
L330 not exp.chart_scope(g.table, sheet, chart | {"pivot": "unknown"}, selected) → not False
L332 exp.chart_scope(g.table, sheet, raw, selected) → True
L333 not exp.chart_scope(g.table, sheet, raw, set()) → not False
L336 "除外" in str(projected["issues"]) and not projected["charts"] → ('除外' in "['グラフ 売上: 参照列・行・集計系列が見つかりません。、除外', '入力規則・保護・条件書式・明細定義等は出力せず、見えるセル書式/値のみ']" and not [])
```

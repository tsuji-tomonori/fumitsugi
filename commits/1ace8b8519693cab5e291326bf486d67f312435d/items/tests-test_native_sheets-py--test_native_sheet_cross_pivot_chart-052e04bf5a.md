# 別シートの明細集計・グラフ実値と参照元消失拒否を共通正本で照合する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L300 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L329 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
期待した例外 ValueError → 集計元のシートは参照するピボットを変更してから削除してください。
期待した例外 ValueError → 数式・結合・集計・グラフの参照を保護するため、現在は行列の構造を変更できません。
L344 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
期待した例外 ValueError → ピボットの集計結果は直接変更できません。集計元または配置を変更してください。
L353 g.table == previous → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L355 g.table == previous → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L359 g.sheet["pivot_views"][0]["source_sheet"] == source → 'sheet' == 'sheet'
L360 g.sheet["id"] != current["sheets"][1]["id"] → 's69fc1e5664eb4aeba98bdca9c9022dcb' != 's93e34a41d8bf4cd681ae5e29bd538a1a'
```

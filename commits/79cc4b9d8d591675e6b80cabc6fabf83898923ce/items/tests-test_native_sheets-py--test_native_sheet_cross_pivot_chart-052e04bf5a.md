# 別シートの明細集計・グラフ実値と参照元消失拒否を共通正本で照合する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L251 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L280 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
L295 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L304 g.table == previous → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L306 g.table == previous → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L310 g.sheet["pivot_views"][0]["source_sheet"] == source → 'sheet' == 'sheet'
L311 g.sheet["id"] != current["sheets"][1]["id"] → 's1df4fcea5d6b49628fe442f32c252722' != 's0f660bf70cd645b0b2c5036c8c8d78bd'
```

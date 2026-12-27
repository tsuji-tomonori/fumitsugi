# 計算時点は変更操作で採番し、読み取り・再計算照合では固定する。

検査項目 `tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L256 g.sheet["calculation_zone"] == "Asia/Tokyo" → 'Asia/Tokyo' == 'Asia/Tokyo'
L257 equivalent(g.sheet) → True
L258 recalculate(g.sheet)[0] == g.sheet → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L259 g.sheet["calculation_at"] == instant and g.cell()["result"] == value → ('2026-12-27T12:37:24Z' == '2026-12-27T12:37:24Z'
L264 g.cell(1, 0)["result"]["value"] == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L265 g.cell(1, 1)["result"]["value"] == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L267 g.cell(1, 0)["result"]["value"] == 5 → 5 == 5
L268 g.cell(1, 1)["result"]["value"] == 5 → 5 == 5
L269 equivalent(g.sheet) → True
```

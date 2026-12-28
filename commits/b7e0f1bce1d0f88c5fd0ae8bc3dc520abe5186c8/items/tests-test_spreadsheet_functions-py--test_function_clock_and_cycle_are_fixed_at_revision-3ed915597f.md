# 計算時点は変更操作で採番し、読み取り・再計算照合では固定する。

検査項目 `tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L266 g.sheet["calculation_zone"] == "Asia/Tokyo" → 'Asia/Tokyo' == 'Asia/Tokyo'
L267 equivalent(g.sheet) → True
L268 recalculate(g.sheet)[0] == g.sheet → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L269 g.sheet["calculation_at"] == instant and g.cell()["result"] == value → ('2026-12-28T14:10:38Z' == '2026-12-28T14:10:38Z'
L274 g.cell(1, 0)["result"]["value"] == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L275 g.cell(1, 1)["result"]["value"] == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L277 g.cell(1, 0)["result"]["value"] == 5 → 5 == 5
L278 g.cell(1, 1)["result"]["value"] == 5 → 5 == 5
L279 equivalent(g.sheet) → True
```

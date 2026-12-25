# 行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。

検査項目 `tests/test_native_grid.py::test_native_grid_axis_and_dimensions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L79 grid.sheet["rows"][2]["id"] == "r2" → 'r2' == 'r2'
L81 grid.cell() == original_cell → {'row': 'r2',... 'value': 15}} == {'row': 'r2',... 'value': 15}}
L83 grid.sheet["columns"][2]["id"] == "c2" and grid.cell() == original_cell → ('c2' == 'c2'
L85 grid.sheet["columns"][2]["size"] == 180 → 180 == 180
L87 grid.sheet["rows"][2]["size"] >= 36 → 36 >= 36
L89 [item["frozen"] for item in grid.sheet["columns"]] == [True, True, False, False] → [True, True, False, False] == [True, True, False, False]
L91 grid.sheet["rows"][2]["hidden"] is True → True is True
L93 grid.active[0] != 2 → 3 != 2
L95 "hidden" not in grid.sheet["rows"][2] → 'hidden' not in {'id': 'r2', 'frozen': False, 'size': 36}
L98 all(cell["row"] != "r2" for cell in grid.sheet["cells"]) → True
L100 grid.cell() == original_cell → {'row': 'r2',... 'value': 15}} == {'row': 'r2',... 'value': 15}}
L101 grid.table["id"] == table_id → 'aaaaaaaaaaaa...e6bb82fd38e0a' == 'aaaaaaaaaaaa...e6bb82fd38e0a'
L110 grid.table == before → {'id': 'aaaaa...alse}], ...}]} == {'id': 'aaaaa...alse}], ...}]}
L114 all(item["frozen"] for item in grid.sheet[axis + "s"]) → True
L110 grid.table == before → {'id': 'aaaaa...alse}], ...}]} == {'id': 'aaaaa...alse}], ...}]}
L114 all(item["frozen"] for item in grid.sheet[axis + "s"]) → True
```

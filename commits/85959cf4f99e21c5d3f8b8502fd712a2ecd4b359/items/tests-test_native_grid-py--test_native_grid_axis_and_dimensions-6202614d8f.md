# 行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。

検査項目 `tests/test_native_grid.py::test_native_grid_axis_and_dimensions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L152 grid.sheet["rows"][2]["id"] == "r2" → 'r2' == 'r2'
L154 grid.cell() == original_cell → {'row': 'r2',... 'value': 15}} == {'row': 'r2',... 'value': 15}}
L156 grid.sheet["columns"][2]["id"] == "c2" and grid.cell() == original_cell → ('c2' == 'c2'
L158 grid.sheet["columns"][2]["size"] == 180 → 180 == 180
L160 grid.sheet["rows"][2]["size"] >= 36 → 36 >= 36
L162 [item["frozen"] for item in grid.sheet["columns"]] == [True, True, False, False] → [True, True, False, False] == [True, True, False, False]
L164 grid.sheet["rows"][2]["hidden"] is True → True is True
L166 grid.active[0] != 2 → 3 != 2
L168 "hidden" not in grid.sheet["rows"][2] → 'hidden' not in {'id': 'r2', 'frozen': False, 'size': 36}
L171 all(cell["row"] != "r2" for cell in grid.sheet["cells"]) → True
L173 grid.cell() == original_cell → {'row': 'r2',... 'value': 15}} == {'row': 'r2',... 'value': 15}}
L174 grid.table["id"] == table_id → 'aaaaaaaaaaaa...3f50f01bc24be' == 'aaaaaaaaaaaa...3f50f01bc24be'
期待した例外 ValueError → 寸法は1〜2000pxです。
期待した例外 ValueError → 寸法は1〜2000pxです。
期待した例外 ValueError → 固定する行列数を確認してください。
期待した例外 ValueError → 固定する行列数を確認してください。
L183 grid.table == before → {'id': 'aaaaa...alse}], ...}]} == {'id': 'aaaaa...alse}], ...}]}
L187 all(item["frozen"] for item in grid.sheet[axis + "s"]) → True
期待した例外 ValueError → 寸法は1〜2000pxです。
期待した例外 ValueError → 寸法は1〜2000pxです。
期待した例外 ValueError → 固定する行列数を確認してください。
期待した例外 ValueError → 固定する行列数を確認してください。
L183 grid.table == before → {'id': 'aaaaa...alse}], ...}]} == {'id': 'aaaaa...alse}], ...}]}
L187 all(item["frozen"] for item in grid.sheet[axis + "s"]) → True
L195 small.sheet["columns"][0]["size"] == 96 → 96 == 96
L196 small.cell()["input"]["value"] == "日本語ABC" → '\u65e5\u672c\u8a9eABC' == '\u65e5\u672c\u8a9eABC'
L199 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ValueError → 表示する行列を一つ以上残してください。
期待した例外 ValueError → 表示する行列を一つ以上残してください。
期待した例外 ValueError → 行列操作を確認してください。
L208 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ValueError → 行列数の上限です。
L214 full.table == before → {'id': 'aaaaa...'c1'}], ...}]} == {'id': 'aaaaa...'c1'}], ...}]}
期待した例外 ValueError → 行列数の上限です。
L214 full.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L223 styled.cell(0, column)["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L224 styled.cell(0, column)["style"] == {
            "bold": True,
            "alignment": "center",
            "background": "#e3eafa",
            "foreground": "#223366",
        } → {'bold': True...d': '#223366'} == {'bold': True...d': '#223366'}
L223 styled.cell(0, column)["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L224 styled.cell(0, column)["style"] == {
            "bold": True,
            "alignment": "center",
            "background": "#e3eafa",
            "foreground": "#223366",
        } → {'bold': True...d': '#223366'} == {'bold': True...d': '#223366'}
L231 styled.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
```

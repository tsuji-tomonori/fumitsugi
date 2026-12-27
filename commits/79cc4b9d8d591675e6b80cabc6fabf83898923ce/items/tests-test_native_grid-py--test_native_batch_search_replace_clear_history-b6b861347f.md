# 置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。

検査項目 `tests/test_native_grid.py::test_native_batch_search_replace_clear_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L513 selected == [(0, 0, "青商品")] → [(0, 0, '青商品')] == [(0, 0, '青商品')]
L515 len(matches) == 2 → 2 == 2
L517 grid.cell(0, 0)["input"]["value"] == grid.cell(0, 1)["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L518 grid.cell(0, 0)["style"]["bold"] → True
L520 grid.cell()["input"]["value"] == "赤商品" and not grid.cell()["style"].get("bold") → ('\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L522 grid.cell()["input"]["kind"] == "blank" → 'blank' == 'blank'
L524 grid.cell()["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L526 grid.cell()["style"]["bold"] → True
L528 grid.cell(0, 1)["input"]["value"] == "青商品" → '\u9752\u5546\u54c1' == '\u9752\u5546\u54c1'
L530 grid.cell(0, 1)["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
期待した例外 ValueError → 対象が変わったか、表示形式が内部値と異なります。内部値を確認してください。
L534 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L539 found == [(2, 0, "12.5%")] → [(2, 0, '12.5%')] == [(2, 0, '12.5%')]
期待した例外 ValueError → 対象が変わったか、表示形式が内部値と異なります。内部値を確認してください。
L543 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L545 grid.find_range("1/8", "formulas", True) == [(2, 0, "=1/8")] → [(2, 0, '=1/8')] == [(2, 0, '=1/8')]
期待した例外 ValueError → 数式・集計・グラフの参照変更は未対応です。保存値を変更しません。
L549 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
```

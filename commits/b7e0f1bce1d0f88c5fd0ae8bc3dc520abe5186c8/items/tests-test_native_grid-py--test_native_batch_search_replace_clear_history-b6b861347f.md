# 置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。

検査項目 `tests/test_native_grid.py::test_native_batch_search_replace_clear_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L916 selected == [(0, 0, "青商品")] → [(0, 0, '青商品')] == [(0, 0, '青商品')]
L918 len(matches) == 2 → 2 == 2
期待した例外 InputValueError → 一セルの入力は8,000文字以内です。
L923 grid.table == initial → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L925 len(grid.cell(0, 0)["input"]["value"]) == 8000 → 8000 == 8000
L926 grid.cell(0, 1)["input"]["value"] == "青商品" → '\u9752\u5546\u54c1' == '\u9752\u5546\u54c1'
L928 grid.table == initial → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L930 grid.cell(0, 0)["input"]["value"] == grid.cell(0, 1)["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L931 grid.cell(0, 0)["style"]["bold"] → True
L933 grid.cell()["input"]["value"] == "赤商品" and not grid.cell()["style"].get("bold") → ('\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L935 grid.cell()["input"]["kind"] == "blank" → 'blank' == 'blank'
L937 grid.cell()["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
L939 grid.cell()["style"]["bold"] → True
L941 grid.cell(0, 1)["input"]["value"] == "青商品" → '\u9752\u5546\u54c1' == '\u9752\u5546\u54c1'
L943 grid.cell(0, 1)["input"]["value"] == "赤商品" → '\u8d64\u5546\u54c1' == '\u8d64\u5546\u54c1'
期待した例外 ValueError → 対象が変わったか、表示形式が内部値と異なります。内部値を確認してください。
L947 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L952 found == [(2, 0, "12.5%")] → [(2, 0, '12.5%')] == [(2, 0, '12.5%')]
期待した例外 ValueError → 対象が変わったか、表示形式が内部値と異なります。内部値を確認してください。
L956 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L958 grid.find_range("1/8", "formulas", True) == [(2, 0, "=1/8")] → [(2, 0, '=1/8')] == [(2, 0, '=1/8')]
期待した例外 ValueError → 数式・集計・グラフの参照変更は未対応です。保存値を変更しません。
L962 grid.sheet == stable → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
```

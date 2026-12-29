# 管理数式の明示取消・再計算と参照先を同じ正本で照合し、実ブラウザーの結合観測を登録する。

検査項目 `tests/test_native_grid.py::test_native_merge191_managed_formula`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L545 all(flow.count(f"[merge191-{marker}]") == 1 for marker in markers) → True
L574 g.cell(0, 5)["result"]["value"] == 22 → 22 == 22
L575 g.merge_preview("rectangle") == [
        (1, 2, {"kind": "formula", "value": "=2+3"}),
        (2, 3, {"kind": "number", "value": 7}),
    ] → [(1, 2, {'kin... 'value': 7})] == [(1, 2, {'kin... 'value': 7})]
期待した例外 ValueError → 左上以外にも入力があります。内容を確認してください。
L581 g.table == original → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L584 g.cell(0, 5)["result"]["value"] == 10 → 10 == 10
L585 g.cell(1, 5)["result"]["value"] == 10 → 10 == 10
L591 interior["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L592 not interior.get("formula") and not interior.get("result") → (not None and not None)
L593 Borders(g.sheet).line(1, 2, "bottom") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
L594 combined["sheets"][1]["cells"][0]["result"]["value"] == 10 → 10 == 10
L596 g.table == original and g.cell(1, 2)["formula"] == "=2+3" → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L597 g.cell(1, 2)["result"]["value"] == 5 → 5 == 5
L599 g.table == combined → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L602 g.cell(1, 1)["input"]["value"] == 12 → 12 == 12
L603 g.cell(1, 2)["input"]["kind"] == "blank" → 'blank' == 'blank'
L604 g.cell(2, 3)["input"]["kind"] == "blank" → 'blank' == 'blank'
L605 g.cell(0, 5)["result"]["value"] == 12 → 12 == 12
L606 g.cell(1, 5)["result"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L607 g.table["sheets"][1]["cells"][0]["result"]["value"] == 12 → 12 == 12
L608 Borders(g.sheet).line(1, 2, "bottom") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
期待した例外 ValueError → 結合・解除で数式の参照に新しい計算エラーが発生します。先に式を修正してください。
L620 bad.table == before and bad.cell(1, 1)["result"]["value"] == 3 → ({'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
期待した例外 ValueError → A3:A3 は結合範囲 A3:B4 と重なります。結合範囲の複数セル操作は解除後に実行してください。
期待した例外 ValueError → 結合範囲 A3:B4 を分断しないため、行列の構造を変更できません。解除後に実行してください。
期待した例外 ValueError → 結合範囲 A3:B4 を含む表の並べ替えは未対応です。解除後に実行してください。
L634 bad.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L641 bad.cell()["input"]["value"] == "範囲外" → '\u7bc4\u56f2\u5916' == '\u7bc4\u56f2\u5916'
L643 bad.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L652 prior_error.cell(0, 4)["result"] == {"kind": "error", "value": "#DIV/0!"} → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L654 prior_error.cell(0, 4)["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
期待した例外 ValueError → 数式・集計・グラフの参照を保護するため解除できません。
L667 legacy.table == old → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L678 [plain.cell(row, 0)["input"]["value"] for row in (1, 2)] == ["A", "B"] → ['A', 'B'] == ['A', 'B']
```

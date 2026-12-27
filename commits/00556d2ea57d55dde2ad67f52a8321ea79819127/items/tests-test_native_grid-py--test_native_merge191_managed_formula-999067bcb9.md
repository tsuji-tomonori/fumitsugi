# 管理数式の明示取消・再計算と参照先を同じ正本で照合し、実ブラウザーの結合観測を登録する。

検査項目 `tests/test_native_grid.py::test_native_merge191_managed_formula`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L528 all(flow.count(f"[merge191-{marker}]") == 1 for marker in markers) → True
L557 g.cell(0, 5)["result"]["value"] == 22 → 22 == 22
L558 g.merge_preview("rectangle") == [
        (1, 2, {"kind": "formula", "value": "=2+3"}),
        (2, 3, {"kind": "number", "value": 7}),
    ] → [(1, 2, {'kin... 'value': 7})] == [(1, 2, {'kin... 'value': 7})]
期待した例外 ValueError → 左上以外にも入力があります。内容を確認してください。
L564 g.table == original → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L567 g.cell(0, 5)["result"]["value"] == 10 → 10 == 10
L568 g.cell(1, 5)["result"]["value"] == 10 → 10 == 10
L574 interior["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L575 not interior.get("formula") and not interior.get("result") → (not None and not None)
L576 Borders(g.sheet).line(1, 2, "bottom") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
L577 combined["sheets"][1]["cells"][0]["result"]["value"] == 10 → 10 == 10
L579 g.table == original and g.cell(1, 2)["formula"] == "=2+3" → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L580 g.cell(1, 2)["result"]["value"] == 5 → 5 == 5
L582 g.table == combined → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L585 g.cell(1, 1)["input"]["value"] == 12 → 12 == 12
L586 g.cell(1, 2)["input"]["kind"] == "blank" → 'blank' == 'blank'
L587 g.cell(2, 3)["input"]["kind"] == "blank" → 'blank' == 'blank'
L588 g.cell(0, 5)["result"]["value"] == 12 → 12 == 12
L589 g.cell(1, 5)["result"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L590 g.table["sheets"][1]["cells"][0]["result"]["value"] == 12 → 12 == 12
L591 Borders(g.sheet).line(1, 2, "bottom") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
期待した例外 ValueError → 結合・解除で数式の参照に新しい計算エラーが発生します。先に式を修正してください。
L603 bad.table == before and bad.cell(1, 1)["result"]["value"] == 3 → ({'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
期待した例外 ValueError → A3:A3 は結合範囲 A3:B4 と重なります。結合範囲の複数セル操作は解除後に実行してください。
期待した例外 ValueError → 結合範囲 A3:B4 を分断しないため、行列の構造を変更できません。解除後に実行してください。
期待した例外 ValueError → 結合範囲 A3:B4 を含む表の並べ替えは未対応です。解除後に実行してください。
L617 bad.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L624 bad.cell()["input"]["value"] == "範囲外" → '\u7bc4\u56f2\u5916' == '\u7bc4\u56f2\u5916'
L626 bad.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L635 prior_error.cell(0, 4)["result"] == {"kind": "error", "value": "#DIV/0!"} → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L637 prior_error.cell(0, 4)["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
期待した例外 ValueError → 数式・集計・グラフの参照を保護するため解除できません。
L650 legacy.table == old → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L661 [plain.cell(row, 0)["input"]["value"] for row in (1, 2)] == ["A", "B"] → ['A', 'B'] == ['A', 'B']
```

# 保存値と抽出・並べ替えの誤入力を業務拒否から区別し、既存正本で拒否した値と元版を保持する。

検査項目 `tests/architecture/test_input_inventory.py::test_native_value_filter_and_sort_action_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 InputValueError → セルの入力は8,000文字以内です。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → 数値として入力できません。文字列を選んでください。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → day 30 must be in range 1..28 for month 2 in year 2026
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → 時刻はHH:MM[:SS]で入力してください。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → 日時はYYYY-MM-DDTHH:MM[:SS]で入力してください。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → 真偽値はTrueまたはFalseで入力してください。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 InputValueError → 数式は=で始めてください。
L1142 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 FormulaLimit → 数式は2,000文字以内です。
L1145 g.table == base → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L1147 g.cell()["input"] == {"kind": "number", "value": 10**15} → {'kind': 'num...0000000000000} == {'kind': 'num...0000000000000}
期待した例外 EditViolation → A2 範囲内の整数を入力してください。
L1153 g.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L1155 g.cell()["input"]["value"] == 99 → 99 == 99
期待した例外 ValueError → 保護セルを含む操作は実行できません。解除してから操作してください。
L1160 not isinstance(denied.value, (InputValueError, EditViolation)) → not False
L1161 g.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ColumnHeaderError → B1 の列名が空欄・数式または重複です。
L1168 g.table == original → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 SortInputError → E2 の型が並べ替え指定と異なります。
L1171 (wrong.value.column, wrong.value.field) == ("c5", "kind") and g.table == original → (('c5', 'kind') == ('c5', 'kind')
L1189 {n.name for n in selected} == set(names) → {'checked_inp...'input_error'} == {'checked_inp...'input_error'}
L1189 {n.name for n in selected} == set(names) → {'filter_boun...ter_required'} == {'filter_boun...ter_required'}
L1199 not marker.hidden and bounds.hidden and text.attrs == {"aria-required": "true"} → (not False and True and {'aria-required': 'true'} == {'aria-required': 'true'}
期待した例外 ValueError → 部分一致の文字列を入力してください。
L1204 text.value == raw and text.focused and text.attrs["aria-invalid"] == "true" → ('' == '' and True and 'true' == 'true'
期待した例外 ValueError → 部分一致の文字列を入力してください。
L1204 text.value == raw and text.focused and text.attrs["aria-invalid"] == "true" → ('\u3042\u3042...2\u3042\u3042' == '\u3042\u3042...2\u3042\u3042'
L1207 condition == {"column": "c1", "mode": "contains", "text": "営"} → {'column': 'c..., 'text': '営'} == {'column': 'c..., 'text': '営'}
L1208 text.attrs == {"aria-required": "true"} → {'aria-required': 'true'} == {'aria-required': 'true'}
L1210 marker.hidden and not bounds.hidden and not text.attrs → (True and not False and not {})
期待した例外 ValueError → 範囲の下限または上限を指定してください。
L1215 field.focused and field.attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L1216 (low.value, high.value) == (a, b) → ('', '') == ('', '')
期待した例外 ValueError → 数値範囲を入力してください。
L1215 field.focused and field.attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L1216 (low.value, high.value) == (a, b) → ('1x', '') == ('1x', '')
期待した例外 ValueError → 数値範囲を入力してください。
L1215 field.focused and field.attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L1216 (low.value, high.value) == (a, b) → ('1', 'x') == ('1', 'x')
期待した例外 ValueError → 下限を上限以下にしてください。
L1215 field.focused and field.attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L1216 (low.value, high.value) == (a, b) → ('3', '2') == ('3', '2')
L1218 filter_inputs("c4", "number", text, low, high) == {
        "column": "c4",
        "mode": "number",
        "lower": {"kind": "number", "value": 2000},
        "upper": None,
    } → {'column': 'c...'upper': None} == {'column': 'c...'upper': None}
L1224 not low.attrs and not high.attrs → (not {} and not {})
L1228 condition == {"column": "c3", "mode": "date", "upper": {"kind": "date", "value": "2025-01-01"}} → {'column': 'c...'2025-01-01'}} == {'column': 'c...'2025-01-01'}}
L1230 low.attrs == {"aria-required": "true"} → {'aria-required': 'true'} == {'aria-required': 'true'}
L1232 marker.hidden and bounds.hidden and not low.attrs → (True and True and not {})
L1233 filter_inputs("c3", "blank", low, low, high) == {"column": "c3", "mode": "blank"} → {'column': 'c...ode': 'blank'} == {'column': 'c...ode': 'blank'}
L1234 g.table == original → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 ValueError → 貼り付ける文字列を入力してください。
L1239 node.focused and node.attrs == {"aria-invalid": "true"} and node.value == raw → (True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
期待した例外 ValueError → 一セルの入力は8,000文字以内です。
L1239 node.focused and node.attrs == {"aria-invalid": "true"} and node.value == raw → (True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L1260 all(script.count(anchor) == 1 for anchor in anchors) → True
L1260 all(script.count(anchor) == 1 for anchor in anchors) → True
L1260 all(script.count(anchor) == 1 for anchor in anchors) → True
L1260 all(script.count(anchor) == 1 for anchor in anchors) → True
L1260 all(script.count(anchor) == 1 for anchor in anchors) → True
```

# 数式・検索・連続入力・別シート参照と損失同意は、実行時だけ必須にし、訂正する欄と入力原本を保持する。

検査項目 `tests/architecture/test_input_inventory.py::test_native_grid_action_and_loss_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L758 {n.name for n in methods} == set(selected) → {'action_text...'input_error'} == {'action_text...'input_error'}
L758 {n.name for n in methods} == set(selected) → {'cancel_form...l_count', ...} == {'cancel_form...l_count', ...}
期待した例外 ValueError → 数式は=で始めてください。
L828 bar.value == bad and bar.attrs == {"aria-invalid": "true"} and bar.focused → ('' == '' and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L829 not effects and editor.formula_dirty → (not [] and True)
期待した例外 ValueError → 数式は=で始めてください。
L828 bar.value == bad and bar.attrs == {"aria-invalid": "true"} and bar.focused → ('  =1' == '  =1'
L829 not effects and editor.formula_dirty → (not [] and True)
期待した例外 ValueError → 数式は2,000文字以内です。
L828 bar.value == bad and bar.attrs == {"aria-invalid": "true"} and bar.focused → ('=11111111111...1111111111111' == '=11111111111...1111111111111'
L829 not effects and editor.formula_dirty → (not [] and True)
L832 effects == [("select", (0, 0)), ("write", "=1+2", "formula")] → [('select', (...', 'formula')] == [('select', (...', 'formula')]
L833 not bar.attrs and not editor.formula_dirty → (not {} and not False)
期待した例外 ValueError → 数式は=で始めてください。
L840 not editor.formula_dirty and not bar.attrs and not effects → (not False and not {} and not [])
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L848 count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"} → ('' == '' and True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L849 not effects → not []
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L848 count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"} → ('0' == '0'
L849 not effects → not []
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L848 count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"} → ('1.5' == '1.5'
L849 not effects → not []
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L848 count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"} → ('1001' == '1001'
L849 not effects → not []
期待した例外 ValueError → 行列の範囲外です。
L848 count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"} → ('2' == '2'
L849 not effects → not []
L852 effects == [("fill", ("right", 1, False))] and not count.attrs → ([('fill', ('r...', 1, False))] == [('fill', ('r...', 1, False))]
期待した例外 ValueError → 検索語と対象を確認してください。
L858 query.attrs == {"aria-invalid": "true"} and query.focused and not effects → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L864 effects == [("find", (" ", "values", True))] and not query.attrs → ([('find', (' ...lues', True))] == [('find', (' ...lues', True))]
L869 address.attrs == {"aria-required": "true"} → {'aria-required': 'true'} == {'aria-required': 'true'}
L870 not nodes["grid-cross-address-required"].hidden → not False
期待した例外 ValueError → セル参照が不正です。
L875 address.value == bad and address.focused and address.attrs["aria-invalid"] == "true" → ('' == '' and True and 'true' == 'true'
期待した例外 ValueError → 別シートのセル範囲を確認してください。
L875 address.value == bad and address.focused and address.attrs["aria-invalid"] == "true" → ('Z99' == 'Z99'
期待した例外 ValueError → 別シートの参照はA1またはA1:B2です。
L875 address.value == bad and address.focused and address.attrs["aria-invalid"] == "true" → ('A1:B2:C3' == 'A1:B2:C3'
L877 scope["checked_input"](address, lambda: editor.cross_address(grid.sheet)) == "'明細'!A1:B3" → "'\u660e\u7d30'!A1:B3" == "'\u660e\u7d30'!A1:B3"
L878 address.attrs == {"aria-required": "true"} → {'aria-required': 'true'} == {'aria-required': 'true'}
L882 nodes["grid-cross-address-required"].hidden and not address.attrs and address.value == "A1:B3" → (True and not {} and 'A1:B3' == 'A1:B3'
L758 {n.name for n in methods} == set(selected) → {'apply', 'loss_required'} == {'apply', 'loss_required'}
L905 fields["loss-required"].hidden is not required → True is not False
L918 saved[0]["sheets"] == [{"id": "test"}] → [{'id': 'test'}] == [{'id': 'test'}]
L919 "aria-invalid" not in fields["loss"].attrs → 'aria-invalid' not in {}
L905 fields["loss-required"].hidden is not required → True is not False
期待した例外 ValueError → 未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。
L909 not saved and (fields["loss"].attrs.get("aria-invalid") == "true") is required → (not [] and (None == 'true') is False)
L910 fields["loss"].checked is False → False is False
期待した例外 ValueError → 未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。
L915 not saved → not []
L905 fields["loss-required"].hidden is not required → False is not True
期待した例外 ValueError → 未対応項目と値の変換を確認し、同意または中止してください。
L909 not saved and (fields["loss"].attrs.get("aria-invalid") == "true") is required → (not [] and ('true' == 'true'
L910 fields["loss"].checked is False → False is False
L918 saved[0]["sheets"] == [{"id": "test"}] → [{'id': 'test'}] == [{'id': 'test'}]
L919 "aria-invalid" not in fields["loss"].attrs → 'aria-invalid' not in {'aria-required': 'true'}
L921 not fields["loss"].attrs → not {}
L930 all(source.count(anchor) == 1 for anchor in anchors) → True
L930 all(source.count(anchor) == 1 for anchor in anchors) → True
L930 all(source.count(anchor) == 1 for anchor in anchors) → True
L930 all(source.count(anchor) == 1 for anchor in anchors) → True
```

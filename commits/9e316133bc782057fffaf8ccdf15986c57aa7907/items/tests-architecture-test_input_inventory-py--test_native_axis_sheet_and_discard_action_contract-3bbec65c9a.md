# シート名と行列数は操作別の項目へ誤りを戻し、未保存の表の取消を確認しない限り原本と編集中内容を保持する。

検査項目 `tests/architecture/test_input_inventory.py::test_native_axis_sheet_and_discard_action_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L1037 not effects and name.value == raw and name.focused and name.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L1037 not effects and name.value == raw and name.focused and name.attrs["aria-invalid"] == "true" → (not [] and '\u3000' == '\u3000'
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L1037 not effects and name.value == raw and name.focused and name.attrs["aria-invalid"] == "true" → (not [] and '\u3042\u3042...2\u3042\u3042' == '\u3042\u3042...2\u3042\u3042'
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L1037 not effects and name.value == raw and name.focused and name.attrs["aria-invalid"] == "true" → (not [] and ' \u539f\u672c ' == ' \u539f\u672c '
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '0' == '0'
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '1001' == '1001'
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '0' == '0'
期待した例外 ValueError → 行列数を確認してください。
L1044 not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '101' == '101'
L1047 effects == [("add", ("新規", 2, 3))] → [('add', ('新規', 2, 3))] == [('add', ('新規', 2, 3))]
L1048 not any(box.attrs for box in (rows, columns, name)) → not False
L1052 effects == [("rename", "原本")] → [('rename', '原本')] == [('rename', '原本')]
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L1056 not effects → not []
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '0' == '0'
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '2001' == '2001'
L1070 effects == [(action, (axis, int(good)))] and not box.attrs → ([('resize', ('row', 2000))] == [('resize', ('row', 2000))]
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '-1' == '-1'
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '4' == '4'
L1070 effects == [(action, (axis, int(good)))] and not box.attrs → ([('freeze', ('row', 0))] == [('freeze', ('row', 0))]
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '0' == '0'
期待した例外 ValueError → 寸法は1〜2000pxです。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '2001' == '2001'
L1070 effects == [(action, (axis, int(good)))] and not box.attrs → ([('resize', ('column', 2000))] == [('resize', ('column', 2000))]
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '' == '' and True and 'true' == 'true'
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '-1' == '-1'
期待した例外 ValueError → 固定する行列数を確認してください。
L1067 not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true" → (not [] and '4' == '4'
L1070 effects == [(action, (axis, int(good)))] and not box.attrs → ([('freeze', ('column', 0))] == [('freeze', ('column', 0))]
L1082 [x[0] for x in effects] == ["confirm"] → ['confirm'] == ['confirm']
L1083 not editor.positions and not nodes["body"].focused → (not {} and not False)
L1087 [x[0] for x in effects] == ["confirm", "close", "selection", "scroll"] → ['confirm', '...on', 'scroll'] == ['confirm', '...on', 'scroll']
L1088 nodes["body"].focused and not editor.positions → (True and not {})
L1082 [x[0] for x in effects] == ["confirm"] → ['confirm'] == ['confirm']
L1083 not editor.positions and not nodes["body"].focused → (not {} and not False)
L1087 [x[0] for x in effects] == ["confirm", "close", "selection", "scroll"] → ['confirm', '...on', 'scroll'] == ['confirm', '...on', 'scroll']
L1088 nodes["body"].focused and not editor.positions → (True and not {})
L1082 [x[0] for x in effects] == ["confirm"] → ['confirm'] == ['confirm']
L1083 not editor.positions and not nodes["body"].focused → (not {} and not False)
L1087 [x[0] for x in effects] == ["confirm", "close", "selection", "scroll"] → ['confirm', '...on', 'scroll'] == ['confirm', '...on', 'scroll']
L1088 nodes["body"].focused and not editor.positions → (True and not {})
L1094 [x[0] for x in effects] == ["close", "selection", "scroll"] → ['close', 'se...on', 'scroll'] == ['close', 'se...on', 'scroll']
L1095 editor.positions == {"table": (0, (0, 0), (0, 0))} → {'table': (0, (0, 0), (0, 0))} == {'table': (0, (0, 0), (0, 0))}
L1100 [x[0] for x in effects] == ["commit", "close", "selection", "scroll"] → ['commit', 'c...on', 'scroll'] == ['commit', 'c...on', 'scroll']
L1101 effects[0][1] == original → {'id': 'table...: [1, 2, 3]}]} == {'id': 'table...: [1, 2, 3]}]}
L1112 all(script.count(marker) == 1 for marker in markers) → True
L1112 all(script.count(marker) == 1 for marker in markers) → True
L1112 all(script.count(marker) == 1 for marker in markers) → True
```

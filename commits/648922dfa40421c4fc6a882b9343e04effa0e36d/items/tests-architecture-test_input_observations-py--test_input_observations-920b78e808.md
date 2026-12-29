# 入力台帳を通常・隔離の実行範囲と合格した全ケースに結び未接続・未到達・別版を拒否する。

検査項目 `tests/architecture/test_input_observations.py::test_input_observations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L56 set(receipt["ranges"]) == {native} → {'tests/e2e/n...e_tables.cjs'} == {'tests/e2e/n...e_tables.cjs'}
L83 data["groups"] == inventory["entries"] and data["source"] == source → ([{'evidence':...': ['field']}] == [{'screens': ...est_inputs']}]
L84 len(observed) == 4 and observed[case + "#selected()"]["cases"] == ["0.md", "1.md"] → (4 == 4 and ['0.md', '1.md'] == ['0.md', '1.md']
L85 observed[ordinary + "#" + marker]["status"] == inputs.ALL → '\u5168\u5b9f...2\u3042\u308a' == '\u5168\u5b9f...2\u3042\u308a'
L86 observed[native + "#" + marker]["stage"] == "native" → 'native' == 'native'
L87 "実機のIME" in (root / "input-observations.md").read_text() → '実機のIME' in '# 画面入力の観測結果\n\n配備元候補 `ffffffffffffffffffffffffffffffffffffffff`、試行 1。\n\n入力宣言と試験の対応は静的に照合し、受入条件は全ケースの合格、ブラウザーは成功した工程で...---: | --- | --- |\n| 入力と訂正 | 1 | 1 | 1 | [QA-001](0.md) | 実機のIME |\n| 入力と訂正 | 1 | 1 | 1 | [QA-001](0.md) | 実機のIME |\n'
期待した例外 ValueError → 入力検査の実行元・試行・対象範囲が一致しません。
期待した例外 ValueError → 入力検査の実行元・試行・対象範囲が一致しません。
期待した例外 ValueError → 入力検査の実行元・試行・対象範囲が一致しません。
期待した例外 ValueError → 入力検査の実行元・試行・対象範囲が一致しません。
期待した例外 ValueError → 入力検査と計測元が一致しません。tests/e2e/flows/inputs.cjs
期待した例外 ValueError → 表計算の入力検査と計測元が一致しません。
期待した例外 ValueError → 表計算の入力検査と計測元が一致しません。
期待した例外 ValueError → Nodeの工程・記録元またはソースが不一致です。native
期待した例外 ValueError → 入力検査の工程が未接続または重複しています。tests/e2e/flows/inputs.cjs
期待した例外 ValueError → 入力の受入結果を確認できません。tests/test_inputs.py::test_inputs
期待した例外 ValueError → 入力の受入条件が未登録または重複しています。tests/test_inputs.py::test_inputs
期待した例外 ValueError → 入力の観測根拠から受入条件を特定できません。tests/test_inputs.py#unknown
期待した例外 ValueError → 入力の観測点を実行していません。tests/e2e/native_tables.cjs#assert.fail('未実行') 未実行範囲
期待した例外 ValueError → 入力の観測点を実行していません。tests/e2e/flows/inputs.cjs#assert.fail('未実行') 未実行範囲
期待した例外 ValueError → 入力の観測根拠から受入条件を特定できません。tests/test_inputs.py#test_unknown
期待した例外 ValueError → 入力のブラウザー観測点がありません。未接続
```

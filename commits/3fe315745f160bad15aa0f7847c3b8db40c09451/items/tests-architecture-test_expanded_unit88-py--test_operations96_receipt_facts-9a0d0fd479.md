# 旧168認可ケースの実属性取得元・物理行版・拒否時差分を受領し、欠落・付替え・過剰変更を拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_operations96_receipt_facts`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L10338 len(cases) == 168 → 168 == 168
L10357 report["rows"] == original and report["attribute_sources"] == policy.ATTRIBUTE_SOURCES → ([{'actor': 'a...se, ...}, ...] == [{'actor': 'a...se, ...}, ...]
期待した例外 ValueError → 追加認可の証跡一覧が不正です。
期待した例外 ValueError → 追加認可の証跡一覧が不正です。
期待した例外 ValueError → 追加認可の証跡項目が欠落または余剰です。
期待した例外 ValueError → 追加認可のケースが欠落しています。
期待した例外 ValueError → 追加認可のケースが不明または重複しています。
期待した例外 ValueError → 追加認可の証跡項目が欠落または余剰です。
期待した例外 ValueError → 追加認可の証跡項目が欠落または余剰です。
期待した例外 ValueError → 追加認可の証跡項目が欠落または余剰です。
期待した例外 ValueError → 追加認可の証跡項目が欠落または余剰です。
期待した例外 ValueError → 追加認可のケースが不明または重複しています。
期待した例外 ValueError → 追加認可のケースが不明または重複しています。
期待した例外 ValueError → 追加認可の対象画面・操作・受入条件が一致しません。
期待した例外 ValueError → 追加認可の対象画面・操作・受入条件が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
期待した例外 ValueError → 追加認可の要求直前属性の取得元が欠落しています。
期待した例外 ValueError → 追加認可の要求直前属性の取得元が欠落しています。
期待した例外 ValueError → 追加認可の要求直前属性の取得元が欠落しています。
期待した例外 ValueError → 追加認可の属性型が不正です。
期待した例外 ValueError → 追加認可の実所属属性がfixtureと一致しません。
期待した例外 ValueError → 追加認可の実主体属性がfixtureと一致しません。
期待した例外 ValueError → 追加認可の実主体属性がfixtureと一致しません。
期待した例外 ValueError → 追加認可の実対象属性がfixtureと一致しません。
期待した例外 ValueError → 追加認可の実対象属性がfixtureと一致しません。
期待した例外 ValueError → 追加認可の未発行preview受付を観測済みにできません。
期待した例外 ValueError → 追加認可の未発行preview受付を観測済みにできません。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の確定物理行版の記録が不正です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の実preview受付属性が不正です。
期待した例外 ValueError → 追加認可の実preview受付属性が不正です。
期待した例外 ValueError → 追加認可の実preview受付属性が不正です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の許可/拒否に対応する確定行または物理版が不一致です。
期待した例外 ValueError → 追加認可の監査出力確定行が不正です。
期待した例外 ValueError → 追加認可の監査出力確定行が不正です。
期待した例外 ValueError → 追加認可の実主体属性がfixtureと一致しません。
```

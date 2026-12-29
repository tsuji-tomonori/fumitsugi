# 既存表の実削除に必要な案内・撮影・保存結果を削除や誤リンクから守る。

検査項目 `tests/architecture/test_guide_associations_unit.py::test_managed_removal_guide_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
期待した例外 ValueError → 管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188
```

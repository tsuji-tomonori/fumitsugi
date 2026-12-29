# 追加認可の全ケース・属性取得元・独立期待値と未比較のHTTP操作一覧を改変や欠落から守る。

検査項目 `tests/test_model_authorization.py::test_lifecycle96_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L609 {row[2] for row in OPERATIONS.values()} <= ids → {'ACCESS-003', 'ACCESS-014', 'ACCESS-042', 'ACCESS-044', 'OPS-051', 'PUB-003', ...} <= {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L611 inventory["total"] == len(inventory["covered"]) + len(inventory["excluded"]) → 58 == (32 + 26)
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L614 {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False} → {False, True} == {False, True}
L653 extract_lifecycle96(path)["rows"] == rows → [{'actor': 'o...se, ...}, ...] == [{'actor': 'o...se, ...}, ...]
期待した例外 ValueError → 文書管理・失効のケースが欠落しています。
期待した例外 ValueError → 文書管理・失効のケースが不明または重複しています。
期待した例外 ValueError → 文書管理・失効の独立期待値とHTTP実測が不一致です。
期待した例外 ValueError → 文書管理・失効の属性取得元が欠けています。
期待した例外 ValueError → Cedarの比較・対象外操作の一覧が一致しません。
```

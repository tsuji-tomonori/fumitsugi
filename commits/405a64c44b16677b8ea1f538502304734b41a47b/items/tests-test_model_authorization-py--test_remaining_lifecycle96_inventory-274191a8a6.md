# 現行の全HTTPルートを比較対象とし、残りの測定・権限属性・本文・外部呼出し記録の欠落や改変を拒否する。

検査項目 `tests/test_model_authorization.py::test_remaining_lifecycle96_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L698 {spec[2] for spec in OPERATIONS.values()} <= ids → {'ACCESS-003', 'ACCESS-005', 'ACCESS-006', 'ACCESS-007', 'ACCESS-008', 'ACCESS-014', ...} <= {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L700 scope["total"] == len(scope["covered"]) and not scope["excluded"] → (59 == 59 and not [])
期待した例外 ValueError → Cedar比較の全HTTP操作在庫が一致しません。
L757 extract_remaining96(path)["rows"] == rows → [{'actor': 'o...ue, ...}, ...] == [{'actor': 'o...ue, ...}, ...]
期待した例外 ValueError → 残り認可ケースが欠落しています。
期待した例外 ValueError → 残り認可ケースが不明または重複しています。
期待した例外 ValueError → 残り認可の取得元が不足しています。
期待した例外 ValueError → 残り認可の合成外部呼出し記録が不一致です。
期待した例外 ValueError → 残り認可の本文記録が不一致です。
期待した例外 ValueError → 監査検索票の識別子が不正です。
```

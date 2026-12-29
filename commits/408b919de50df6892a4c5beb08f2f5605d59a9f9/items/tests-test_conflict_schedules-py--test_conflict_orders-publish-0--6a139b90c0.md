# 業務担当者は双方の確定順で管理者、承認、失効、返却、再配信の同期点と対象外データの不変を確認できる。

検査項目 `tests/test_conflict_schedules.py::test_conflict_orders[publish-0]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L35 record["connections"] >= 3 and record["unchanged"] → (3 >= 3 and True)
L36 result["admins"] and result["events"] == model.steps(name, reverse) → (['operator', 'other'] and [['A', 'read'...commit'], ...] == [['A', 'read'...commit'], ...]
L37 result == model.outcome(name, reverse) → {'events': [[...]], ...}, ...} == {'events': [[... 1, ...}, ...}
```

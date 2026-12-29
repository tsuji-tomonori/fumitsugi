# 運用者は模擬SQLSTATE競合の取消と、送信後の応答消失で重複し得る外部配送を区別できる。

検査項目 `tests/test_conflict_schedules.py::test_external_boundary`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Conflict → 
L65 isinstance(failure.value.__cause__, SerializationFailure) → True
L67 response.status_code == 409 and snapshot() == before → (409 == 409 and {('access', '...], ...}), ...} == {('access', '...], ...}), ...}
L80 sent == ["r5"] and snapshot() == before → (['r5'] == ['r5']
L84 snapshot() == recovered and sent == ["r5", "r5"] → ({('access', '...], ...}), ...} == {('access', '...], ...}), ...}
L85 recovered["outbox", "r5"][0] == before["outbox", "r5"][0] + 1 → 2 == (1 + 1)
```

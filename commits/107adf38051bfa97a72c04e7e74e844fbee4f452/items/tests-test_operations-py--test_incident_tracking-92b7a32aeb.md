# 配備失敗の実行URLを全状態で照合し、再実行では同じ障害を、別の実行では別の障害を追跡する。

検査項目 `tests/test_operations.py::test_incident_tracking`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L826 run(11) == run(11) == 1 → 1 == 1
L828 run(11) == 1 and run(112) == 2 → (1 == 1 and 2 == 2)
L829 len(issues) == 2 → 2 == 2
```

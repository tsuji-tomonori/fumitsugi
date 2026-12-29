# 認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。

検査項目 `tests/architecture/test_infrastructure.py::test_smoke_cleanup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 KeyError → 'GITHUB_RUN_ID'
期待した例外 TimeoutExpired → Command 'browser' timed out after 240 seconds
L538 create["action"] == "create" and remove == {"action": "remove", "id": "subject", "run": create["run"]} → ('create' == 'create'
```

# 認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。

検査項目 `tests/architecture/test_infrastructure.py::test_smoke_cleanup`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 KeyError → 'GITHUB_RUN_ID'
期待した例外 TimeoutExpired → Command 'browser' timed out after 240 seconds
L203 create["action"] == "create" and remove == {"action": "remove", "id": "subject", "run": create["run"]} → ('create' == 'create'
```

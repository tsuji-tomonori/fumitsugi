# 未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。

検査項目 `tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L174 subprocess.run(["node", "-e", program], check=True).returncode == 0 → 0 == 0
L176 missing.returncode == 1 and "設定が不足" in missing.stderr → (1 == 1 and '設定が不足' in '配備検証の設定が不足しています。\n')
```

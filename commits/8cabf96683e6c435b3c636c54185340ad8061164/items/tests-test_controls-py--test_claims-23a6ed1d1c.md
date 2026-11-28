# アクセス用トークンと監査グループの所属をAPI Gatewayのクレームから読む。

検査項目 `tests/test_controls.py::test_claims`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L21 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True) → ('u', True) == ('u', True)
L21 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True) → ('u', True) == ('u', True)
L21 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True) → ('u', True) == ('u', True)
L22 actor(sub="u", token_use="access") == ("u", False) → ('u', False) == ('u', False)
期待した例外 Problem → ログインが必要です。
```

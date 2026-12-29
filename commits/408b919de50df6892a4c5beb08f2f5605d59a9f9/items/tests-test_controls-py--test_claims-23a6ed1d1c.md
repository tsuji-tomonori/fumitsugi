# アクセス用トークンと監査グループの所属をAPI Gatewayのクレームから読む。

検査項目 `tests/test_controls.py::test_claims`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 再度ログインしてください。
L34 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True, False) → ('u', True, False) == ('u', True, False)
L34 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True, False) → ('u', True, False) == ('u', True, False)
L34 actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True, False) → ('u', True, False) == ('u', True, False)
L35 actor(sub="u", token_use="access") == ("u", False, False) → ('u', False, False) == ('u', False, False)
L36 actor(sub="u", token_use="access", **{"cognito:groups": ["admins"]}) == ("u", False, True) → ('u', False, True) == ('u', False, True)
期待した例外 Problem → ログインが必要です。
```

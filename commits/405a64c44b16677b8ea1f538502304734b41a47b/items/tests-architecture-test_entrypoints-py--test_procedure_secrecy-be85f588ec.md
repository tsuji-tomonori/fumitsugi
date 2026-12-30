# 環境変数と秘密情報は名前だけを列挙し、認証値の直書きや配備先の変更を拒否する。

検査項目 `tests/architecture/test_entrypoints.py::test_procedure_secrecy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L188 values == {"env": ["API_TOKEN", "MESSAGE"], "secrets": ["DEPLOY_TOKEN"], "vars": []} → {'env': ['API...], 'vars': []} == {'env': ['API...], 'vars': []}
L189 secret not in json.dumps(values) → 'private-fixture' not in '{"env": ["A... "vars": []}'
期待した例外 ValueError → 認証情報を直接設定できません。
期待した例外 ValueError → 認証情報のリテラルを手順に含められません。
期待した例外 ValueError → 認証情報を直接設定できません。
期待した例外 ValueError → 環境変数名を確認してください。
L213 entries.workflows(tmp_path, {DEPLOY})[DEPLOY]["events"] == ["push"] → ['push'] == ['push']
期待した例外 ValueError → 不正なジョブ名です。
期待した例外 ValueError → 未確認の起動条件です。
期待した例外 ValueError → 配備の起動条件を確認してください。
期待した例外 ValueError → 配備条件が案内と一致しません。
```

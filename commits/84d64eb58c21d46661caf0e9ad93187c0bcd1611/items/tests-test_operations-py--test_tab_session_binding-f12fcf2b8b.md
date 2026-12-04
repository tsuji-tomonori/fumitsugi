# 本人確認時と異なるタブの認証状態で更新せず、以前の応答で新しいログインを消さない。

検査項目 `tests/test_operations.py::test_tab_session_binding`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L125 session.bind_session() == "first" → 'first' == 'first'
期待した例外 ValueError → ログイン状態が変わりました。画面を開き直してください。
L130 session.bind_session() == "second" → 'second' == 'second'
期待した例外 ValueError → ログイン状態が変わりました。画面を開き直してください。
L139 values["access"] == session.bind_session() == "third" → 'third' == 'third'
期待した例外 ValueError → ログインの有効期限が切れました。再度ログインしてください。
L144 session.bind_session() is None → None is None
```

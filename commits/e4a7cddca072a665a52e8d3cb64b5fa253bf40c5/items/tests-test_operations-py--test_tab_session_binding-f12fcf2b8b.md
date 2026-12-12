# 本人確認時と異なるタブの認証状態で更新せず、以前の応答で新しいログインを消さない。

検査項目 `tests/test_operations.py::test_tab_session_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L134 session.bind_session() == "first" → 'first' == 'first'
期待した例外 ValueError → ログイン状態が変わりました。画面を開き直してください。
L139 session.bind_session() == "second" → 'second' == 'second'
期待した例外 ValueError → ログイン状態が変わりました。画面を開き直してください。
L148 values["access"] == session.bind_session() == "third" → 'third' == 'third'
期待した例外 ValueError → ログインの有効期限が切れました。再度ログインしてください。
L153 session.bind_session() is None → None is None
```

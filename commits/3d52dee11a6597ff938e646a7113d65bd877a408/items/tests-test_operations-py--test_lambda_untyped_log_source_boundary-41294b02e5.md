# 配備対象の直接ログを拒み、型付き出力とツール・テスト・通常のファイル処理を区別する。

検査項目 `tests/test_operations.py::test_lambda_untyped_log_source_boundary`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1537 len(baseline) == 9 and sum(map(len, baseline.values())) == 10 → (9 == 9 and 10 == 10)
L1541 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/agent/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/model/src/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/database/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/model/encoder/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力'), (2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/model/encoder/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(2, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1567 errors and all("型付きEvent以外" in cause for _, cause in errors) → ([(1, '型付きEvent以外のLambda直接ログ出力')] and True)
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:1 型付きEvent以外のLambda直接ログ出力
L1571 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1576 not list(violations(original, "packages/backend/src/event_log.py")) → not []
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/event_log.py:137 型付きEvent以外のLambda直接ログ出力
L1585 original != without_secret → '"""ブラウザーセッション。\n\n入出力：認可コードと検証子を交換し、アクセストークンとセッション用Cookieを返す。\n副作用：認証サービスに問い合わせ、ログアウト時にはCookieの削除を指示する。\n"""\n\nimpor...    return reply(503, {"detail": "認証サービスに接続できません。"})\n    return reply(200, {"access_token": [非表示]}, proof(access))\n' != '"""ブラウザーセッション。\n\n入出力：認可コードと検証子を交換し、アクセストークンとセッション用Cookieを返す。\n副作用：認証サービスに問い合わせ、ログアウト時にはCookieの削除を指示する。\n"""\n\nimpor...    return reply(503, {"detail": "認
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1590 writer_sites(fixture) == baseline → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1593 not list(violations("print('synthetic')\n", outside)) → not []
L1593 not list(violations("print('synthetic')\n", outside)) → not []
L1593 not list(violations("print('synthetic')\n", outside)) → not []
L1598 not list(violations(benign, "packages/backend/src/synthetic_benign.py")) → not []
```

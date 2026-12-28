# 障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。

検査項目 `tests/test_operations.py::test_error_notification`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L49 not client.start_execution.called → not False
L63 client.start_execution.call_count == 1 and notice["stateMachineArn"] == "test-flow" → (1 == 1 and 'test-flow' == 'test-flow'
L65 "00000000-0000-4000-a000-000000000001" in message → '00000000-0000-4000-a000-000000000001' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\nログ内の絞り込み条件："00000000-0000-40...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000'
L66 "private-text" not in message and "$2Foperations" in message → ('private-text' not in '障害分類：処理\n要求...nd$3D1300000'
L67 "start$3D700000$26end$3D1300000" in message → 'start$3D700000$26end$3D1300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\nログ内の絞り込み条件："00000000-0000-40...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000'
```

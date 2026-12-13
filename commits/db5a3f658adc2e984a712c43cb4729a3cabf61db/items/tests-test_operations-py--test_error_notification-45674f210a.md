# 障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。

検査項目 `tests/test_operations.py::test_error_notification`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L45 not client.start_execution.called → not False
L59 client.start_execution.call_count == 1 and notice["stateMachineArn"] == "test-flow" → (1 == 1 and 'test-flow' == 'test-flow'
L61 "00000000-0000-4000-a000-000000000001" in message → '00000000-0000-4000-a000-000000000001' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\nhttps://ap-northeast-1...gion=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01$3Fstart$3D700000$26end$3D1300000'
L62 "private-text" not in message and "$2Foperations" in message → ('private-text' not in '障害分類：処理\n要求...nd$3D1300000'
L63 "start$3D700000$26end$3D1300000" in message → 'start$3D700000$26end$3D1300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\nhttps://ap-northeast-1...gion=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01$3Fstart$3D700000$26end$3D1300000'
```

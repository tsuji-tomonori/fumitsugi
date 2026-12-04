# 障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。

検査項目 `tests/test_operations.py::test_error_notification`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L45 not client.publish.called → not False
L58 notice["TopicArn"] == "test-topic" → 'test-topic' == 'test-topic'
L59 "00000000-0000-4000-a000-000000000001, 22, 33" in notice["Message"] → '00000000-0000-4000-a000-000000000001, 22, 33' in 'エラー 3件\nリクエストまたはイベントID：00000000-0000-4000-a000-000000000001, 22, 33\nhttps://ap-northeast-1.console.aws.amazon.com/cloudwatch/home?region=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01'
L60 "private-text" not in notice["Message"] → 'private-text' not in 'エラー 3件\nリクエ...runtime$2F01'
L61 "$2Foperations" in notice["Message"] → '$2Foperations' in 'エラー 3件\nリクエストまたはイベントID：00000000-0000-4000-a000-000000000001, 22, 33\nhttps://ap-northeast-1.console.aws.amazon.com/cloudwatch/home?region=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01'
```

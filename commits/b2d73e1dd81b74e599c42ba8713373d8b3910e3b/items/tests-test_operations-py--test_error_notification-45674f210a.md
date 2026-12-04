# 障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。

検査項目 `tests/test_operations.py::test_error_notification`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L45 not client.publish.called → not False
L53 notice["TopicArn"] == "test-topic" → 'test-topic' == 'test-topic'
L54 "request-1, second, third" in notice["Message"] → 'request-1, second, third' in 'エラー 3件\nリクエストまたはイベントID：request-1, second, third\nhttps://ap-northeast-1.console.aws.amazon.com/cloudwatch/home?region=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01'
L55 "private-text" not in notice["Message"] → 'private-text' not in 'エラー 3件\nリクエ...runtime$2F01'
L56 "$2Foperations" in notice["Message"] → '$2Foperations' in 'エラー 3件\nリクエストまたはイベントID：request-1, second, third\nhttps://ap-northeast-1.console.aws.amazon.com/cloudwatch/home?region=ap-northeast-1#logsV2:log-groups/log-group/$2Foperations/log-events/runtime$2F01'
```

# 通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。

検査項目 `tests/test_operations.py::test_failure_batch_resume`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L90 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L91 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L90 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L91 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L121 raised → True
L122 len(accepted) == 1 and len(pending) == 2 → (1 == 1 and 2 == 2)
L90 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L91 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L90 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L91 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L90 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L91 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L124 pending[0] == pending[2] and pending[1] == pending[3] → ('9d577e901c43...413595c889a10' == '9d577e901c43...413595c889a10'
L125 len(pending) == 5 and len(accepted) == 3 → (5 == 5 and 3 == 3)
L133 list(payload) == ["message"] → ['message'] == ['message']
L135 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\nhttps://ap-northeast-1...heast-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D700000$26end$3D1300000'
L136 all(value not in text for value in private) → True
L137 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\nhttps://ap-northeast-1...heast-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D700000$26end$3D1300000' and 'start$3D700000$26end$3D1300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\nht
L138 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
L133 list(payload) == ["message"] → ['message'] == ['message']
L135 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\nhttps://ap-northeast-1...east-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D1700000$26end$3D2300000'
L136 all(value not in text for value in private) → True
L137 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\nhttps://ap-northeast-1...east-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D1700000$26end$3D2300000' and 'start$3D1700000$26end$3D2300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\nh
L138 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
L133 list(payload) == ["message"] → ['message'] == ['message']
L135 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\nhttps://ap-northeast-1...east-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D3700000$26end$3D4300000'
L136 all(value not in text for value in private) → True
L137 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\nhttps://ap-northeast-1...east-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations/log-events/fixture-stream$3Fstart$3D3700000$26end$3D4300000' and 'start$3D3700000$26end$3D4300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\nh
L138 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
```

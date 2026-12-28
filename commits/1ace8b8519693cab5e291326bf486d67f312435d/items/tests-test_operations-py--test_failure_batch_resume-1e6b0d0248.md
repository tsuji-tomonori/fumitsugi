# 通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。

検査項目 `tests/test_operations.py::test_failure_batch_resume`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L93 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L94 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L93 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L94 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L125 raised → True
L126 len(accepted) == 1 and len(pending) == 2 → (1 == 1 and 2 == 2)
L93 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L94 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L93 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L94 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L93 stateMachineArn == "fixture-delivery" → 'fixture-delivery' == 'fixture-delivery'
L94 isinstance(name, str) and len(name) == 64 → (True and 64 == 64)
L128 pending[0] == pending[2] and pending[1] == pending[3] → ('9d577e901c43...413595c889a10' == '9d577e901c43...413595c889a10'
L129 len(pending) == 5 and len(accepted) == 3 → (5 == 5 and 3 == 3)
L137 list(payload) == ["message"] → ['message'] == ['message']
L139 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：1（今回の購読配信内・重複行を...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000'
L140 all(value not in text for value in private) → True
L141 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：1（今回の購読配信内・重複行を...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000' and 'start$3D700000$26end$3D1300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害
L142 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
L137 list(payload) == ["message"] → ['message'] == ['message']
L139 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\n障害ログ件数：1（今回の購読配信内・重複行を...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D1700000$26end$3D2300000'
L140 all(value not in text for value in private) → True
L141 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\n障害ログ件数：1（今回の購読配信内・重複行を...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D1700000$26end$3D2300000' and 'start$3D1700000$26end$3D2300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000003\n障
L142 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
L137 list(payload) == ["message"] → ['message'] == ['message']
L139 f"要求ID：{request}\n相関ID：{trace}\n" in text → '要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\n障害ログ件数：1（今回の購読配信内・重複行を...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D3700000$26end$3D4300000'
L140 all(value not in text for value in private) → True
L141 "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text → ('fixture-stream' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\n障害ログ件数：1（今回の購読配信内・重複行を...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D3700000$26end$3D4300000' and 'start$3D3700000$26end$3D4300000' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000002\n相関ID：00000000-0000-4000-a000-000000000004\n障
L142 all(value not in text for value in (first, worker, second, third) if value not in {trace, request}) → True
```

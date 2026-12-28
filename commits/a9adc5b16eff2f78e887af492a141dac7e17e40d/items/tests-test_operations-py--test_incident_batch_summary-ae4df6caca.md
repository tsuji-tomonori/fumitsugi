# 同一実行の重複障害だけをまとめて調査時間帯と安全な絞り込み先を示し、別相関・長大入力・通知元外を混入させない。

検査項目 `tests/test_operations.py::test_incident_batch_summary`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L992 not client.start_execution.called → not False
L995 len(notices) == 5 → 5 == 5
L1011 notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest() → '9d577e901c43...413595c889a10' == '9d577e901c43...413595c889a10'
L1011 notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest() → '0d370e5ec554...61e2bb201447f' == '0d370e5ec554...61e2bb201447f'
L1011 notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest() → 'd97a4a546f71...daf77c8282b1a' == 'd97a4a546f71...daf77c8282b1a'
L1011 notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest() → '0ece1b2e2218...5e2386768e396' == '0ece1b2e2218...5e2386768e396'
L1011 notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest() → 'ffaca4eddafc...924bc80aaee7d' == 'ffaca4eddafc...924bc80aaee7d'
L1013 (
        "障害ログ件数：3" in summary
        and "処理" not in summary
        and "外部依存" in summary
        and "非同期" in summary
        and "start$3D700000$26end$3D1900000" in summary
    ) → ('障害ログ件数：3' in '障害分類：タイムアウト、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：3（...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '処理' not in '障害分類：タイムアウト...nd$3D1900000'
L1020 "タイムアウト" in summary and "start$3D700000$26end$3D1900000" in summary → ('タイムアウト' in '障害分類：タイムアウト、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：3（...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and 'start$3D700000$26end$3D1900000' in '障害分類：タイムアウト、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-00000000000
L1021 "ログ内の絞り込み条件：" + f'"{request_id}"' in summary → ('ログ内の絞り込み条件：' + '"00000000-0000-4000-a000-000000000001"') in '障害分類：タイムアウト、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：3（...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000'
L1022 all(value not in summary for value in ids[1:]) → True
L1023 f'"{worker}" "{trace_a}"' in by_key[(worker, trace_a)] and trace_b not in by_key[(worker, trace_a)] → ('"00000000-0000-4000-a000-000000000003" "00000000-0000-4000-a000-000000000004"' in '障害分類：非同期\n要求ID：00000000-0000-4000-a000-000000000003\n相関ID：00000000-0000-4000-a000-000000000004\n障害ログ件数：1（今回の購読配信内・重複行...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D4700000$26end$3D5300000' and '00000000-00...000000000005' not in '障害分類：非同期\n要...nd$3D5300000'
L1024 "時間帯：記録なし" in by_key[(hashlib.sha256(secret.encode()).hexdigest(),)] → '時間帯：記録なし' in '障害分類：処理\n要求ID：未記録\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。ストリームと時間帯で調査してください。\n調査時間帯：記録なし\nログの原文は閲覧権限のある運用担当者だけ...-group/$2Ffixture$2Foperations/log-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D'
L1025 "要求ID未記録" in by_key[(hashlib.sha256(secret.encode()).hexdigest(),)] → '要求ID未記録' in '障害分類：処理\n要求ID：未記録\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。ストリームと時間帯で調査してください。\n調査時間帯：記録なし\nログの原文は閲覧権限のある運用担当者だけ...-group/$2Ffixture$2Foperations/log-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D'
L1026 all(secret not in value and "c" * 24 not in value for value in by_key.values()) → True
L1027 all(len(value.encode()) <= NOTICE_MAX_BYTES for value in by_key.values()) → True
L1031 [call.kwargs for call in client.start_execution.call_args_list] == notices → [{'stateMachi...abcdef$5D"}'}] == [{'stateMachi...abcdef$5D"}'}]
L1040 [call.kwargs for call in client.start_execution.call_args_list] == notices → [{'stateMachi...abcdef$5D"}'}] == [{'stateMachi...abcdef$5D"}'}]
L1046 "障害ログ件数：1" in message and "ログのリンクを生成できません" in message → ('障害ログ件数：1' in '障害分類：外部依存\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：1（今回の購読配信内・重複...ast-1.console.aws.amazon.com/cloudwatch/home?region=ap-northeast-1#logsV2:log-groups/log-group/$2Ffixture$2Foperations' and 'ログのリンクを生成できません' in '障害分類：外部依存\n要求ID：00000000-0000-4000-a000-000000000001\n相関ID：00000000-0000-4000-a000-000000000001\n障害ログ件数：1（今回の購読配信内・重複..
L1047 secret not in message and len(message.encode()) <= NOTICE_MAX_BYTES → ('fixture-doc...nature-token' not in '障害分類：外部依存\n...2Foperations'
```

# 実出力ログの行ID・外側実行ID・時刻が対立した場合は別実行に結び付けず、正規原本・通知の再送識別子を維持する。

検査項目 `tests/test_operations.py::test_incident_conflicting_origin_and_timestamp`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1292 len(records) == 4 and all(item.levelno == logging.ERROR for item in caplog.records) → (4 == 4 and True)
L1293 secret not in caplog.text and json.loads(records[0])["requestId"] == request → ('fixture-do-...nature-token' not in 'ERROR    pa...atus":500}\n'
L1343 failure_event(rejected_outer) is None and failure_event(runtime_bad) is None → (None is None and None is None)
L1344 failure_event(valid) is not None and failure_event(runtime_good) is not None → ((<Failure.DEPENDENCY: '外部依存'>, '00000000-0000-4000-a000-000000000270', '00000000-0000-4000-a000-000000000270', ['00000000-0000-4000-a000-000000000270'], True) is not None and (<Failure.APPLICATION: '処理'>, '00000000-0000-4000-a000-000000000270', '00000000-0000-4000-a000-000000000270', ['00000000-0000-4000-a000-000000000270'], False) is not None)
L1346 failure_event(row("legacy", 0, 1_000_000)) == failure_event(valid) → (<Failure.DEP...00270'], True) == (<Failure.DEP...00270'], True)
L1388 set(expected) == {name(request), name(worker, other), name(independent)} → {'90666a997f2...6b85256dcf96'} == {'90666a997f2...6b85256dcf96'}
L1390 "障害ログ件数：3" in message and "外部依存" in message and "非同期" in message and "処理" in message → ('障害ログ件数：3' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000270\n相関ID：00000000-0000-4000-a000-000000000270\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '外部依存' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000270\n相関ID：00000000-0000-4000-a000-000000000270\n障害ログ件数：3（今回の購...g-events/
L1391 "タイムアウト" not in message and "700000〜1900000" in message → ('タイムアウト' not in '障害分類：処理、外部依...nd$3D1900000'
L1392 "start$3D700000$26end$3D1900000" in message and other not in message and worker not in message → ('start$3D700000$26end$3D1900000' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000270\n相関ID：00000000-0000-4000-a000-000000000270\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '00000000-00...000000000271' not in '障害分類：処理、外部依...nd$3D1900000'
L1393 f'"{request}"' in message and independent not in message → ('"00000000-0000-4000-a000-000000000270"' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000270\n相関ID：00000000-0000-4000-a000-000000000270\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '00000000-00...000000000273' not in '障害分類：処理、外部依...nd$3D1900000'
L1395 "障害ログ件数：1" in index_message and "start$3D1700000$26end$3D2300000" in index_message → ('障害ログ件数：1' in '障害分類：データベース\n要求ID：00000000-0000-4000-a000-000000000272\n相関ID：00000000-0000-4000-a000-000000000271\n障害ログ件数：1（今回の購読配信内・...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D1700000$26end$3D2300000' and 'start$3D1700000$26end$3D2300000' in '障害分類：データベース\n要求ID：00000000-0000-4000-a000-000000000272\n相関ID：00000000-0000-4000-a000-000000000271\n障害ロ
L1396 f'"{worker}" "{other}"' in index_message and request not in index_message → ('"00000000-0000-4000-a000-000000000272" "00000000-0000-4000-a000-000000000271"' in '障害分類：データベース\n要求ID：00000000-0000-4000-a000-000000000272\n相関ID：00000000-0000-4000-a000-000000000271\n障害ログ件数：1（今回の購読配信内・...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D1700000$26end$3D2300000' and '00000000-00...000000000270' not in '障害分類：データベース...nd$3D2300000'
L1398 "障害ログ件数：1" in uncertain and "調査時間帯：記録なし" in uncertain and "start$3D" not in uncertain → ('障害ログ件数：1' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000273\n相関ID：00000000-0000-4000-a000-000000000273\n障害ログ件数：1（今回の購読配信内・重複行を...-group/$2Ffixture$2Foperations/log-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D' and '調査時間帯：記録なし' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000273\n相関ID：00000000-0000-4000-a000-000000000273\n障害ログ件数：1（今回の購読配信内・重複行を...-gr
L1399 all(
        secret not in value and "a" * 24 not in value and len(value.encode()) <= NOTICE_MAX_BYTES
        for value in expected.values()
    ) → True
L1403 send(list(reversed(rows))) == expected → {'bf569e9ceba...nd$3D2300000'} == {'bf569e9ceba...789abcdef$5D'}
L1404 send(rows, "/fixture/reporter") == {} → {} == {}
L1408 send(rows) == expected → {'bf569e9ceba...789abcdef$5D'} == {'bf569e9ceba...789abcdef$5D'}
```

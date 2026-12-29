# 正規のAPI・公開・索引ログだけを配信条件に沿ってまとめ、不正相関の順序・壊れた一行・再送で通知を失わない。

検査項目 `tests/test_operations.py::test_incident_source_and_order`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1062 subscription_terms(pattern) == {
        ("level", "ERROR"),
        ("record.status", "error"),
        ("record.status", "timeout"),
    } → {('level', 'E...', 'timeout')} == {('level', 'E...', 'timeout')}
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1087 (str(api_event.requestId), str(api_event.trace)) == (request, request) → ('00000000-00...000000000101') == ('00000000-00...000000000101')
L1088 (str(indexed.requestId), str(indexed.trace)) == (worker, request) → ('00000000-00...000000000101') == ('00000000-00...000000000101')
L1089 [item.levelno for item in caplog.records] == [
        logging.ERROR,
        logging.ERROR,
        logging.INFO,
        logging.ERROR,
        logging.ERROR,
    ] → [40, 40, 20, 40, 40] == [40, 40, 20, 40, 40]
L1171 set(notices) == {name([request]), name([worker, request]), name([worker, other])} → {'23fb7964c06...39ac22a55e77'} == {'23fb7964c06...39ac22a55e77'}
L1173 f"要求ID：{request}\n相関ID：{request}\n" in summary → '要求ID：00000000-0000-4000-a000-000000000101\n相関ID：00000000-0000-4000-a000-000000000101\n' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000101\n相関ID：00000000-0000-4000-a000-000000000101\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000'
L1174 "障害ログ件数：3" in summary and "非同期" in summary and "外部依存" in summary and "処理" in summary → ('障害ログ件数：3' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000101\n相関ID：00000000-0000-4000-a000-000000000101\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '非同期' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000101\n相関ID：00000000-0000-4000-a000-000000000101\n障害ログ件数：3（今回の購...g-events/2
L1175 "タイムアウト" not in summary and other not in summary and worker not in summary → ('タイムアウト' not in '障害分類：処理、外部依...nd$3D1900000'
L1176 "start$3D700000$26end$3D1900000" in summary and f'"{request}"' in summary → ('start$3D700000$26end$3D1900000' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000101\n相関ID：00000000-0000-4000-a000-000000000101\n障害ログ件数：3（今回の購...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1900000' and '"00000000-0000-4000-a000-000000000101"' in '障害分類：処理、外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000101\n相関ID：0000000
L1177 other not in notices[name([worker, request])] and request not in notices[name([worker, other])] → ('00000000-00...000000000102' not in '{"message":...$3D2300000"}'
L1178 all(secret not in item and "c" * 24 not in item for item in notices.values()) → True
L1179 all(len(json.loads(item)["message"].encode()) <= NOTICE_MAX_BYTES for item in notices.values()) → True
L1183 not client.start_execution.called → not False
L1185 actual() == notices → {'7db7103dc30...$3D2300000"}'} == {'7db7103dc30...$3D4300000"}'}
L1191 actual() == notices → {'7db7103dc30...$3D4300000"}'} == {'7db7103dc30...$3D4300000"}'}
```

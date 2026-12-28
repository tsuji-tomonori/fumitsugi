# 障害の要求IDと業務相関IDを記録の有無で分け、旧配送識別子・調査時刻を維持し、出力条件の変更を検査する。

検査項目 `tests/test_operations.py::test_incident_recorded_identifiers_only`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1429 item.requestId is None and str(item.trace) == key → (None is None and '00000000-000...-000000000372' == '00000000-000...-000000000372'
L1429 item.requestId is None and str(item.trace) == key → (None is None and '00000000-000...-000000000374' == '00000000-000...-000000000374'
L1429 item.requestId is None and str(item.trace) == key → (None is None and '00000000-000...-000000000375' == '00000000-000...-000000000375'
L1476 set(observed) == {name(key) for key in (trace, runtime, missing_key, combined, outer)} → {'0a79b8d1abb...3e99d11c0115'} == {'0a79b8d1abb...3e99d11c0115'}
L1478 "要求ID：未記録\n相関ID：未記録\n" in missing and "要求ID未記録" in missing → ('要求ID：未記録\n相関ID：未記録\n' in '障害分類：処理\n要求ID：未記録\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。ストリームと時間帯で調査してください。\n調査時間帯（Unix時刻ms）：2700000〜3300000\...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D2700000$26end$3D3300000' and '要求ID未記録' in '障害分類：処理\n要求ID：未記録\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。ストリームと時間帯で調査してください。\n調査時間帯（Unix時刻ms）：2700000〜33000
L1479 missing_key not in missing and "絞り込み条件" not in missing and "2700000〜3300000" in missing → ('34376b39ca7...aed7cdf007e2' not in '障害分類：処理\n要求...nd$3D3300000'
L1481 f"要求ID：未記録\n相関ID：{trace}\n" in actual_trace and f'絞り込み条件："{trace}"' in actual_trace → ('要求ID：未記録\n相関ID：00000000-0000-4000-a000-000000000372\n' in '障害分類：外部依存\n要求ID：未記録\n相関ID：00000000-0000-4000-a000-000000000372\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。記録された相関IDから調査してくださ...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000' and '絞り込み条件："00000000-0000-4000-a000-000000000372"' in '障害分類：外部依存\n要求ID：未記録\n相関ID：00000000-0000-400
L1482 "700000〜1300000" in actual_trace and foreign not in actual_trace → ('700000〜1300000' in '障害分類：外部依存\n要求ID：未記録\n相関ID：00000000-0000-4000-a000-000000000372\n障害ログ件数：1（今回の購読配信内・重複行を除く）\n要求ID未記録。記録された相関IDから調査してくださ...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1300000' and '00000000-00...000000000376' not in '障害分類：外部依存\n...nd$3D1300000'
L1484 (
        f"要求ID：{runtime}\n相関ID：未記録\n" in actual_runtime and f'絞り込み条件："{runtime}"' in actual_runtime
    ) → ('要求ID：00000000-0000-4000-a000-000000000373\n相関ID：未記録\n' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-000000000373\n相関ID：未記録\n障害ログ件数：1（今回の購読配信内・重複行を除く）\nログ内の絞り込み条件："00000000-0000-40...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D1700000$26end$3D2300000' and '絞り込み条件："00000000-0000-4000-a000-000000000373"' in '障害分類：処理\n要求ID：00000000-0000-4000-a000-00000
L1488 f"要求ID：{combined}\n相関ID：{combined}\n" in resumed → '要求ID：00000000-0000-4000-a000-000000000374\n相関ID：00000000-0000-4000-a000-000000000374\n' in '障害分類：処理、外部依存\n要求ID：00000000-0000-4000-a000-000000000374\n相関ID：00000000-0000-4000-a000-000000000374\n障害ログ件数：2（今回の購読配信内...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D3700000$26end$3D4800000'
L1489 "障害ログ件数：2" in resumed and "3700000〜4800000" in resumed → ('障害ログ件数：2' in '障害分類：処理、外部依存\n要求ID：00000000-0000-4000-a000-000000000374\n相関ID：00000000-0000-4000-a000-000000000374\n障害ログ件数：2（今回の購読配信内...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D3700000$26end$3D4800000' and '3700000〜4800000' in '障害分類：処理、外部依存\n要求ID：00000000-0000-4000-a000-000000000374\n相関ID：00000000-0000-4000-a000-000000000374\n障害ログ件数：2（今回の購読配信内.
L1491 f"要求ID：{outer}\n相関ID：{outer}\n" in confirmed_outer → '要求ID：00000000-0000-4000-a000-000000000375\n相関ID：00000000-0000-4000-a000-000000000375\n' in '障害分類：外部依存\n要求ID：00000000-0000-4000-a000-000000000375\n相関ID：00000000-0000-4000-a000-000000000375\n障害ログ件数：1（今回の購読配信内・重複...-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D4700000$26end$3D5300000'
L1492 all(
        secret not in item and "e" * 24 not in item and len(item.encode()) <= NOTICE_MAX_BYTES
        for item in observed.values()
    ) → True
L1496 send(list(reversed(rows))) == observed → {'79ecf00b56e...2300000', ...} == {'804d618c2ed...4800000', ...}
L1500 send(rows) == observed → {'804d618c2ed...4800000', ...} == {'804d618c2ed...4800000', ...}
L1506 len(WRITER_FLOW) == 10 and len(original) == 9 and sum(map(len, original.values())) == 10 → (10 == 10 and 9 == 9 and 10 == 10)
L1516 before_source != after_source → '"""非同期処理と移行。\n\n入出力：キューのイベントまたは移行要求を受け取り、処理結果を返す。\n副作用：処理済みの送信待ちレコードを削除し、移行時にはデータベースを初期化する。\n"""\n\nimport os\n\nfrom...cute("GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app")\n    return {"migrated": True}\n' != '"""非同期処理と移行。\n\n入出力：キューのイベントまたは移行要求を受け取り、処理結果を返す。\n副作用：処理済みの送信待ちレコードを削除し、移行時にはデータベースを初期化する。\n"""\n\nimport os\n\nfrom...cute("GRANT SELECT, INSERT, UPDATE,
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1521 writer_sites(source) == original → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1516 before_source != after_source → '"""文書ポータルAPI。\n\n入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。\n副作用：更新系の操作は文書・承認状態・監査履歴を保存する。\n"""\n\nfrom fastapi import Fa...t, context, 500)\n            raise\n        api_result(event, context, result["statusCode"])\n        return result\n' != '"""文書ポータルAPI。\n\n入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。\n副作用：更新系の操作は文書・承認状態・監査履歴を保存する。\n"""\n\nfrom fastapi import Fa...t, context, 500)\n            raise
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1521 writer_sites(source) == original → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1516 before_source != after_source → '"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""\n\nimport base64\nimport gzip\nimport hashlib\nimport json\nimport os\nimpor...IDを推定しない。旧グループ化のキーだけを保持する。\n    return category, str(req) if req else None, str(req) if req else None, [safe], False\n' != '"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""\n\nimport base64\nimport gzip\nimport hashlib\nimport json\nimport os\nimpor...IDを推定しない。旧グループ化のキーだけを保持する。\n    ret
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1521 writer_sites(source) == original → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1516 before_source != after_source → '"""API・公開・索引で共有する、業務データを含まないログ項目と相関ID。"""\n\nimport hashlib\nimport json\nimport logging\nfrom contextlib import cont...tLogger(__name__).log(logging.ERROR if status >= 500 else logging.INFO, record.model_dump_json())\n    return record\n' != '"""API・公開・索引で共有する、業務データを含まないログ項目と相関ID。"""\n\nimport hashlib\nimport json\nimport logging\nfrom contextlib import cont... }\n        )\n    )\n    logging.g
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/event_log.py:132 型付きEvent以外のLambda直接ログ出力
L1521 writer_sites(source) == original → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
L1524 writer_sites(source).keys() == original.keys() → dict_keys([('..., '200', '')]) == dict_keys([('..., '200', '')])
```

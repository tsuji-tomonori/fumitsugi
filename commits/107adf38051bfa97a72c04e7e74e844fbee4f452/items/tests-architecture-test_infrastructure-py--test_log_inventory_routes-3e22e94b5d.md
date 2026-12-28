# APIの全操作と配備先のログ経路を照合し、通知漏れ・再帰と配備設定の転載を防ぐ。

検査項目 `tests/architecture/test_infrastructure.py::test_log_inventory_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L350 set(api) == expected and len(api) >= 50 → ({'GET /api/ac...catalog', ...} == {'GET /api/ac...catalog', ...}
L351 set(api.values()) == {backend} → {'ApiHandler5E7490E8'} == {'ApiHandler5E7490E8'}
L352 routes == {
        "ANY /api/{proxy+}": backend,
        "POST /login/session": browser,
        "DELETE /login/session": browser,
    } → {'ANY /api/{p...sion5D438D5E'} == {'ANY /api/{p...sion5D438D5E'}
L357 operation_functions({"paths": {"/login/session": {"post": {}}}}, routes) == {
        "POST /login/session": browser
    } → {'POST /login...sion5D438D5E'} == {'POST /login...sion5D438D5E'}
L364 all(f"| `{key}` | `{backend}` |" in report for key in expected) → True
L365 all(f"| `{name}` | `{props['Handler']}` |" in report for name, props in functions.items()) → True
L366 (
        f"| `{reporter}` | `packages.backend.src.operations.notify` | 明示なし | 業務イベントなし | 対象外 |"
        in report
    ) → '| `ErrorReporterB18E7FA2` | `packages.backend.src.operations.notify` | 明示なし | 業務イベントなし | 対象外 |' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Operations993AC38D...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L370 f"| `{backend}` | `packages.backend.src.api.handler` | JSON | `api`、`publication` | 対象 |" in report → '| `ApiHandler5E7490E8` | `packages.backend.src.api.handler` | JSON | `api`、`publication` | 対象 |' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Operations993AC38D...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L371 "| `POST /login/session` | `" + browser + "` |" in report → (('| `POST /login/session` | `' + 'BrowserSession5D438D5E') + '` |') in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Operations993AC38D...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L372 all(term in report for term in ('$.level = "ERROR"', '$.record.status = "timeout"', "実環境")) → True
L376 file.read_text(encoding="utf-8") == report and "INTERNAL-TEST-ONLY" not in report → ('# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIのログ経路が不明または重複しています。GET /orphan
期待した例外 ValueError → APIのログ経路が不明または重複しています。GET /api/access-requests
期待した例外 ValueError → APIの統合先を解決できません。ANY /api/{proxy+}
期待した例外 ValueError → APIの関数が業務ログの通知対象から外れています。
期待した例外 ValueError → 業務ログの形式はJSONである必要があります。
期待した例外 ValueError → 障害通知の配送関数を通知元に含められません。
期待した例外 ValueError → 業務イベントの掲載先がありません。index
L407 file.read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L438 subscription["DestinationArn"] == {"Fn::GetAtt": [reporter, "Arn"]} → {'Fn::GetAtt'...7FA2', 'Arn']} == {'Fn::GetAtt'...7FA2', 'Arn']}
期待した例外 ClientError → An error occurred (ThrottlingException) when calling the StartExecution operation: Unknown
L457 delivery_client.start_execution.call_count == 1 → 1 == 1
L458 route_error(reporter_group, "00000000-0000-4000-a000-000000000002") == 0 → 0 == 0
L459 delivery_client.start_execution.call_count == 1 → 1 == 1
```

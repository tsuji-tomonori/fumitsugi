# 合成の本文保護・キュー再受信の実測が欠けたり旧版関数を指したりした場合を拒否し、本番G6を代用しない。

検査項目 `tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1023 api_version != worker_version → {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A60ab5f05cd518eb5add1e9bc8f1a848022', 'Version']} != {'Fn::GetAtt': ['IndexHandlerCurrentVersion16C6AA353d7a7a8206b814867b7b502143fe1a4a', 'Version']}
L1024 all(
        resources[value["Fn::GetAtt"][0]]["Properties"]["FunctionName"] == {"Ref": config[kind]}
        for value, kind in ((api_version, "backend"), (worker_version, "worker"))
    ) → True
期待した例外 ValueError → 合成構成の不一致: 現行関数版を参照しないalias（旧版pinを含む）
期待した例外 ValueError → 合成構成の不一致: 現行関数版を参照しないalias（旧版pinを含む）
期待した例外 ValueError → 合成構成の不一致: 現行関数版を参照しないalias（旧版pinを含む）
期待した例外 ValueError → 合成構成の不一致: 現行関数版を参照しないalias（旧版pinを含む）
期待した例外 ValueError → 合成構成の不一致: 現行関数版を参照しないalias（旧版pinを含む）
期待した例外 ValueError → 合成構成の不一致: 本文バケットの非公開
L1056 receipt["conditions"] == ["OPS-064", "QA-146", "QA-206"] → ['OPS-064', '...46', 'QA-206'] == ['OPS-064', '...46', 'QA-206']
L1058 measured["queue_receive_counts"] == [1, 2] and measured["worker_failures_by_delivery"] == [1, 0, 0] → ([1, 2] == [1, 2]
L1059 measured["after_denied_worker"] == {"outbox": 1, "notice": 0, "index": 0} → {'outbox': 1,...0, 'index': 0} == {'outbox': 1,...0, 'index': 0}
L1060 measured["after_worker"] == {"outbox": 0, "notice": 1, "index": 1} → {'outbox': 0,...1, 'index': 1} == {'outbox': 0,...1, 'index': 1}
L1061 measured["bucket_versioning"] == "Enabled" and all(measured["public_access_block"].values()) → ('Enabled' == 'Enabled'
L1062 measured["http_methods"] == {"GET": 21, "POST": 17} → {'GET': 21, 'POST': 17} == {'GET': 21, 'POST': 17}
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
L1074 verify(receipt, local, source, 1) == receipt → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
L1075 receipt["scope"] == "synthetic only; production G6 not evaluated" → 'synthetic on...not evaluated' == 'synthetic on...not evaluated'
L1076 "Aurora DSQL" in receipt["not_executed"] and "IAM・Secrets Manager" in receipt["not_executed"] → ('Aurora DSQL' in {'CloudFront・API Gateway・Cognito': '構成参照とHTTPイベントで代替。実配信、JWT署名、ネットワークは未実行', 'Aurora DSQL': 'sqliteの独立DBで代替。DSQLの並行性・認証...Sの可視性・再受信・隔離移送と直接ハンドラー実行。実関数の起動・配信・再配信・隔離移送は未実行', 'IAM・Secrets Manager': 'ロールの必要な構成権限と合成秘密値を照合。AWSの実効権限・秘密解決は未実行', ...} and 'IAM・Secrets Manager' in {'CloudFront・API Gateway・Cognito': '構成参照とHTTPイベントで代替。実配信、JWT署名、ネットワークは未実行', 'Aurora DSQL': 'sqliteの独立DBで代替。DSQLの
L1081 "node tests/e2e/deployed.cjs" in smoke["run"] and "packages.tools.ci.lifecycle" in smoke["run"] → ('node tests/e2e/deployed.cjs' in 'mkdir -p "$DIAGNOSTICS"\nportal=$(jq -er .Fumitsugi.PortalUrl "$RUNNER_TEMP/outputs.json")\nnode tests/e2e/deployed.c...ups --locked python -m packages.tools.ci.lifecycle "$RUNNER_TEMP/outputs.json" "$RUNNER_TEMP/aliases/lifecycle.json"\n' and 'packages.tools.ci.lifecycle' in 'mkdir -p "$DIAGNOSTICS"\nportal=$(jq -er .Fumitsugi.PortalUrl "$RUNNER_TEMP/outputs.jso
L1082 gate["name"] == "G6 配備・本番確認・証跡" and "deploy" in gate["needs"] → ('G6 \u914d\u5...b\u8a3c\u8de1' == 'G6 \u914d\u5...b\u8a3c\u8de1'
L1084 'test "$LIFECYCLE_SHA" = "$GITHUB_SHA"' in gate_script → 'test "$LIFECYCLE_SHA" = "$GITHUB_SHA"' in '\n\n\njq -e \'all(.[]; .result == "success")\' <<< "$RESULTS"\ntest "$DEPLOYED" = true\ntest "$DEPLOYED_SHA" = "$GITH...> "$GITHUB_STEP_SUMMARY"\necho "統合版 $GITHUB_SHA の配備、公開・閲覧承認・失効までの本番E2E、evidence履歴を確認しました。" >> "$GITHUB_STEP_SUMMARY"\n'
L1085 'test "$DEPLOYED_SHA" = "$GITHUB_SHA"' in gate_script → 'test "$DEPLOYED_SHA" = "$GITHUB_SHA"' in '\n\n\njq -e \'all(.[]; .result == "success")\' <<< "$RESULTS"\ntest "$DEPLOYED" = true\ntest "$DEPLOYED_SHA" = "$GITH...> "$GITHUB_STEP_SUMMARY"\necho "統合版 $GITHUB_SHA の配備、公開・閲覧承認・失効までの本番E2E、evidence履歴を確認しました。" >> "$GITHUB_STEP_SUMMARY"\n'
```

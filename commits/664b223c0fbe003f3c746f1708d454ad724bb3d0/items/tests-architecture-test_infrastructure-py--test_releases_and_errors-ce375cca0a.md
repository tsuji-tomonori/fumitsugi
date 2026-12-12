# API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。

検査項目 `tests/architecture/test_infrastructure.py::test_releases_and_errors`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L167 len(aliases) == len(versions) == 3 → 3 == 3
L168 all(value["DeletionPolicy"] == "Retain" for value in versions.values()) → True
L169 all(item["Properties"]["Name"] == "live" for item in aliases.values()) → True
L171 mapping["Properties"]["FunctionName"]["Ref"] in aliases → 'WorkerLive5169039E' in {'EncoderLiveCFF13274': {'Type': 'AWS::Lambda::Alias', 'Properties': {'FunctionName': {'Ref': 'JapaneseEncoder65A25017...': {'Fn::GetAtt': ['IndexHandlerCurrentVersion16C6AA35b91e22181ac99feabacb7921b71eed36', 'Version']}, 'Name': 'live'}}}
L173 any(item["Properties"]["IntegrationUri"].get("Ref") in aliases for item in integrations) → True
L178 any(f["Handler"] == "packages.backend.src.directory.provision" for f in business) → True
L179 len(business) == 6 and all(f["LoggingConfig"]["LogFormat"] == "JSON" for f in business) → (6 == 6 and True)
L180 template.find_resources("AWS::SNS::Topic") → {'Failures8A3E1A2F': {'Type': 'AWS::SNS::Topic', 'Properties': {'Tags': [{'Key': 'Application', 'Value': 'Fumitsugi'}]}}}
L181 not any(f["Handler"].endswith(".notify") for f in business) → not False
```

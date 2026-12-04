# API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。

検査項目 `tests/architecture/test_infrastructure.py::test_releases_and_errors`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L110 len(aliases) == len(versions) == 3 → 3 == 3
L111 all(value["DeletionPolicy"] == "Retain" for value in versions.values()) → True
L112 all(item["Properties"]["Name"] == "live" for item in aliases.values()) → True
L114 mapping["Properties"]["FunctionName"]["Ref"] in aliases → 'WorkerLive5169039E' in {'EncoderLiveCFF13274': {'Type': 'AWS::Lambda::Alias', 'Properties': {'FunctionName': {'Ref': 'JapaneseEncoder65A25017...': {'Fn::GetAtt': ['IndexHandlerCurrentVersion16C6AA350200b4ec39c2e56fc3f133d973eff45e', 'Version']}, 'Name': 'live'}}}
L116 any(item["Properties"]["IntegrationUri"].get("Ref") in aliases for item in integrations) → True
L121 any(f["Handler"] == "packages.backend.src.directory.provision" for f in business) → True
L122 len(business) == 6 and all(f["LoggingConfig"]["LogFormat"] == "JSON" for f in business) → (6 == 6 and True)
L123 template.find_resources("AWS::SNS::Topic") → {'Failures8A3E1A2F': {'Type': 'AWS::SNS::Topic', 'Properties': {'Tags': [{'Key': 'Application', 'Value': 'Fumitsugi'}]}}}
L124 not any(f["Handler"].endswith(".notify") for f in business) → not False
```

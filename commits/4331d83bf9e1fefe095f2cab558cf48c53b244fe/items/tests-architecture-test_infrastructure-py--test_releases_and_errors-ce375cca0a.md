# API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。

検査項目 `tests/architecture/test_infrastructure.py::test_releases_and_errors`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L223 len(aliases) == len(versions) == 3 → 3 == 3
L224 all(value["DeletionPolicy"] == "Retain" for value in versions.values()) → True
L225 all(item["Properties"]["Name"] == "live" for item in aliases.values()) → True
L227 mapping["Properties"]["FunctionName"]["Ref"] in aliases → 'WorkerLive5169039E' in {'EncoderLiveCFF13274': {'Type': 'AWS::Lambda::Alias', 'Properties': {'FunctionName': {'Ref': 'JapaneseEncoder65A25017...acbb300e351b057fa', 'Version']}, 'Name': 'live'}, 'Metadata': {'FumitsugiConstruct': 'Fumitsugi/WorkerLive/Resource'}}}
L229 any(item["Properties"]["IntegrationUri"].get("Ref") in aliases for item in integrations) → True
L234 any(f["Handler"] == "packages.backend.src.directory.provision" for f in business) → True
L235 len(business) == 6 and all(f["LoggingConfig"]["LogFormat"] == "JSON" for f in business) → (6 == 6 and True)
L236 template.find_resources("AWS::SNS::Topic") → {'Failures8A3E1A2F': {'Type': 'AWS::SNS::Topic', 'Properties': {'Tags': [{'Key': 'Application', 'Value': 'Fumitsugi'}]}, 'Metadata': {'FumitsugiConstruct': 'Fumitsugi/Failures/Resource'}}}
L237 not any(f["Handler"].endswith(".notify") for f in business) → not False
```

# 索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

検査項目 `tests/architecture/test_infrastructure.py::test_individual_rollback`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['JapaneseEncoderCurrentVersion13C6196F872b3952042648dba63247511a3ef501', 'Version']}
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A60511fdc44236b854d30b1e594716d7c33', 'Version']}
L52 version == "3" → '3' == '3'
L55 len(aliases) == 3 → 3 == 3
```

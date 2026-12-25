# 索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

検査項目 `tests/architecture/test_infrastructure.py::test_individual_rollback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L156 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['JapaneseEncoderCurrentVersion13C6196F6c40b392542f5d0d3f8a80d66914e751', 'Version']}
L156 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A606a7e6c2dfd62e8c60115c5193aa12d12', 'Version']}
L154 version == "3" → '3' == '3'
L157 len(aliases) == 3 → 3 == 3
```

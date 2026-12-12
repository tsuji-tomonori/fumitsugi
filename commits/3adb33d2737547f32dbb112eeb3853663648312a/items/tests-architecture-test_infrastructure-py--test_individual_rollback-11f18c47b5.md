# 索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

検査項目 `tests/architecture/test_infrastructure.py::test_individual_rollback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['JapaneseEncoderCurrentVersion13C6196F4fb1c272a404536354be2ad5d23dd4f5', 'Version']}
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A60e9399dacd156aef71f68e944ee5b424d', 'Version']}
L52 version == "3" → '3' == '3'
L55 len(aliases) == 3 → 3 == 3
```

# 索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

検査項目 `tests/architecture/test_infrastructure.py::test_individual_rollback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L100 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['JapaneseEncoderCurrentVersion13C6196F26fdc4ca087fd3363515b92660402869', 'Version']}
L100 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A600f73897eb1913f6d2f1811038f092cb8', 'Version']}
L98 version == "3" → '3' == '3'
L101 len(aliases) == 3 → 3 == 3
```

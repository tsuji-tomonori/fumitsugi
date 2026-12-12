# 索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

検査項目 `tests/architecture/test_infrastructure.py::test_individual_rollback`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['JapaneseEncoderCurrentVersion13C6196Fa01c792d9322e0f367c968503e887c43', 'Version']}
L54 "Fn::GetAtt" in version → 'Fn::GetAtt' in {'Fn::GetAtt': ['ApiHandlerCurrentVersion5C7F0A602807522a461eb5c633cef00b92ab2855', 'Version']}
L52 version == "3" → '3' == '3'
L55 len(aliases) == 3 → 3 == 3
```

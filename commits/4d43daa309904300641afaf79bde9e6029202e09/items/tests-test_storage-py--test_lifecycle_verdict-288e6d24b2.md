# 本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。

検査項目 `tests/test_storage.py::test_lifecycle_verdict`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L195 verify({"sha": sha, "checks": checks}, sha) == sha → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
```

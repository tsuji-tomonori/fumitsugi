# 本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。

検査項目 `tests/test_storage.py::test_lifecycle_verdict`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L842 verify({"sha": sha, "checks": checks}, sha) == sha → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
```

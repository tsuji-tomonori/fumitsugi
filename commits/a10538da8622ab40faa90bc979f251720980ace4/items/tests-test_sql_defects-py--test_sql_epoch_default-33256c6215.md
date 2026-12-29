# 旧文書の閲覧世代だけを既存の読み取り規則の初期値で補う。

検査項目 `tests/test_sql_defects.py::test_sql_epoch_default`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L175 json.loads(after["rows"][0][3]).get("access_epoch") == 0 → 0 == 0
```

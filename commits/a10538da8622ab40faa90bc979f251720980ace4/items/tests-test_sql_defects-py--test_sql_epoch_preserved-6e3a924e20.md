# 移行担当者は既存の閲覧世代と文書以外の行を一切書き換えない。

検査項目 `tests/test_sql_defects.py::test_sql_epoch_preserved`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L183 after["rows"][1:] == before["rows"][1:] → [['doc', 'b',...: "person"}']] == [['doc', 'b',...: "person"}']]
```

# 保存者は内容更新と同時に対象行の物理版だけを一つ進める。

検査項目 `tests/test_sql_defects.py::test_sql_next_version`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L120 [row[2] for row in after["rows"]] == [before["rows"][0][2] + 1, 8, 2] → [4, 8, 2] == [4, 8, 2]
```

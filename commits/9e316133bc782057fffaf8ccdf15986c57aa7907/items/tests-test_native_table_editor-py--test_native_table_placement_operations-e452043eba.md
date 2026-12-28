# 表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。

検査項目 `tests/test_native_table_editor.py::test_native_table_placement_operations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L66 saved["placements"] == [{"section": 1, "table": table["id"]}] → [{'section': ...8828ccf2c4e'}] == [{'section': ...8828ccf2c4e'}]
L69 saved["placements"][0]["section"] == 2 → 2 == 2
L72 duplicate["id"] != table["id"] → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/34c26325a5084b8fa2829062d6d31406' != 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/a2401cd5925e4d3ea2caf8828ccf2c4e'
L74 duplicated_book["tables"][0]["sheets"][0]["rows"][0]["id"] == "r1" → 'r1' == 'r1'
L76 marker(duplicate["id"]) not in removed and marker(table["id"]) in removed → ('<!--表計算:aaa...2d6d31406-->' not in '## 一\n\n本文\...ccf2c4e-->\n'
L77 remaining["tables"] == [table] → [{'id': 'aaaa...c2'}], ...}]}] == [{'id': 'aaaa...c2'}], ...}]}]
```

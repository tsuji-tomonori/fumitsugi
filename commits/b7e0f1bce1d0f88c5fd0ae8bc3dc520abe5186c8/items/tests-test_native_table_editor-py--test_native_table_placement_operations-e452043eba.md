# 表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。

検査項目 `tests/test_native_table_editor.py::test_native_table_placement_operations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L66 saved["placements"] == [{"section": 1, "table": table["id"]}] → [{'section': ...a1fb40bcba1'}] == [{'section': ...a1fb40bcba1'}]
L69 saved["placements"][0]["section"] == 2 → 2 == 2
L72 duplicate["id"] != table["id"] → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/ab72ab0934d14a02b4caf4dc0be5d944' != 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/fbaad2c2022e47e4bc416a1fb40bcba1'
L74 duplicated_book["tables"][0]["sheets"][0]["rows"][0]["id"] == "r1" → 'r1' == 'r1'
L76 marker(duplicate["id"]) not in removed and marker(table["id"]) in removed → ('<!--表計算:aaa...c0be5d944-->' not in '## 一\n\n本文\...40bcba1-->\n'
L77 remaining["tables"] == [table] → [{'id': 'aaaa...c2'}], ...}]}] == [{'id': 'aaaa...c2'}], ...}]}]
```

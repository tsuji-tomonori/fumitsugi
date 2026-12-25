# 表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。

検査項目 `tests/test_native_table_editor.py::test_native_table_placement_operations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L58 saved["placements"] == [{"section": 1, "table": table["id"]}] → [{'section': ...132a4e74230'}] == [{'section': ...132a4e74230'}]
L61 saved["placements"][0]["section"] == 2 → 2 == 2
L64 duplicate["id"] != table["id"] → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/86cd738bffce424b8f1bac5234959f2a' != 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/713db3bfdcb14640887fb132a4e74230'
L66 duplicated_book["tables"][0]["sheets"][0]["rows"][0]["id"] == "r1" → 'r1' == 'r1'
L68 marker(duplicate["id"]) not in removed and marker(table["id"]) in removed → ('<!--表計算:aaa...234959f2a-->' not in '## 一\n\n本文\...4e74230-->\n'
L69 remaining["tables"] == [table] → [{'id': 'aaaa...c2'}], ...}]}] == [{'id': 'aaaa...c2'}], ...}]}]
```

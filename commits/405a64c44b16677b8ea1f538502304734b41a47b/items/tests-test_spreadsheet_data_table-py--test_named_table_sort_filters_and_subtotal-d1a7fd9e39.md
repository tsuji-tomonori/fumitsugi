# 型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。

検査項目 `tests/test_spreadsheet_data_table.py::test_named_table_sort_filters_and_subtotal`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L54 g.cell(5, 3)["result"]["value"] == 6500 → 6500 == 6500
L57 filtered_rows(g.sheet) == {2} → {2} == {2}
L58 stats(g.sheet, table(g.sheet, identifier)) == (2, 3) → (2, 3) == (2, 3)
L59 g.cell(5, 3)["result"]["value"] == 6500 → 6500 == 6500
L60 g.cell(5, 4)["result"]["value"] == 3500 → 3500 == 3500
L61 g.cell(5, 5)["result"]["value"] == 3500 → 3500 == 3500
L64 g.active == (3, 0) → (3, 0) == (3, 0)
L67 g.cell(5, 4)["result"]["value"] == 3500 → 3500 == 3500
L68 g.cell(5, 5)["result"]["value"] == 2500 → 2500 == 2500
L70 g.cell(5, 5)["result"]["value"] == 3500 → 3500 == 3500
L72 stats(g.sheet, table(g.sheet, identifier)) == (1, 3) → (1, 3) == (1, 3)
L73 g.cell(5, 4)["result"]["value"] == 2500 → 2500 == 2500
L75 g.cell(5, 4)["result"]["value"] == 3500 → 3500 == 3500
L77 g.cell(5, 4)["result"]["value"] == 6500 → 6500 == 6500
L85 [row["id"] for row in g.sheet["rows"]][1:4] == [ids[1], ids[3], ids[2]] → ['r2', 'r4', 'r3'] == ['r2', 'r4', 'r3']
L87 [g.cell(i, c)["input"] for c in range(4)] == details[g.sheet["rows"][i]["id"]] → [{'kind': 'te...value': 1000}] == [{'kind': 'te...value': 1000}]
L88 g.cell(i, 4)["formula"] == f"=D{i + 1}*1" → '=D2*1' == '=D2*1'
L87 [g.cell(i, c)["input"] for c in range(4)] == details[g.sheet["rows"][i]["id"]] → [{'kind': 'te...value': 2500}] == [{'kind': 'te...value': 2500}]
L88 g.cell(i, 4)["formula"] == f"=D{i + 1}*1" → '=D3*1' == '=D3*1'
L87 [g.cell(i, c)["input"] for c in range(4)] == details[g.sheet["rows"][i]["id"]] → [{'kind': 'te...value': 3000}] == [{'kind': 'te...value': 3000}]
L88 g.cell(i, 4)["formula"] == f"=D{i + 1}*1" → '=D4*1' == '=D4*1'
L89 g.cell(5, 3)["result"]["value"] == 6500 → 6500 == 6500
L90 g.cell(5, 3)["formula"] == "=SUM(E2:E4)" → '=SUM(E2:E4)' == '=SUM(E2:E4)'
L91 equivalent(g.sheet) → True
L99 [g.cell(i, 1)["input"]["value"] for i in (1, 2, 3)] == ["B", "A", "C"] → ['B', 'A', 'C'] == ['B', 'A', 'C']
L103 [r["id"] for r in same["rows"]] == [r["id"] for r in g.sheet["rows"]] → ['r1', 'r4', ...5', 'r6', ...] == ['r1', 'r4', ...5', 'r6', ...]
L104 [label for _, label in column_labels(g.sheet, table(g.sheet, identifier))] == [
        "A 部署",
        "B 商品",
        "C 日付",
        "D 単価",
        "E 金額",
    ] → ['A 部署', 'B 商...D 単価', 'E 金額'] == ['A 部署', 'B 商...D 単価', 'E 金額']
L111 len(value_choices(g.sheet, table(g.sheet, identifier), g.sheet["columns"][0]["id"])) == 2 → 2 == 2
```

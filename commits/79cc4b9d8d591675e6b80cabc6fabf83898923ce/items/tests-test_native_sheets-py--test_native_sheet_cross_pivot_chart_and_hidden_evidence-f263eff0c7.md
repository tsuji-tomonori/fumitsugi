# グラフ・索引の実元と非表示元の索引拒否を確認する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L251 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L280 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
L321 refs and all(r["source_sheet"] == source and r["source_sheet_name"] == "明細 1" for r in refs) → ([{'kind': 'pivot', 'table': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/bea6e303303d45d1922ba6ff35c9e233', 'sheet': 's9a95e45c45...aaaaaaaaaaaaaaaaa/bea6e303303d45d1922ba6ff35c9e233', 'sheet': 's9a95e45c45464c68bdcd4cab2331fb1f', 'range': None, ...}] and True)
L328 not any(q["native"]["kind"] in {"pivot", "chart"} or q["native"]["sheet"] == source for q in hidden) → not False
L329 "明細 1" not in json.dumps(hidden, ensure_ascii=False) → '明細 1' not in '[{"section"...et": null}}]'
```

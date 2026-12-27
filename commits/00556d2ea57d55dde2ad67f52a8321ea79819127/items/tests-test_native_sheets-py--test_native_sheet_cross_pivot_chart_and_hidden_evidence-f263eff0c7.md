# グラフ・索引の実元と非表示元の索引拒否を確認する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L286 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L315 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
L356 refs and all(r["source_sheet"] == source and r["source_sheet_name"] == "明細 1" for r in refs) → ([{'kind': 'pivot', 'table': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/3c5e32f6c1f744e1ac3a7fc5b5380152', 'sheet': 's83660aa2c9...aaaaaaaaaaaaaaaaa/3c5e32f6c1f744e1ac3a7fc5b5380152', 'sheet': 's83660aa2c98943a9b2ee515cf8960909', 'range': None, ...}] and True)
期待した例外 ValueError → 集計元のシートは参照するピボットを変更してから削除してください。
L363 not any(q["native"]["kind"] in {"pivot", "chart"} or q["native"]["sheet"] == source for q in hidden) → not False
L364 "明細 1" not in json.dumps(hidden, ensure_ascii=False) → '明細 1' not in '[{"section"...et": null}}]'
```

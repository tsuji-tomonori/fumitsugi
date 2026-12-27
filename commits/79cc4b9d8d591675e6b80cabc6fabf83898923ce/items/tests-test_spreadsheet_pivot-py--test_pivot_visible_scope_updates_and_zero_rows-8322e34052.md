# 表示行だけの集計と該当なし、明細追記後の再集計を確認する。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_visible_scope_updates_and_zero_rows`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L65 p.observations(g.sheet)[0][cfg["id"]]["matrix"][-1][1]["value"] == 3500 → 3500 == 3500
L67 p.observations(g.sheet)[0][cfg["id"]]["matrix"][-1][1]["value"] == 6500 → 6500 == 6500
L68 old["cells"] != g.sheet["cells"]  # SUBTOTALの再計算のみ → [{'row': 'r1', 'column': 'c1', 'input': {'kind': 'text', 'value': '部署'}}, {'row': 'r1', 'column': 'c2', 'input': {'kin...input': {'kind': 'text', 'value': '金額'}}, {'row': 'r2', 'column': 'c1', 'input': {'kind': 'text', 'value': '営業'}}, ...] != [{'row': 'r1', 'column': 'c1', 'input': {'kind': 'text', 'value': '部署'}}, {'row': 'r1', 'column': 'c2', 'input': {'kin...input': {'kind': 'text', 'value': '
L72 result["included"] == [] → [] == []
L73 p.text(result["matrix"][0][1]) == "該当なし" → '\u8a72\u5f53\u306a\u3057' == '\u8a72\u5f53\u306a\u3057'
L81 p.observations(g.sheet)[0][cfg["id"]]["matrix"][0][1]["value"] == 4000 → 4000 == 4000
L82 cols[4] == g.sheet["columns"][4]["id"] → 'c5' == 'c5'
```

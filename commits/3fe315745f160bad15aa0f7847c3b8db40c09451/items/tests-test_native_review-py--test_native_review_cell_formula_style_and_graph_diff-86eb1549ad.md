# 同額の式だけの変更、セルの罫線、版配置、ピボット設定とグラフ系列変化を列挙する。

検査項目 `tests/test_native_review.py::test_native_review_cell_formula_style_and_graph_diff`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L23 {"セル", "行", "ピボット結果", "グラフ系列", "グラフ設定", "本文のグラフ配置"} <= categories → {'グラフ系列', 'グラフ設定', 'セル', 'ピボット結果', '本文のグラフ配置', '行'} <= {'グラフ系列', 'グラフ設定', 'セル', 'ピボット結果', '本文のグラフ配置', '行'}
L24 any(
        c["kind"] == "セル"
        and c["target"].endswith("B2")
        and c["before"]["formula"] == "=A2*1000"
        and c["after"]["formula"] == "=A2*500+A2*500"
        for c in changes
    ) → True
L31 compare(before, copy.deepcopy(before)) == [] → [] == []
L32 compare(None, before) → [{'kind': '表', 'target': '旅費明細', 'before': None, 'after': {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/one', 'name': '旅費明細...re': None, 'after': {'error': None, 'items': [{'label': '数値 2.0', 'x': None, 'values': [2000]}], 'warnings': []}}, ...]
L33 compare(before, None) → [{'kind': '表', 'target': '旅費明細', 'before': {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/one', 'name': '旅費明細', 'sheets': [{...re': {'error': None, 'items': [{'label': '数値 2.0', 'x': None, 'values': [2000]}], 'warnings': []}, 'after': None}, ...]
L36 any(c["kind"] == "シート" for c in compare(before, removed)) → True
```

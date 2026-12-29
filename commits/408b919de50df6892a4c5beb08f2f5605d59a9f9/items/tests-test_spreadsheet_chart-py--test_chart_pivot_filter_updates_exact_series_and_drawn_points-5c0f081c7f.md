# 部署別の棒は3,500円・3,000円から4,000円・3,000円に更新される。部署名をそのまま表示し、保存済みの系列も開ける。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L67 [r["values"] for r in first["items"]] == [[3500], [3000]] → [[3500], [3000]] == [[3500], [3000]]
L74 (field, "A / 合計 E 金額") in charts.fields(by_product, conf) → ('p:text:A / 合計 E 金額', 'A / 合計 E 金額') in [('p:label', '行項目'), ('p:text:A / 合計 E 金額', 'A / 合計 E 金額'), ('p:text:A / 件数 E 金額', 'A / 件数 E 金額'), ('p:text:A / 平均 E 金額', 'A / 平均 E 金額'), ('p:text:B / 合計 E 金額', 'B / 合計 E 金額'), ('p:text:B / 件数 E 金額', 'B / 件数 E 金額'), ...]
L76 charts.compute(by_product, by_a)["items"][0]["values"] == [1000] → [1000] == [1000]
L77 [label for tag, _, label in first["geometry"]["shapes"] if tag == "rect"] == [
        "部署別合計 / 営業: 3500 円",
        "部署別合計 / 総務: 3000 円",
    ] → ['部署別合計 / 営業:.../ 総務: 3000 円'] == ['部署別合計 / 営業:.../ 総務: 3000 円']
L85 [r["values"] for r in second["items"]] == [[4000], [3000]] → [[4000], [3000]] == [[4000], [3000]]
L86 first["geometry"] != second["geometry"] → {'width': 640, 'height': 360, 'shapes': [('text', {'x': '332.0', 'y': '348', 'fill': 'currentColor', 'text-anchor': 'm...d', ...}, '700'), ('text', {'x': '59', 'y': '193.0', 'fill': 'currentColor', 'text-anchor': 'end', ...}, '1400'), ...]} != {'width': 640, 'height': 360, 'shapes': [('text', {'x': '332.0', 'y': '348', 'fill': 'currentColor', 'text-anchor': 'm...d', ...}, '800'), ('text', {'x': '5
L87 [r["values"] for r in charts.observation(old, conf)["items"]] == [[3500], [3000]] → [[3500], [3000]] == [[3500], [3000]]
L90 len(charts.compute(book, conf)["items"]) == 2 → 2 == 2
L91 len(charts.compute(book, conf | {"scope": "visible"})["items"]) == 1 → 1 == 1
L94 "ありません" in charts.observation(book, conf | {"scope": "visible"})["error"] → 'ありません' in '表示できる数値データがありません。'
```

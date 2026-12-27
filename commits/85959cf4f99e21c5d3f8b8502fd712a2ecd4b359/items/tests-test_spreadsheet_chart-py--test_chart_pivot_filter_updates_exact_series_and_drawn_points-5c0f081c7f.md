# 部署の3500/3000が明細式変更後4000/3000となり、同じ版の棒・値・ラベルが一致する。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L67 [r["values"] for r in first["items"]] == [[3500], [3000]] → [[3500], [3000]] == [[3500], [3000]]
L68 [label for tag, _, label in first["geometry"]["shapes"] if tag == "rect"] == [
        "部署別合計 / text:営業: 3500 円",
        "部署別合計 / text:総務: 3000 円",
    ] → ['部署別合計 / tex...t:総務: 3000 円'] == ['部署別合計 / tex...t:総務: 3000 円']
L76 [r["values"] for r in second["items"]] == [[4000], [3000]] → [[4000], [3000]] == [[4000], [3000]]
L77 first["geometry"] != second["geometry"] → {'width': 640, 'height': 360, 'shapes': [('text', {'x': '332.0', 'y': '348', 'fill': 'currentColor', 'text-anchor': 'm...d', ...}, '700'), ('text', {'x': '59', 'y': '193.0', 'fill': 'currentColor', 'text-anchor': 'end', ...}, '1400'), ...]} != {'width': 640, 'height': 360, 'shapes': [('text', {'x': '332.0', 'y': '348', 'fill': 'currentColor', 'text-anchor': 'm...d', ...}, '800'), ('text', {'x': '5
L78 [r["values"] for r in charts.observation(old, conf)["items"]] == [[3500], [3000]] → [[3500], [3000]] == [[3500], [3000]]
L81 len(charts.compute(book, conf)["items"]) == 2 → 2 == 2
L82 len(charts.compute(book, conf | {"scope": "visible"})["items"]) == 1 → 1 == 1
L85 "ありません" in charts.observation(book, conf | {"scope": "visible"})["error"] → 'ありません' in '表示できる数値データがありません。'
```

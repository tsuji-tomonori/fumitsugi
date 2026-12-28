# 七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_seven_kinds_and_missing_not_zero`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L120 not observed["error"] → not None
L121 any(shape[0] == tag for shape in observed["geometry"]["shapes"]) → True
L122 len(observed["items"]) == 3 → 3 == 3
L130 [r["values"][0] for r in points] == [1000, None, 0] → [1000, None, 0] == [1000, None, 0]
L131 len([x for x in charts.observation(book, current)["geometry"]["shapes"] if x[0] == "circle"]) == 2 → 2 == 2
L135 "負値" in charts.observation(book, current | {"kind": "pie"})["error"] → '負値' in '円グラフには負値を使えません。'
L136 (
        charts.observation(
            book,
            current
            | {
                "kind": "stacked",
                "series": [
                    *current["series"],
                    conf["series"][0]
                    | {"field": columns[4], "name": "金額", "marker": "square", "stroke": "dash"},
                ],
            },
        )["error"]
        is None
    ) → None is None
L154 charts.compute(book, raw)["warnings"] → ['系列に文字列またはエラーがあります（欠測として表示）。']
```

# 散布図の欠測X・ゼロ円・単一円・軸外・集計失敗とマーカー形の違いを確認する。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_sparse_axis_and_invalid_pivot_output`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L234 len(result["items"]) == 1 and result["warnings"] → (1 == 1 and ['散布図のX値が数値ではありません。'])
L235 charts.observation(changed, base)["geometry"]["shapes"] → [('text', {'x': '332.0', 'y': '348', 'fill': 'currentColor', 'text-anchor': 'middle', ...}, '部署'), ('text', {'x': '15'...nd', ...}, '500'), ('text', {'x': '59', 'y': '193.0', 'fill': 'currentColor', 'text-anchor': 'end', ...}, '1000'), ...]
L236 charts.observation(changed, base | {"x_max": 1})["error"] → 'X軸範囲に収まらない値があります。'
L237 charts.observation(changed, base | {"x_min": 3000})["error"] → 'X軸範囲に収まらない値があります。'
L244 any(tag == "circle" for tag, _, _ in charts.observation(changed, direct)["geometry"]["shapes"]) → True
L248 "合計が0" in charts.observation(changed, direct)["error"] → '合計が0' in '円グラフの合計が0です。'
L249 charts.observation(changed, direct | {"kind": "bar"})["error"] is None → None is None
L250 charts.caption({"kind": "blank", "value": None}) == "空欄" → '\u7a7a\u6b04' == '\u7a7a\u6b04'
L251 charts.caption({"kind": "blank", "value": None, "empty": True}) == "該当なし" → '\u8a72\u5f53\u306a\u3057' == '\u8a72\u5f53\u306a\u3057'
L256 "集計を更新" in charts.observation(invalid, conf)["error"] → '集計を更新' in '集計を更新してください: A1 の既存セル・範囲と重なります。移動先を選択してください。'
```

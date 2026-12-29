# 集計・画像を実データから生成し、選択外や非表示参照のデータを含めない。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L172 any("集計値" in msg for msg in p["issues"]) → True
L173 p["charts"] and p["cells"][(9, 1)]["input"]["value"] == 3500 → ([{'id': 'dddddddddddddddddddddddddddddddd/chart1', 'title': '売上', 'alt': '部署別の売上', 'geometry': {'width': 640, 'height'..., ...}, '700'), ('text', {'x': '59', 'y': '193.0', 'fill': 'currentColor', 'text-anchor': 'end', ...}, '1400'), ...]}}] and 3500 == 3500)
L175 b"3500" in svg and b"3000" in svg and b"<svg" in svg and b"script" not in svg → (b'3500' in b'<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640...</rect><text x="466.0" y="62.85714285714286" fill="currentColor" text-anchor="middle" font-size="12">3000</text></svg>' and b'3000' in b'<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640...</rect><tex
L177 not without["charts"] → not []
L184 not excluded["charts"] → not []
L185 not any("集計値のみ" in m for m in excluded["issues"]) → not False
期待した例外 ValueError → 未対応のグラフ描画項目です。
期待した例外 ValueError → 非対応のグラフ属性です。
L194 b == prior → {'format_vers...137a2'}], ...} == {'format_vers...137a2'}], ...}
```

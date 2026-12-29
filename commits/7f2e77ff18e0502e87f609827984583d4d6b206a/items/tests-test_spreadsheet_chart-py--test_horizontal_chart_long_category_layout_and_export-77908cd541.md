# 長い日本語の横棒項目名を描画領域に収め、完全値・元明細・系列色を保持する。

検査項目 `tests/test_spreadsheet_chart.py::test_horizontal_chart_long_category_layout_and_export`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L279 not observed["error"] → not None
L280 [r["label"] for r in observed["items"]] == [label, "C", "B"] → ['長い日本語の品質保証部...する', 'C', 'B'] == ['長い日本語の品質保証部...する', 'C', 'B']
L281 [r["values"] for r in observed["items"]] == [[1000], [3000], [2500]] → [[1000], [3000], [2500]] == [[1000], [3000], [2500]]
L286 display.endswith("…") and label.startswith(display[:-1]) → (True and True)
L287 int(attrs["x"]) - len(display) * int(attrs["font-size"]) >= 30 → (245 - (19 * 11)) >= 30
L288 any(tag == "text" and text == "B" and "aria-label" not in attrs for tag, attrs, text in shapes) → True
L289 any(tag == "rect" and attrs["fill"] == "#bc4a1a" and label in text for tag, attrs, text in shapes) → True
L291 len(projected["charts"]) == 1 → 1 == 1
L292 label.encode() in export.csv_bytes(projected, "utf-8-sig", ",") → b'\xe9\x95\xb7\xe3\x81\x84\xe6\x97\xa5\xe6\x9c\xac\xe8\xaa\x9e\xe3\x81\xae\xe5\x93\x81\xe8\xb3\xaa\xe4\xbf\x9d\xe8\xa8...e8\x82\xa2\xe5\x88\x86\xe9\xa1\x9e\xe5\x90\x8d\xe5\x89\x8d\xe3\x82\x92\xe7\xa2\xba\xe8\xaa\x8d\xe3\x81\x99\xe3\x82\x8b' in b'\xef\xbb\xbf\xe9\x83\xa8\xe7\xbd\xb2,\xe5\x95\x86\xe5\x93\x81,\xe6\x97\xa5\xe4\xbb\x98,\xe5\x8d\x98\xe4\xbe\xa1,\xe9...,,,,,,,,,\r\n,,,,,,,,,,,,,,,,,\r\n,
L297 any(node.get("aria-label") == label for node in root.findall("s:text", ns)) → True
L298 any(label in node.text for node in root.findall("s:rect/s:title", ns)) → True
L299 book == before → {'format_vers...25838'}], ...} == {'format_vers...25838'}], ...}
```

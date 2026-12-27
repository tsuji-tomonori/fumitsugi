# 用紙実寸・余白・見出しの繰り返し・結合分断拒否と表示値を保持する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 pages["width_mm"] == 273 and pages["height_mm"] == 186 → (273 == 273 and 186 == 186)
L205 pages["pages"] == [[0, 1, 2], [0, 3, 4, 5]] → [[0, 1, 2], [0, 3, 4, 5]] == [[0, 1, 2], [0, 3, 4, 5]]
L206 exp.text_at(p, 0, 0) == "見出し" and exp.text_at(p, 1, 1) == "¥4.00" → ('\u898b\u51fa\u3057' == '\u898b\u51fa\u3057'
L207 exp.print_pages(p, "Letter", "portrait", 5, True, [], False)["pages"] == [[0, 1, 2, 3, 4, 5]] → [[0, 1, 2, 3, 4, 5]] == [[0, 1, 2, 3, 4, 5]]
```

# 相互循環と他文書相当・未知範囲をエラーとし旧形式の同じ保存値は再解釈しない。

検査項目 `tests/test_native_sheets.py::test_native_sheet_formula_cross_cycles_and_old_format`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L261 result(g, 4, 0) == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L263 result(g, 4, 0) == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L266 result(g, 4, 1) == "#REF!" → '#REF!' == '#REF!'
L269 result(g, 4, 2) == "#REF!" → '#REF!' == '#REF!'
L270 workbook.equivalent(g.table) → True
L272 old.table.get("layout_version") is None → None is None
L273 formula.recalculate(old.sheet)[0] == old.sheet → {'id': 'sheet...: 'c3'}], ...} == {'id': 'sheet...: 'c3'}], ...}
```

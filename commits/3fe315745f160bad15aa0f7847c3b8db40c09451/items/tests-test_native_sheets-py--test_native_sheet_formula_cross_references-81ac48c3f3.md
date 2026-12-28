# 日本語・空白・引用符付き名、範囲参照、参照元改名・書換・複製・削除を独立期待値で確認する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_formula_cross_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L171 diagnostics(cross.sheet, cross.table) == (
        {(1, 3): "ゼロによる除算です。"},
        {(0, 0): set(), (0, 1): set(), (1, 2): {(0, 0), (0, 1)}},
    ) → ({(1, 3): 'ゼロ... 0), (0, 1)}}) == ({(1, 3): 'ゼロ... 0), (0, 1)}})
L175 cross.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L176 formula_text(cross.cell()) == "=1/0" → '=1/0' == '=1/0'
L182 formula_text(single.cell()) == "" → '' == ''
L188 diagnostics(single.sheet) == (
        {(1, 0): "ゼロによる除算です。"},
        {(0, 1): {(0, 0)}},
    ) → ({(1, 0): 'ゼロ...1): {(0, 0)}}) == ({(1, 0): 'ゼロ...1): {(0, 0)}})
L192 single.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L196 diagnostics(legacy) == ({}, {}) → ({}, {}) == ({}, {})
L197 legacy == frozen → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L200 result(g) == 30 and result(g, 0, 1) == 20 → (30 == 30 and 20 == 20)
L213 result(g, 6, 3) == expected → 30 == 30
L213 result(g, 6, 3) == expected → 30 == 30
L213 result(g, 6, 3) == expected → '#PARSE!' == '#PARSE!'
L213 result(g, 6, 3) == expected → '#PARSE!' == '#PARSE!'
L213 result(g, 6, 3) == expected → '#PARSE!' == '#PARSE!'
L213 result(g, 6, 3) == expected → '#REF!' == '#REF!'
L213 result(g, 6, 3) == expected → '#REF!' == '#REF!'
L219 g.cell()["formula"] == "='明細 1'!B3*2" and g.cell()["result"]["value"] == 40 → ("='\u660e\u7d30 1'!B3*2" == "='\u660e\u7d30 1'!B3*2"
L222 g.cell(1, 1)["formula"] == "='明細 1'!B3*2" and result(g, 1, 1) == 40 → ("='\u660e\u7d30 1'!B3*2" == "='\u660e\u7d30 1'!B3*2"
L227 result(g) == 42 and result(g, 0, 1) == 44 → (42 == 42 and 44 == 44)
L232 g.cell(1, 0)["formula"] == "='複製 ''表'!B1" and result(g, 1, 0) == 44 → ("='\u8907\u88fd ''\u8868'!B1" == "='\u8907\u88fd ''\u8868'!B1"
L236 g.cell(0, 0)["formula"] == "=SUM('売上 ''明細'!'明細 範囲')" → "=SUM('\u58f2...u7bc4\u56f2')" == "=SUM('\u58f2...u7bc4\u56f2')"
L237 result(g) == 42 and result(g, 0, 1) == 44 → (42 == 42 and 44 == 44)
L239 result(g, 1, 0) == 44 → 44 == 44
L242 workbook.impacts(g.table, source) → ['集計 2!A1', '集計 2!B1', '集計 2!B2', "複製 '表!A1", "複製 '表!B1", "複製 '表!B2"]
L243 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L246 result(g) == "#REF!" and result(g, 0, 1) == "#REF!" → ('#REF!' == '#REF!'
L248 layout.sheet(g.table, source) is not None → {'id': 'sheet', 'name': "売上 '明細", 'rows': [{'id': 'r1'}, {'id': 'r2'}, {'id': 'r3'}, {'id': 'r4'}, {'id': 'r5'}, {'id': 'r6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}], ...} is not None
L249 workbook.equivalent(g.table) → True
```

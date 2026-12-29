# 式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。

検査項目 `tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L106 LIMITS == {"row": c["rows"], "column": c["columns"]} → {'row': 1000, 'column': 100} == {'row': 1000, 'column': 100}
L107 formulas.MAX_FORMULA == c["formula_text"] and formulas.MAX_TOKENS == c["formula_tokens"] → (2000 == 2000 and 512 == 512)
L108 (
        formulas.MAX_REFERENCE == c["formula_references"]
        and formulas.MAX_DEPTH == c["formula_depth"]
        and formulas.MAX_FORMULAS == c["formulas"]
        and formulas.MAX_OPERATIONS == c["formula_operations"]
        and formulas.MAX_SECONDS == c["formula_seconds"] == 5
    ) → (5000 == 5000 and 48 == 48 and 1000 == 1000 and 100000 == 100000 and 5 == 5)
L115 pivots.MAX_OUTPUT == c["pivot_output"] and charts.POINTS == c["chart_points"] → (5000 == 5000 and 1000 == 1000)
L116 (
        imp.MAX_FILE == c["import_file"]
        and imp.MAX_EXPANDED == c["import_expanded"]
        and imp.MAX_PARTS == c["import_parts"]
    ) → (5000000 == 5000000 and 12000000 == 12000000 and 512 == 512)
L122 limits.CANDIDATE_ROWS * limits.CANDIDATE_COLUMNS > c["cells"] → (1000 * 20) > 5000
L124 len(data["cells"]) == 3000 <= c["cells"] → 3000 <= 5000
L125 sum(bool(cell.get("formula")) for cell in data["cells"]) == 999 → 999 == 999
L126 imp.normalized_book_bytes(large) == 402986 <= c["workbook_bytes"] → 402986 <= 500000
L127 (
        limits.PERF_SAMPLES == 30
        and limits.CANDIDATE_INPUT_P95_MS == 100
        and limits.CANDIDATE_DERIVED_P95_MS == 1000
    ) → (30 == 30 and 100 == 100 and 1000 == 1000)
```

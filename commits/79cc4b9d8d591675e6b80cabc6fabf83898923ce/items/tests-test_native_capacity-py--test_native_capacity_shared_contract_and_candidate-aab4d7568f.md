# 式・集計・グラフ・取込・UIの同一定数と、初期性能案が保存上限を超える事実を明示する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L108 LIMITS == {"row": c["rows"], "column": c["columns"]} → {'row': 1000, 'column': 100} == {'row': 1000, 'column': 100}
L109 formulas.MAX_FORMULA == c["formula_text"] and formulas.MAX_TOKENS == c["formula_tokens"] → (2000 == 2000 and 512 == 512)
L110 (
        formulas.MAX_REFERENCE == c["formula_references"]
        and formulas.MAX_DEPTH == c["formula_depth"]
        and formulas.MAX_FORMULAS == c["formulas"]
        and formulas.MAX_OPERATIONS == c["formula_operations"]
    ) → (5000 == 5000 and 48 == 48 and 1000 == 1000 and 100000 == 100000)
L116 pivots.MAX_OUTPUT == c["pivot_output"] and charts.POINTS == c["chart_points"] → (5000 == 5000 and 1000 == 1000)
L117 (
        imp.MAX_FILE == c["import_file"]
        and imp.MAX_EXPANDED == c["import_expanded"]
        and imp.MAX_PARTS == c["import_parts"]
    ) → (5000000 == 5000000 and 12000000 == 12000000 and 512 == 512)
L123 limits.CANDIDATE_ROWS * limits.CANDIDATE_COLUMNS > c["cells"] → (1000 * 20) > 5000
L125 len(json.dumps(large, ensure_ascii=False, separators=(",", ":")).encode()) > c["workbook_bytes"] → 278329 > 100000
L126 (
        limits.PERF_SAMPLES == 30
        and limits.CANDIDATE_INPUT_P95_MS == 100
        and limits.CANDIDATE_DERIVED_P95_MS == 1000
    ) → (30 == 30 and 100 == 100 and 1000 == 1000)
```

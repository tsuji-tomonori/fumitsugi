# ブラウザーの測定母集団と純粋な合成原本が同じ内容であることを確認する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_browser_fixture_exact`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L274 json.loads(Path("tests/e2e/native_perf_fixture.json").read_text()) == fixture → {'format_vers...mance'}], ...} == {'format_vers...mance'}], ...}
L277 contract == {
        "samples": limits.PERF_SAMPLES,
        "warmup": limits.PERF_WARMUP,
        "inputTarget": limits.CANDIDATE_INPUT_P95_MS,
        "derivedTarget": limits.CANDIDATE_DERIVED_P95_MS,
        "originalRows": limits.CANDIDATE_ROWS,
        "originalColumns": limits.CANDIDATE_COLUMNS,
        "rows": len(sheet["rows"]),
        "columns": len(sheet["columns"]),
        "storedCells": len(sheet["cells"]),
        "normalizedBytes": 402986,
    } → {'samples': 3...t': 1000, ...} == {'samples': 3...t': 1000, ...}
```

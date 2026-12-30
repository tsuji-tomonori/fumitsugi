# 参照5,000・実集計5,000・実点数1,000の直前・一致・超過を数え、上限を縮小しない。

検査項目 `tests/test_native_capacity.py::test_native_capacity_real_reference_pivot_chart_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L341 calc.evaluate(("range", "A1", end))[0] == "range" → 'range' == 'range'
L341 calc.evaluate(("range", "A1", end))[0] == "range" → 'range' == 'range'
期待した例外 FormulaLimit → 一つの参照範囲は5,000セル以内です。
L370 (len(output["matrix"]) + 1) * len(output["headers"]) == expected → ((48 + 1) * 100) == 4900
L370 (len(output["matrix"]) + 1) * len(output["headers"]) == expected → ((49 + 1) * 100) == 5000
期待した例外 ValueError → 集計結果が5,000セルを超えました。軸を折りたたんでください。
L410 len(charts.compute(b, chart)["items"]) * 2 == rows_count * 2 → (499 * 2) == (499 * 2)
L410 len(charts.compute(b, chart)["items"]) * 2 == rows_count * 2 → (500 * 2) == (500 * 2)
期待した例外 ValueError → グラフの点数が1,000を超えました。範囲を絞ってください。
```

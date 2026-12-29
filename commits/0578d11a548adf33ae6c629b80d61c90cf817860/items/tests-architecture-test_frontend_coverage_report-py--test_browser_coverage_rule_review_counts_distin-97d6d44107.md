# 規程の提案・承認・判定・再現がそろうときだけ、実行位置の和集合を集計する。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_rule_review_counts_distinct_stages`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L125 {phase for _, phase in result["stages"]} == {"proposed", "approved", "evaluated", "replayed"} → {'approved', ...', 'replayed'} == {'approved', ...', 'replayed'}
L126 result["totals"]["line"] == {"covered": 3, "total": 5} → {'covered': 3, 'total': 5} == {'covered': 3, 'total': 5}
L127 result["totals"]["branch"] == {"covered": 3, "total": 5} → {'covered': 3, 'total': 5} == {'covered': 3, 'total': 5}
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
```

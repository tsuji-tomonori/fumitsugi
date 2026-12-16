# 基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_branches]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L693 any("100.00％" in row for row in coverage_report()) → True
L694 any("frontend/ covered_lines 未計測" in row for row in coverage_report()) → True
L699 any(f"{counts[metric]}.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → infra branch: 84/100 が 85％を下回っています。
期待した例外 ValueError → infra branch: 測定の分母がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/backend/src/event_log.py', 'packages/backend/src/reviews.py', 'packages/infra/unmeasured.py']
```

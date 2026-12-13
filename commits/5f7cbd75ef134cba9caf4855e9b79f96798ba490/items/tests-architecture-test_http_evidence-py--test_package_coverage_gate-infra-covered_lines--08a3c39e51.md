# パッケージの行または分岐が基準未満なら、他のパッケージの成績で相殺されない。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_lines]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L70 any("100.00％" in row for row in coverage_report()) → True
L71 any("frontend/ covered_lines 未計測" in row for row in coverage_report()) → True
L76 any(f"{counts[metric]}.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → infra line: 89/100 が 90％を下回っています。
期待した例外 ValueError → infra line: 測定の分母がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/infra/unmeasured.py']
L113 results["line"]["passed"] is False and results["line"]["missing"] == [9, 10] → (False is False and [9, 10] == [9, 10]
L114 results["branch"]["passed"] is True → True is True
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 網羅率の対象外ファイル: ['packages/backend/src/workflow.py']
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/build_lambda.py']
期待した例外 ValueError → branch: 実行箇所が測定値と一致しません。
```

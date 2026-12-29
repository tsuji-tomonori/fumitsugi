# 実行結果がないか、全ファイルの分岐分母が空の場合は、比率を出さない。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_refuses_empty_measurements`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → ブラウザー計測結果が必要です。
期待した例外 ValueError → ブラウザー計測の分母がありません。
```

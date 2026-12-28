# 件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5408\u8a08\u304c\u7570\u306a\u308b-\u5408\u8a08\u3068\u660e\u7d30]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → ブラウザー計測の合計と明細が一致しません。
```

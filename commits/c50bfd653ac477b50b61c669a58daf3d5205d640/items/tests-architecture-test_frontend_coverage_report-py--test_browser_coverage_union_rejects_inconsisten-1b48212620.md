# 件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u914d\u5e03\u306e\u5909\u66f4-\u914d\u5e03\u30d5\u30a1\u30a4\u30eb\u304c\u4e0d\u6b63]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → ブラウザー計測元または配布ファイルが不正です。
```

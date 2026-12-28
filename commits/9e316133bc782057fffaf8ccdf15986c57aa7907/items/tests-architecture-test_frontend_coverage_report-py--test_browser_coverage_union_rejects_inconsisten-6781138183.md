# 件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u540c\u3058\u4ef6\u6570\u306e\u5225\u5206\u5c90-\u8a08\u6e2c\u3059\u308b\u4f4d\u7f6e\u3084\u9664\u5916]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 計測する位置や除外が一致しません: reader.py branch
```

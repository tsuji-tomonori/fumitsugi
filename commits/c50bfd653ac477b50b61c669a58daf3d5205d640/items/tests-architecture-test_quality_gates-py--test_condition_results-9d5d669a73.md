# 運用担当者は条件ごとに未実行・部分実行・検査式未実行・不合格・対象外・成功を区別できる。

検査項目 `tests/architecture/test_quality_gates.py::test_condition_results`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L250 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L253 status() == "未実行" → '\u672a\u5b9f\u884c' == '\u672a\u5b9f\u884c'
L250 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L258 status() == ("検査式未実行" if index else "部分実行") → '\u90e8\u5206\u5b9f\u884c' == '\u90e8\u5206\u5b9f\u884c'
L250 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L258 status() == ("検査式未実行" if index else "部分実行") → '\u691c\u67fb...a\u5b9f\u884c' == '\u691c\u67fb...a\u5b9f\u884c'
L250 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L260 status() == "合格" → '\u5408\u683c' == '\u5408\u683c'
L250 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L262 status() == "不合格" → '\u4e0d\u5408\u683c' == '\u4e0d\u5408\u683c'
```

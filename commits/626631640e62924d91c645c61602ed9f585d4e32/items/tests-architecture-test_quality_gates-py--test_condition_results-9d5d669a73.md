# 運用担当者は条件ごとに未実行・部分実行・不合格・対象外・成功を区別できる。

検査項目 `tests/architecture/test_quality_gates.py::test_condition_results`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L178 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L181 status() == "未実行" → '\u672a\u5b9f\u884c' == '\u672a\u5b9f\u884c'
L178 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L186 status() == ("合格" if index else "部分実行") → '\u90e8\u5206\u5b9f\u884c' == '\u90e8\u5206\u5b9f\u884c'
L178 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L186 status() == ("合格" if index else "部分実行") → '\u5408\u683c' == '\u5408\u683c'
L178 rows["QA-002"]["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
L188 status() == "不合格" → '\u4e0d\u5408\u683c' == '\u4e0d\u5408\u683c'
```

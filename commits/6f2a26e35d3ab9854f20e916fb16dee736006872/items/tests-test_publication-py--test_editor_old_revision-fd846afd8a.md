# 添付や分類がなかった既存版を読み、改訂後も旧オブジェクトと版番号の連続性を保持する。

検査項目 `tests/test_publication.py::test_editor_old_revision`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L242 read["sections"][0]["text"] == "従来の本文" and not read["attachments"] and not read["metadata"] → ('\u5f93\u6765...e\u672c\u6587' == '\u5f93\u6765...e\u672c\u6587'
L245 current["number"] == read["number"] + 1 and current["sections"][0]["text"] == "新しい本文" → (3 == (2 + 1) and '\u65b0\u3057...4\u672c\u6587' == '\u65b0\u3057...4\u672c\u6587'
L246 stored.read_bytes() == legacy and wiki.row("rev", key)["number"] == read["number"] → (b'{"sections"...2c\\u6587"}]}' == b'{"sections"...2c\\u6587"}]}'
```

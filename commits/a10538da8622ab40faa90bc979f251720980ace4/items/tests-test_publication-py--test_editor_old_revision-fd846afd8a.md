# 添付や分類がなかった既存版を読み、改訂後も旧オブジェクトと版番号の連続性を保持する。

検査項目 `tests/test_publication.py::test_editor_old_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L293 read["sections"][0]["text"] == "従来の本文" and not read["attachments"] and not read["metadata"] → ('\u5f93\u6765...e\u672c\u6587' == '\u5f93\u6765...e\u672c\u6587'
L296 current["number"] == read["number"] + 1 and current["sections"][0]["text"] == "新しい本文" → (3 == (2 + 1) and '\u65b0\u3057...4\u672c\u6587' == '\u65b0\u3057...4\u672c\u6587'
L297 stored.read_bytes() == legacy and wiki.row("rev", key)["number"] == read["number"] → (b'{"sections"...2c\\u6587"}]}' == b'{"sections"...2c\\u6587"}]}'
```

# 数式は表示値としてMarkdownに書き出し、ネイティブ表のデータは変更しない。

検査項目 `tests/test_native_table_editor.py::test_native_table_export_preserves_original`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L159 "|**日本語**|001|3|" in markdown(table) → '|**日本語**|001|3|' in '|項目|値|数|\n|:---|---:|:---:|\n|**日本語**|001|3|\n|A\\|B|=1+2||'
L160 table == original → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
```

# 合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。

検査項目 `tests/architecture/test_design_docs.py::test_browser_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L114 sql_kind("UPDATE entries SET payload=? WHERE kind=?", ("body", "doc")) == "UPDATE doc" → 'UPDATE doc' == 'UPDATE doc'
期待した例外 ValueError → 未登録のSQL操作です。
期待した例外 ValueError → 未登録のデータ種別です。
L125 len(rows) == sum(len(item) for item in spec["paths"].values()) → 54 == 54
期待した例外 ValueError → 主要操作の実通信が不足しています。('POST', '/api/documents/{key}/revisions')
期待した例外 ValueError → 認可か応答が未登録です。
```

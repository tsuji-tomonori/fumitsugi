# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → '426663ea8e0644a081c6fc876bfba53c' in {'426663ea8e0644a081c6fc876bfba53c', '8e1fe8dc58b54ac4b165c6ee2c1befd8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9152e1acbb7544f9960ad794ca2aac5f' not in {'426663ea8e0644a081c6fc876bfba53c', '8e1fe8dc58b54ac4b165c6ee2c1befd8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '426663ea8e0644a081c6fc876bfba53c' not in {'5ac85fd0594847bdabcd4e9de3e80192', '8e1fe8dc58b54ac4b165c6ee2c1befd8'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9152e1acbb7544f9960ad794ca2aac5f' in {'426663ea8e0644a081c6fc876bfba53c', '5ac85fd0594847bdabcd4e9de3e80192', '8e1fe8dc58b54ac4b165c6ee2c1befd8', '9152e1acbb7544f9960ad794ca2aac5f'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

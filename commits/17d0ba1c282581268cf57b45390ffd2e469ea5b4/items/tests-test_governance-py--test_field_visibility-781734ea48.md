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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '54b7c5fd0e014c3795fd22d954883a4b' in {'54b7c5fd0e014c3795fd22d954883a4b', '76f79ea6b9e84707a9cc8c05658be0dd'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '279b3c17060d42d8a4850ed080035550' not in {'54b7c5fd0e014c3795fd22d954883a4b', '76f79ea6b9e84707a9cc8c05658be0dd'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '54b7c5fd0e014c3795fd22d954883a4b' not in {'76f79ea6b9e84707a9cc8c05658be0dd', '879a717ec9674795a08f18e2ca312d6e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '279b3c17060d42d8a4850ed080035550' in {'279b3c17060d42d8a4850ed080035550', '54b7c5fd0e014c3795fd22d954883a4b', '76f79ea6b9e84707a9cc8c05658be0dd', '879a717ec9674795a08f18e2ca312d6e'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

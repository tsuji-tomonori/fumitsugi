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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '85a01af7b2994d0fba5b260a15b2f8be' in {'85a01af7b2994d0fba5b260a15b2f8be', 'e8b3ae554c9a4121bcb8424c5300a53a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '71d1740a9f844e038fa1b5aa91462333' not in {'85a01af7b2994d0fba5b260a15b2f8be', 'e8b3ae554c9a4121bcb8424c5300a53a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '85a01af7b2994d0fba5b260a15b2f8be' not in {'0677a6823ce048e1a64a393cfd0c9924', 'e8b3ae554c9a4121bcb8424c5300a53a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '71d1740a9f844e038fa1b5aa91462333' in {'0677a6823ce048e1a64a393cfd0c9924', '71d1740a9f844e038fa1b5aa91462333', '85a01af7b2994d0fba5b260a15b2f8be', 'e8b3ae554c9a4121bcb8424c5300a53a'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

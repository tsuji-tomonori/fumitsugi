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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f5429c91fb5e4b4c99b3bd0cf2475686' in {'991e8d30f462470b9d6017e5c3261e86', 'f5429c91fb5e4b4c99b3bd0cf2475686'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'eeb026e4e76b488c8195cc510a6d114e' not in {'991e8d30f462470b9d6017e5c3261e86', 'f5429c91fb5e4b4c99b3bd0cf2475686'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f5429c91fb5e4b4c99b3bd0cf2475686' not in {'8d76a19ba65142849d3bc20d9c986d93', '991e8d30f462470b9d6017e5c3261e86'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'eeb026e4e76b488c8195cc510a6d114e' in {'8d76a19ba65142849d3bc20d9c986d93', '991e8d30f462470b9d6017e5c3261e86', 'eeb026e4e76b488c8195cc510a6d114e', 'f5429c91fb5e4b4c99b3bd0cf2475686'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '2b11c855a3f146df995c7a467bc1d396' in {'2b11c855a3f146df995c7a467bc1d396', '4ad023a6bc794a0ba9874e2139f1c9c9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bce05ca5648a4671b402342ab0646f60' not in {'2b11c855a3f146df995c7a467bc1d396', '4ad023a6bc794a0ba9874e2139f1c9c9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '2b11c855a3f146df995c7a467bc1d396' not in {'4ad023a6bc794a0ba9874e2139f1c9c9', '4c68755cc9d347558b9b9862bf0f61ab'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bce05ca5648a4671b402342ab0646f60' in {'2b11c855a3f146df995c7a467bc1d396', '4ad023a6bc794a0ba9874e2139f1c9c9', '4c68755cc9d347558b9b9862bf0f61ab', 'bce05ca5648a4671b402342ab0646f60'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

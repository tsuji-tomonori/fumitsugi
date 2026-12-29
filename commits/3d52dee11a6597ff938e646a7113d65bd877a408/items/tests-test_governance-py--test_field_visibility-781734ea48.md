# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b2d43e198b13480b98b79b0687d2a0d1' in {'8e464c8b095f4e3f98677b5d749a66aa', 'b2d43e198b13480b98b79b0687d2a0d1'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '43bb02da35864ee1a87ab81e09dcf888' not in {'8e464c8b095f4e3f98677b5d749a66aa', 'b2d43e198b13480b98b79b0687d2a0d1'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b2d43e198b13480b98b79b0687d2a0d1' not in {'3b0cb5fce92c41e7a303cd6b2d49f4b4', '8e464c8b095f4e3f98677b5d749a66aa'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '43bb02da35864ee1a87ab81e09dcf888' in {'3b0cb5fce92c41e7a303cd6b2d49f4b4', '43bb02da35864ee1a87ab81e09dcf888', '8e464c8b095f4e3f98677b5d749a66aa', 'b2d43e198b13480b98b79b0687d2a0d1'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

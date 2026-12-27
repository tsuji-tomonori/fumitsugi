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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '574dabdd35274a08afb129a6c511bc9e' in {'4c5a83b927d4440aac1fc9ec47cf4537', '574dabdd35274a08afb129a6c511bc9e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c203fef3fda74e6f864cd0089be14759' not in {'4c5a83b927d4440aac1fc9ec47cf4537', '574dabdd35274a08afb129a6c511bc9e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '574dabdd35274a08afb129a6c511bc9e' not in {'00f4039f5f5746eda8d651adb4e7e450', '4c5a83b927d4440aac1fc9ec47cf4537'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c203fef3fda74e6f864cd0089be14759' in {'00f4039f5f5746eda8d651adb4e7e450', '4c5a83b927d4440aac1fc9ec47cf4537', '574dabdd35274a08afb129a6c511bc9e', 'c203fef3fda74e6f864cd0089be14759'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

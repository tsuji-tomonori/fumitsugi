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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '68a6967b37ab442e9ee00f044ba916d5' in {'0802f3d9869d4d3fa9b1df894effe1d4', '68a6967b37ab442e9ee00f044ba916d5'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd27bc9dccb3c4e02a42b8ff578593319' not in {'0802f3d9869d4d3fa9b1df894effe1d4', '68a6967b37ab442e9ee00f044ba916d5'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '68a6967b37ab442e9ee00f044ba916d5' not in {'0802f3d9869d4d3fa9b1df894effe1d4', 'f99e95d043af4f46878974f2deae73c6'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd27bc9dccb3c4e02a42b8ff578593319' in {'0802f3d9869d4d3fa9b1df894effe1d4', '68a6967b37ab442e9ee00f044ba916d5', 'd27bc9dccb3c4e02a42b8ff578593319', 'f99e95d043af4f46878974f2deae73c6'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

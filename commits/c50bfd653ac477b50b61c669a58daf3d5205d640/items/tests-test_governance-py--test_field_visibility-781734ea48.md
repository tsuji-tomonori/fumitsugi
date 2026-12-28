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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '89b4440b85c143dcb0b0ff9ded61899b' in {'89b4440b85c143dcb0b0ff9ded61899b', 'e312cb5890514a28b99c445b19ad4565'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '166b63784e9b4b47a1bdbf0d2f548beb' not in {'89b4440b85c143dcb0b0ff9ded61899b', 'e312cb5890514a28b99c445b19ad4565'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '89b4440b85c143dcb0b0ff9ded61899b' not in {'cc10000e78604e219eed41e3d6b60bfc', 'e312cb5890514a28b99c445b19ad4565'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '166b63784e9b4b47a1bdbf0d2f548beb' in {'166b63784e9b4b47a1bdbf0d2f548beb', '89b4440b85c143dcb0b0ff9ded61899b', 'cc10000e78604e219eed41e3d6b60bfc', 'e312cb5890514a28b99c445b19ad4565'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

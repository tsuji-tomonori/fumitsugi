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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'fe72941cda704acaac0417a8b9b96262' in {'1b20c23649194aa78783f29fcce65054', 'fe72941cda704acaac0417a8b9b96262'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd2c4032f64284d32812748076de6e11e' not in {'1b20c23649194aa78783f29fcce65054', 'fe72941cda704acaac0417a8b9b96262'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'fe72941cda704acaac0417a8b9b96262' not in {'1b20c23649194aa78783f29fcce65054', 'b6f1609b660844528e63904e302b40bb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd2c4032f64284d32812748076de6e11e' in {'1b20c23649194aa78783f29fcce65054', 'b6f1609b660844528e63904e302b40bb', 'd2c4032f64284d32812748076de6e11e', 'fe72941cda704acaac0417a8b9b96262'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

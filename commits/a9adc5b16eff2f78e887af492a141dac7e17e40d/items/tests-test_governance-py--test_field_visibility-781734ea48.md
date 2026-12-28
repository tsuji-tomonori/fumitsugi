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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6ffad2e3448b4e709a6cd2b5a8bf98a8' in {'08e0c1d04bc54d0d91b3e9a237206b41', '6ffad2e3448b4e709a6cd2b5a8bf98a8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '51bea8ee9a7d49e9a7065b5bd1d9a73c' not in {'08e0c1d04bc54d0d91b3e9a237206b41', '6ffad2e3448b4e709a6cd2b5a8bf98a8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6ffad2e3448b4e709a6cd2b5a8bf98a8' not in {'08e0c1d04bc54d0d91b3e9a237206b41', '33ca92f8983344ffa61d38abb18b3182'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '51bea8ee9a7d49e9a7065b5bd1d9a73c' in {'08e0c1d04bc54d0d91b3e9a237206b41', '33ca92f8983344ffa61d38abb18b3182', '51bea8ee9a7d49e9a7065b5bd1d9a73c', '6ffad2e3448b4e709a6cd2b5a8bf98a8'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f19d5a3622cb4787afccc37687acc363' in {'b0ee6fba3a7e4b97b770cad2c4951617', 'f19d5a3622cb4787afccc37687acc363'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'cbfc65238bc2454fa3a12d23219b5b26' not in {'b0ee6fba3a7e4b97b770cad2c4951617', 'f19d5a3622cb4787afccc37687acc363'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f19d5a3622cb4787afccc37687acc363' not in {'b0ee6fba3a7e4b97b770cad2c4951617', 'e8857fd0a1ea4175a16a66d3b6da31cd'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'cbfc65238bc2454fa3a12d23219b5b26' in {'b0ee6fba3a7e4b97b770cad2c4951617', 'cbfc65238bc2454fa3a12d23219b5b26', 'e8857fd0a1ea4175a16a66d3b6da31cd', 'f19d5a3622cb4787afccc37687acc363'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

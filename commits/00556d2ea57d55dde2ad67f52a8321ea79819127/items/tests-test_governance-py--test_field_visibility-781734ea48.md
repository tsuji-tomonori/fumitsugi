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
L20 project["id"] in {g["id"] for g in wiki.groups()} → '00d2a75ad25d4d09a242cc34d9446181' in {'00d2a75ad25d4d09a242cc34d9446181', 'e17d66a45607454bb90f6a34053fa9de'}
L21 tag["id"] not in {g["id"] for g in wiki.groups()} → '3cfe5a666ac84fe6a564f0d38cfdab70' not in {'00d2a75ad25d4d09a242cc34d9446181', 'e17d66a45607454bb90f6a34053fa9de'}
L24 project["id"] not in {g["id"] for g in wiki.groups()} → '00d2a75ad25d4d09a242cc34d9446181' not in {'88c60afee54648c092ccc1f80b59b7bf', 'e17d66a45607454bb90f6a34053fa9de'}
L26 tag["id"] in {g["id"] for g in wiki.groups()} → '3cfe5a666ac84fe6a564f0d38cfdab70' in {'00d2a75ad25d4d09a242cc34d9446181', '3cfe5a666ac84fe6a564f0d38cfdab70', '88c60afee54648c092ccc1f80b59b7bf', 'e17d66a45607454bb90f6a34053fa9de'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e45b6d2214544efcbac6f0c81869f2ae' in {'56eea7904bb2472db188334fc47dd963', 'e45b6d2214544efcbac6f0c81869f2ae'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '89e8b732f6aa427e89da38be30810505' not in {'56eea7904bb2472db188334fc47dd963', 'e45b6d2214544efcbac6f0c81869f2ae'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e45b6d2214544efcbac6f0c81869f2ae' not in {'56eea7904bb2472db188334fc47dd963', 'd0de1dc7b20142078e4fddcc41036ac9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '89e8b732f6aa427e89da38be30810505' in {'56eea7904bb2472db188334fc47dd963', '89e8b732f6aa427e89da38be30810505', 'd0de1dc7b20142078e4fddcc41036ac9', 'e45b6d2214544efcbac6f0c81869f2ae'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

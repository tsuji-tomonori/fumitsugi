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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1992e3f24f4949a1ab55574d13f34073' in {'1992e3f24f4949a1ab55574d13f34073', 'e6dc1fbbdf1f4df6b589b22c65d5afbb'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ba1a7cc7b0f842e0ba21e1543225bbd1' not in {'1992e3f24f4949a1ab55574d13f34073', 'e6dc1fbbdf1f4df6b589b22c65d5afbb'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1992e3f24f4949a1ab55574d13f34073' not in {'d773938d125b4129b24f9a4f5aaf872c', 'e6dc1fbbdf1f4df6b589b22c65d5afbb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ba1a7cc7b0f842e0ba21e1543225bbd1' in {'1992e3f24f4949a1ab55574d13f34073', 'ba1a7cc7b0f842e0ba21e1543225bbd1', 'd773938d125b4129b24f9a4f5aaf872c', 'e6dc1fbbdf1f4df6b589b22c65d5afbb'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

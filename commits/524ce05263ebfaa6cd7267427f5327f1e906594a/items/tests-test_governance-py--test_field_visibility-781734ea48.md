# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6cce30afc14745afada0d41e6882813e' in {'6cce30afc14745afada0d41e6882813e', 'd0390100d2a24ee2a90cf1b1054b4063'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '23e8494b0af04120b329acd8f38a06be' not in {'6cce30afc14745afada0d41e6882813e', 'd0390100d2a24ee2a90cf1b1054b4063'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6cce30afc14745afada0d41e6882813e' not in {'b9d65db8847043638210546896ecf5bc', 'd0390100d2a24ee2a90cf1b1054b4063'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '23e8494b0af04120b329acd8f38a06be' in {'23e8494b0af04120b329acd8f38a06be', '6cce30afc14745afada0d41e6882813e', 'b9d65db8847043638210546896ecf5bc', 'd0390100d2a24ee2a90cf1b1054b4063'}
```

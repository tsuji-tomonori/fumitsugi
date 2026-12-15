# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b82cd57afc8c4d859da6522a607ff184' in {'b82cd57afc8c4d859da6522a607ff184', 'e212f5d9023446a6875b880f984fbe3e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '8cf360f63c9d4ca5af34c472b50ac31b' not in {'b82cd57afc8c4d859da6522a607ff184', 'e212f5d9023446a6875b880f984fbe3e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b82cd57afc8c4d859da6522a607ff184' not in {'d23a08cd5888476983b30078c93631db', 'e212f5d9023446a6875b880f984fbe3e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '8cf360f63c9d4ca5af34c472b50ac31b' in {'8cf360f63c9d4ca5af34c472b50ac31b', 'b82cd57afc8c4d859da6522a607ff184', 'd23a08cd5888476983b30078c93631db', 'e212f5d9023446a6875b880f984fbe3e'}
```

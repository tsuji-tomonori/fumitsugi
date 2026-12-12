# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5d5fdbdcb95c4efd94bd0c29ffa8b6d9' in {'12ce2aa3d9de4b009855af7b5c194608', '5d5fdbdcb95c4efd94bd0c29ffa8b6d9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'fefe81b639a741cca7a4f9da8902d34e' not in {'12ce2aa3d9de4b009855af7b5c194608', '5d5fdbdcb95c4efd94bd0c29ffa8b6d9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5d5fdbdcb95c4efd94bd0c29ffa8b6d9' not in {'12ce2aa3d9de4b009855af7b5c194608', '88afdc3c7a954c0eaa3ba16924fc3365'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'fefe81b639a741cca7a4f9da8902d34e' in {'12ce2aa3d9de4b009855af7b5c194608', '5d5fdbdcb95c4efd94bd0c29ffa8b6d9', '88afdc3c7a954c0eaa3ba16924fc3365', 'fefe81b639a741cca7a4f9da8902d34e'}
```

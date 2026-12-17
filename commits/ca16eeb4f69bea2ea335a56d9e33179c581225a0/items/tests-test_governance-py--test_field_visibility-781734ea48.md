# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '68a07b0150674b67a7ce6b6296863a11' in {'68a07b0150674b67a7ce6b6296863a11', 'a002903971364ef895ccd7cf553dbb8e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b4d2177bb856420aac83b7106180c55a' not in {'68a07b0150674b67a7ce6b6296863a11', 'a002903971364ef895ccd7cf553dbb8e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '68a07b0150674b67a7ce6b6296863a11' not in {'79f7663c416847faa883649d17dcb9d3', 'a002903971364ef895ccd7cf553dbb8e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b4d2177bb856420aac83b7106180c55a' in {'68a07b0150674b67a7ce6b6296863a11', '79f7663c416847faa883649d17dcb9d3', 'a002903971364ef895ccd7cf553dbb8e', 'b4d2177bb856420aac83b7106180c55a'}
```

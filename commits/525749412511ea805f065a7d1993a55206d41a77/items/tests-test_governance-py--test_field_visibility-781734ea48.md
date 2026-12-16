# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '60a0ef18a0494e368dfe6a162690fccf' in {'60a0ef18a0494e368dfe6a162690fccf', 'debde5f04cb642399764134f19b19492'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7c2504d2ea8d4a1cbdb6396cb74997fe' not in {'60a0ef18a0494e368dfe6a162690fccf', 'debde5f04cb642399764134f19b19492'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '60a0ef18a0494e368dfe6a162690fccf' not in {'be3cea77163a44c6ad9eb9d3af217431', 'debde5f04cb642399764134f19b19492'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7c2504d2ea8d4a1cbdb6396cb74997fe' in {'60a0ef18a0494e368dfe6a162690fccf', '7c2504d2ea8d4a1cbdb6396cb74997fe', 'be3cea77163a44c6ad9eb9d3af217431', 'debde5f04cb642399764134f19b19492'}
```

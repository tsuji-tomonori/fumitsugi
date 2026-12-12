# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5cb2e8e7f01a4ec2b20a58a95f8477f3' in {'5cb2e8e7f01a4ec2b20a58a95f8477f3', '7f34eadf7a2a490299ff042a8dfe48f9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6f89bc3a0d54443bb8edb4fcc3978a83' not in {'5cb2e8e7f01a4ec2b20a58a95f8477f3', '7f34eadf7a2a490299ff042a8dfe48f9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5cb2e8e7f01a4ec2b20a58a95f8477f3' not in {'7f34eadf7a2a490299ff042a8dfe48f9', 'cccb7d023eb743e6a6a73de6252d54fa'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6f89bc3a0d54443bb8edb4fcc3978a83' in {'5cb2e8e7f01a4ec2b20a58a95f8477f3', '6f89bc3a0d54443bb8edb4fcc3978a83', '7f34eadf7a2a490299ff042a8dfe48f9', 'cccb7d023eb743e6a6a73de6252d54fa'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1728f6ad75be44c1bc589ab3f74bd9b7' in {'1728f6ad75be44c1bc589ab3f74bd9b7', 'e5792259cb204dc1b8d6c248664fac81'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7384495803cc4226b33d62db6cc1f0bc' not in {'1728f6ad75be44c1bc589ab3f74bd9b7', 'e5792259cb204dc1b8d6c248664fac81'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1728f6ad75be44c1bc589ab3f74bd9b7' not in {'050bfe0e44e5449e952db79a3bc7d1d7', 'e5792259cb204dc1b8d6c248664fac81'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7384495803cc4226b33d62db6cc1f0bc' in {'050bfe0e44e5449e952db79a3bc7d1d7', '1728f6ad75be44c1bc589ab3f74bd9b7', '7384495803cc4226b33d62db6cc1f0bc', 'e5792259cb204dc1b8d6c248664fac81'}
```

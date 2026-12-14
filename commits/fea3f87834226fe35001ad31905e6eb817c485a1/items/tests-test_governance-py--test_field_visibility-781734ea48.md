# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'dcd478c4ab5f47f698cf23d59ce03e80' in {'743c629ee8264a44a7873b14e31b8ab4', 'dcd478c4ab5f47f698cf23d59ce03e80'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd1206b9310624bbeb29debad0251a56e' not in {'743c629ee8264a44a7873b14e31b8ab4', 'dcd478c4ab5f47f698cf23d59ce03e80'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'dcd478c4ab5f47f698cf23d59ce03e80' not in {'5055690355ba44cba773488af3798a0c', '743c629ee8264a44a7873b14e31b8ab4'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd1206b9310624bbeb29debad0251a56e' in {'5055690355ba44cba773488af3798a0c', '743c629ee8264a44a7873b14e31b8ab4', 'd1206b9310624bbeb29debad0251a56e', 'dcd478c4ab5f47f698cf23d59ce03e80'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c94e420bb22f43efb65a1361cb6b3fbc' in {'628a0cb50d5d470b899fc506b12a97c4', 'c94e420bb22f43efb65a1361cb6b3fbc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a99a7737bc81430aa012b4add379d4cb' not in {'628a0cb50d5d470b899fc506b12a97c4', 'c94e420bb22f43efb65a1361cb6b3fbc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c94e420bb22f43efb65a1361cb6b3fbc' not in {'628a0cb50d5d470b899fc506b12a97c4', '99a96d02144446d09c3f769d6a4a557e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a99a7737bc81430aa012b4add379d4cb' in {'628a0cb50d5d470b899fc506b12a97c4', '99a96d02144446d09c3f769d6a4a557e', 'a99a7737bc81430aa012b4add379d4cb', 'c94e420bb22f43efb65a1361cb6b3fbc'}
```

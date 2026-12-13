# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ebb35221ae864cf380ab9d866f5c5081' in {'d70d7617e49d46aabbe4bfd3b4523f29', 'ebb35221ae864cf380ab9d866f5c5081'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bb3909cf801d49fdac700574394156e1' not in {'d70d7617e49d46aabbe4bfd3b4523f29', 'ebb35221ae864cf380ab9d866f5c5081'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ebb35221ae864cf380ab9d866f5c5081' not in {'d70d7617e49d46aabbe4bfd3b4523f29', 'e8587ced485e43e8a871913bffe64967'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bb3909cf801d49fdac700574394156e1' in {'bb3909cf801d49fdac700574394156e1', 'd70d7617e49d46aabbe4bfd3b4523f29', 'e8587ced485e43e8a871913bffe64967', 'ebb35221ae864cf380ab9d866f5c5081'}
```

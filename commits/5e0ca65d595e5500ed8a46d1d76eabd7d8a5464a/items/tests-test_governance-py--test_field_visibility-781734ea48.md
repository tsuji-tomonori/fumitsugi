# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '05467fcb952f45a4956fed8f358966de' in {'05467fcb952f45a4956fed8f358966de', '24dc4a90e5a3481db9af47f135714c0f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '45183f43f1c941cbb310c6184cd03abe' not in {'05467fcb952f45a4956fed8f358966de', '24dc4a90e5a3481db9af47f135714c0f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '05467fcb952f45a4956fed8f358966de' not in {'1907e26886d541e8b56f862ab98b57e3', '24dc4a90e5a3481db9af47f135714c0f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '45183f43f1c941cbb310c6184cd03abe' in {'05467fcb952f45a4956fed8f358966de', '1907e26886d541e8b56f862ab98b57e3', '24dc4a90e5a3481db9af47f135714c0f', '45183f43f1c941cbb310c6184cd03abe'}
```

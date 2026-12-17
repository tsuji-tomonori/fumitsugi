# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'dbe54a1165d848a6a876c1be75382523' in {'b6406a97041f45738ce10e227946f931', 'dbe54a1165d848a6a876c1be75382523'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a23c17145e944aeeb85df287e270d15a' not in {'b6406a97041f45738ce10e227946f931', 'dbe54a1165d848a6a876c1be75382523'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'dbe54a1165d848a6a876c1be75382523' not in {'57ea9107d6a5469f94fcc9746f87813b', 'b6406a97041f45738ce10e227946f931'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a23c17145e944aeeb85df287e270d15a' in {'57ea9107d6a5469f94fcc9746f87813b', 'a23c17145e944aeeb85df287e270d15a', 'b6406a97041f45738ce10e227946f931', 'dbe54a1165d848a6a876c1be75382523'}
```

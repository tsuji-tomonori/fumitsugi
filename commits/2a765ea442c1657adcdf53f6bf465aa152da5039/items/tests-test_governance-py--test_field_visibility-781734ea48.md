# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '633c36c7ef0e40f4aef7f0604b58b957' in {'0722bbbb249046bebe5389fc88dc744d', '633c36c7ef0e40f4aef7f0604b58b957'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '41a5b27289bb443dabc0d7228d8a9285' not in {'0722bbbb249046bebe5389fc88dc744d', '633c36c7ef0e40f4aef7f0604b58b957'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '633c36c7ef0e40f4aef7f0604b58b957' not in {'0722bbbb249046bebe5389fc88dc744d', '92c1471c192a461dabf511ed61619a1c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '41a5b27289bb443dabc0d7228d8a9285' in {'0722bbbb249046bebe5389fc88dc744d', '41a5b27289bb443dabc0d7228d8a9285', '633c36c7ef0e40f4aef7f0604b58b957', '92c1471c192a461dabf511ed61619a1c'}
```

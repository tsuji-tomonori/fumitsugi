# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7fcdfa1b7eef4ff0ba7dc01879b18072' in {'32c7643d568942fa9c5eab01285dddaf', '7fcdfa1b7eef4ff0ba7dc01879b18072'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c547cde6c6184a77a3f35b88c4a9abc1' not in {'32c7643d568942fa9c5eab01285dddaf', '7fcdfa1b7eef4ff0ba7dc01879b18072'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7fcdfa1b7eef4ff0ba7dc01879b18072' not in {'32c7643d568942fa9c5eab01285dddaf', '54dc2edc0cd148fbbaf919aa07f3c552'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c547cde6c6184a77a3f35b88c4a9abc1' in {'32c7643d568942fa9c5eab01285dddaf', '54dc2edc0cd148fbbaf919aa07f3c552', '7fcdfa1b7eef4ff0ba7dc01879b18072', 'c547cde6c6184a77a3f35b88c4a9abc1'}
```

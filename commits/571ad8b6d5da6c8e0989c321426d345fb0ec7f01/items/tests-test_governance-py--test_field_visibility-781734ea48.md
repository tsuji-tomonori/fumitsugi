# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '757c944b7a2a4814ae75bafb9ec7625a' in {'4fb978fcb736462480dacd5e4081f4b3', '757c944b7a2a4814ae75bafb9ec7625a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'dbd0d54383814c759051383419bd670f' not in {'4fb978fcb736462480dacd5e4081f4b3', '757c944b7a2a4814ae75bafb9ec7625a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '757c944b7a2a4814ae75bafb9ec7625a' not in {'4fb978fcb736462480dacd5e4081f4b3', 'e0eb126bfe294d5292c4d07a57d9cf10'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'dbd0d54383814c759051383419bd670f' in {'4fb978fcb736462480dacd5e4081f4b3', '757c944b7a2a4814ae75bafb9ec7625a', 'dbd0d54383814c759051383419bd670f', 'e0eb126bfe294d5292c4d07a57d9cf10'}
```

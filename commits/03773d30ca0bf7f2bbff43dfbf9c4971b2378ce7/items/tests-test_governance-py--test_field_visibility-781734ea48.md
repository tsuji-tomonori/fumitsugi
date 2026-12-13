# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '89d2e51b6023481f9b7227063e44c68d' in {'0b8a7ca1a2324d50b5aae126e7d93e2f', '89d2e51b6023481f9b7227063e44c68d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '260c383a1ee441e188404df6a8a21827' not in {'0b8a7ca1a2324d50b5aae126e7d93e2f', '89d2e51b6023481f9b7227063e44c68d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '89d2e51b6023481f9b7227063e44c68d' not in {'0b8a7ca1a2324d50b5aae126e7d93e2f', 'bfd1210efc3f4dcc80c96be8d8bb8efd'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '260c383a1ee441e188404df6a8a21827' in {'0b8a7ca1a2324d50b5aae126e7d93e2f', '260c383a1ee441e188404df6a8a21827', '89d2e51b6023481f9b7227063e44c68d', 'bfd1210efc3f4dcc80c96be8d8bb8efd'}
```

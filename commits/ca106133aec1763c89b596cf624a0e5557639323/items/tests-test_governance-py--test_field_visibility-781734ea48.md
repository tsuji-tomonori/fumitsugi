# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'd997b928f1a34b81b76806f587f8efbc' in {'3f322c85c5644a60a25787cd6f510b6f', 'd997b928f1a34b81b76806f587f8efbc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bb482ec8732c4e4ab34f5bbd3b9eca3c' not in {'3f322c85c5644a60a25787cd6f510b6f', 'd997b928f1a34b81b76806f587f8efbc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'd997b928f1a34b81b76806f587f8efbc' not in {'3f322c85c5644a60a25787cd6f510b6f', 'c71581c5a17b4615aca9512d01529d4f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bb482ec8732c4e4ab34f5bbd3b9eca3c' in {'3f322c85c5644a60a25787cd6f510b6f', 'bb482ec8732c4e4ab34f5bbd3b9eca3c', 'c71581c5a17b4615aca9512d01529d4f', 'd997b928f1a34b81b76806f587f8efbc'}
```

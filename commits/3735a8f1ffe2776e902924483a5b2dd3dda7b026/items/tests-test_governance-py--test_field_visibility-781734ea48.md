# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '32907010460745afb7c96a4c9a5a44bc' in {'32907010460745afb7c96a4c9a5a44bc', '8fb7dce817594e318fa6681ba25fe55b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b8acf2e1e0b24b01b5574fc8d7ae8933' not in {'32907010460745afb7c96a4c9a5a44bc', '8fb7dce817594e318fa6681ba25fe55b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '32907010460745afb7c96a4c9a5a44bc' not in {'8fb7dce817594e318fa6681ba25fe55b', 'fd099d0586ea4005bfd6cb48a4f42c20'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b8acf2e1e0b24b01b5574fc8d7ae8933' in {'32907010460745afb7c96a4c9a5a44bc', '8fb7dce817594e318fa6681ba25fe55b', 'b8acf2e1e0b24b01b5574fc8d7ae8933', 'fd099d0586ea4005bfd6cb48a4f42c20'}
```

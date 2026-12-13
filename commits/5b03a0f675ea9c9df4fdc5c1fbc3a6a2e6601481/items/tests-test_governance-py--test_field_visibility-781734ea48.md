# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'd1c23f50343b4447b0c08c609c9f2b6e' in {'74070f7ed6364dc0a40594f56a4b8467', 'd1c23f50343b4447b0c08c609c9f2b6e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b77209b2b45943efb454e1a588a111bc' not in {'74070f7ed6364dc0a40594f56a4b8467', 'd1c23f50343b4447b0c08c609c9f2b6e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'd1c23f50343b4447b0c08c609c9f2b6e' not in {'2705936ffc5e4d24be2869db76db420d', '74070f7ed6364dc0a40594f56a4b8467'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b77209b2b45943efb454e1a588a111bc' in {'2705936ffc5e4d24be2869db76db420d', '74070f7ed6364dc0a40594f56a4b8467', 'b77209b2b45943efb454e1a588a111bc', 'd1c23f50343b4447b0c08c609c9f2b6e'}
```

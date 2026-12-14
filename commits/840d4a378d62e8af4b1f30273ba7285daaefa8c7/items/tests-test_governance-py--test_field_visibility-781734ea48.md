# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1eed52589a8a4b9ab3113168f73d8bf2' in {'1eed52589a8a4b9ab3113168f73d8bf2', 'c48ef587393e483280283dff5b4419a3'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6a693844011949659711313777fe04b3' not in {'1eed52589a8a4b9ab3113168f73d8bf2', 'c48ef587393e483280283dff5b4419a3'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1eed52589a8a4b9ab3113168f73d8bf2' not in {'33f9a918aabf4f1fa58d9e03fec7e0bb', 'c48ef587393e483280283dff5b4419a3'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6a693844011949659711313777fe04b3' in {'1eed52589a8a4b9ab3113168f73d8bf2', '33f9a918aabf4f1fa58d9e03fec7e0bb', '6a693844011949659711313777fe04b3', 'c48ef587393e483280283dff5b4419a3'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '350e8b6dc21f4bee99e3b96afb8742ca' in {'350e8b6dc21f4bee99e3b96afb8742ca', '4c0512756ea9413fbc6302c932f9850d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e0982a2d266240a68f132246b9d62576' not in {'350e8b6dc21f4bee99e3b96afb8742ca', '4c0512756ea9413fbc6302c932f9850d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '350e8b6dc21f4bee99e3b96afb8742ca' not in {'4c0512756ea9413fbc6302c932f9850d', '67cf272adfb64d1c85f1c07d269cc2a8'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e0982a2d266240a68f132246b9d62576' in {'350e8b6dc21f4bee99e3b96afb8742ca', '4c0512756ea9413fbc6302c932f9850d', '67cf272adfb64d1c85f1c07d269cc2a8', 'e0982a2d266240a68f132246b9d62576'}
```

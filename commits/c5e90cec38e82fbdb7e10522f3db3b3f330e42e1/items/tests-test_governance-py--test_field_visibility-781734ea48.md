# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '97f8e4745fda44c698ae4e1a9d7420e9' in {'97f8e4745fda44c698ae4e1a9d7420e9', 'a1f9eb2e852a4d8e8b44007aae1ff75a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd6ee161e826c47e0a4e6e3c00a6b414e' not in {'97f8e4745fda44c698ae4e1a9d7420e9', 'a1f9eb2e852a4d8e8b44007aae1ff75a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '97f8e4745fda44c698ae4e1a9d7420e9' not in {'22db5ab60ecf47a0aaa2b5bc6a6f55e7', 'a1f9eb2e852a4d8e8b44007aae1ff75a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd6ee161e826c47e0a4e6e3c00a6b414e' in {'22db5ab60ecf47a0aaa2b5bc6a6f55e7', '97f8e4745fda44c698ae4e1a9d7420e9', 'a1f9eb2e852a4d8e8b44007aae1ff75a', 'd6ee161e826c47e0a4e6e3c00a6b414e'}
```

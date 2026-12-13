# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '78ce95314050450da7d44b7543116260' in {'78ce95314050450da7d44b7543116260', '90957a9a45ff487ca8287492bd0d37a7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f9e72758890940548dbc7c2f2a20279a' not in {'78ce95314050450da7d44b7543116260', '90957a9a45ff487ca8287492bd0d37a7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '78ce95314050450da7d44b7543116260' not in {'90957a9a45ff487ca8287492bd0d37a7', 'f90c1efeee5c45318c35cfe6eaae19c4'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f9e72758890940548dbc7c2f2a20279a' in {'78ce95314050450da7d44b7543116260', '90957a9a45ff487ca8287492bd0d37a7', 'f90c1efeee5c45318c35cfe6eaae19c4', 'f9e72758890940548dbc7c2f2a20279a'}
```

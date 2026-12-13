# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5a88af9cd9354ff7ad22e5a5c98f810c' in {'46b47fac38134683be40d2d2dfd05c58', '5a88af9cd9354ff7ad22e5a5c98f810c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '228727dd50464a4784dc6af8838bfab1' not in {'46b47fac38134683be40d2d2dfd05c58', '5a88af9cd9354ff7ad22e5a5c98f810c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5a88af9cd9354ff7ad22e5a5c98f810c' not in {'46b47fac38134683be40d2d2dfd05c58', '785011a8270945d6844f926e04b7e764'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '228727dd50464a4784dc6af8838bfab1' in {'228727dd50464a4784dc6af8838bfab1', '46b47fac38134683be40d2d2dfd05c58', '5a88af9cd9354ff7ad22e5a5c98f810c', '785011a8270945d6844f926e04b7e764'}
```

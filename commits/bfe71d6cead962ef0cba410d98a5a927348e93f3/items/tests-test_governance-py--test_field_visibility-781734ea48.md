# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '399bc0cf50714ec0832314943304c0eb' in {'399bc0cf50714ec0832314943304c0eb', '930752e1793d4cc5a6be2b98f67b1ef1'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '45791c252e0d4ba7afaa75c7d3cf6a83' not in {'399bc0cf50714ec0832314943304c0eb', '930752e1793d4cc5a6be2b98f67b1ef1'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '399bc0cf50714ec0832314943304c0eb' not in {'21bdf5b51d0841bf80444e34538722a7', '930752e1793d4cc5a6be2b98f67b1ef1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '45791c252e0d4ba7afaa75c7d3cf6a83' in {'21bdf5b51d0841bf80444e34538722a7', '399bc0cf50714ec0832314943304c0eb', '45791c252e0d4ba7afaa75c7d3cf6a83', '930752e1793d4cc5a6be2b98f67b1ef1'}
```

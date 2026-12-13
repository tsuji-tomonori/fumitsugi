# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '2fe2d24d0fed4b05aea6531a74c0fb20' in {'2fe2d24d0fed4b05aea6531a74c0fb20', 'dd78712f3eae42e681b23dc0dded7932'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ced2916afb4449089a332ca49d129d1d' not in {'2fe2d24d0fed4b05aea6531a74c0fb20', 'dd78712f3eae42e681b23dc0dded7932'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '2fe2d24d0fed4b05aea6531a74c0fb20' not in {'96f0b948b1694f5a9da58000cd63f506', 'dd78712f3eae42e681b23dc0dded7932'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ced2916afb4449089a332ca49d129d1d' in {'2fe2d24d0fed4b05aea6531a74c0fb20', '96f0b948b1694f5a9da58000cd63f506', 'ced2916afb4449089a332ca49d129d1d', 'dd78712f3eae42e681b23dc0dded7932'}
```

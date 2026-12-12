# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '92332b297ace406cb00ea3fd7e0aa696' in {'308831529e874a1387c1eb27578af8dd', '92332b297ace406cb00ea3fd7e0aa696'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c01dbf3941544d9eb69aa03174c4a24e' not in {'308831529e874a1387c1eb27578af8dd', '92332b297ace406cb00ea3fd7e0aa696'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '92332b297ace406cb00ea3fd7e0aa696' not in {'308831529e874a1387c1eb27578af8dd', '3c657f5e4a0a44d8ab583e30864ac3cf'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c01dbf3941544d9eb69aa03174c4a24e' in {'308831529e874a1387c1eb27578af8dd', '3c657f5e4a0a44d8ab583e30864ac3cf', '92332b297ace406cb00ea3fd7e0aa696', 'c01dbf3941544d9eb69aa03174c4a24e'}
```

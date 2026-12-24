# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '2810dc03e3184cb5b9f9f6b176e758cf' in {'2810dc03e3184cb5b9f9f6b176e758cf', 'b47c90e21c374677aa2d3e0761ec8462'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ad22839dc6b04c619796ecfe5de4d655' not in {'2810dc03e3184cb5b9f9f6b176e758cf', 'b47c90e21c374677aa2d3e0761ec8462'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '2810dc03e3184cb5b9f9f6b176e758cf' not in {'2399631e7c3f49848864f596f5836d9b', 'b47c90e21c374677aa2d3e0761ec8462'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ad22839dc6b04c619796ecfe5de4d655' in {'2399631e7c3f49848864f596f5836d9b', '2810dc03e3184cb5b9f9f6b176e758cf', 'ad22839dc6b04c619796ecfe5de4d655', 'b47c90e21c374677aa2d3e0761ec8462'}
```

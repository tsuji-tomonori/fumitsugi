# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bad744b6984748d7a16ff83dbf5bae5d' in {'36724a9fcb8c43bf8a2ffc3d5159dfaa', 'bad744b6984748d7a16ff83dbf5bae5d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b7fe75f5ca114278b643892bbc3957b9' not in {'36724a9fcb8c43bf8a2ffc3d5159dfaa', 'bad744b6984748d7a16ff83dbf5bae5d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bad744b6984748d7a16ff83dbf5bae5d' not in {'36724a9fcb8c43bf8a2ffc3d5159dfaa', '41ec2b375a17434a915b84214c9f8a52'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b7fe75f5ca114278b643892bbc3957b9' in {'36724a9fcb8c43bf8a2ffc3d5159dfaa', '41ec2b375a17434a915b84214c9f8a52', 'b7fe75f5ca114278b643892bbc3957b9', 'bad744b6984748d7a16ff83dbf5bae5d'}
```

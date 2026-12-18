# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ed112af5deef45a1b897a4bcfb766990' in {'d71b2809792d440cb4a36ecd45ee32fa', 'ed112af5deef45a1b897a4bcfb766990'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '84b3d24020674e94a330d2b8a24d5207' not in {'d71b2809792d440cb4a36ecd45ee32fa', 'ed112af5deef45a1b897a4bcfb766990'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ed112af5deef45a1b897a4bcfb766990' not in {'40e243c274f24ce8949aef055d0dae39', 'd71b2809792d440cb4a36ecd45ee32fa'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '84b3d24020674e94a330d2b8a24d5207' in {'40e243c274f24ce8949aef055d0dae39', '84b3d24020674e94a330d2b8a24d5207', 'd71b2809792d440cb4a36ecd45ee32fa', 'ed112af5deef45a1b897a4bcfb766990'}
```

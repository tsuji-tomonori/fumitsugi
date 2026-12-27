# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c1eea3a0483843b2bd6ab41991092c68' in {'3046b1cda5af45de88bdd6a80d0aae63', 'c1eea3a0483843b2bd6ab41991092c68'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e2678b0599a64e13b2c9d052cd8361bd' not in {'3046b1cda5af45de88bdd6a80d0aae63', 'c1eea3a0483843b2bd6ab41991092c68'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c1eea3a0483843b2bd6ab41991092c68' not in {'0ffbbcff73884a638e6461c3d1db19fd', '3046b1cda5af45de88bdd6a80d0aae63'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e2678b0599a64e13b2c9d052cd8361bd' in {'0ffbbcff73884a638e6461c3d1db19fd', '3046b1cda5af45de88bdd6a80d0aae63', 'c1eea3a0483843b2bd6ab41991092c68', 'e2678b0599a64e13b2c9d052cd8361bd'}
```

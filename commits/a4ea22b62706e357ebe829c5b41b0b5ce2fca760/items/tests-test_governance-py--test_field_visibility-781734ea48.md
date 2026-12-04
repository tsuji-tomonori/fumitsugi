# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '875782c0125848dca313104d94361b8b' in {'875782c0125848dca313104d94361b8b', 'd2fa659413cb4613b8457a1487bae37a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b3385ec3b1a3494f8cce7a493ff4d8bd' not in {'875782c0125848dca313104d94361b8b', 'd2fa659413cb4613b8457a1487bae37a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '875782c0125848dca313104d94361b8b' not in {'43d6e8ceae7d4d2a8c19a3dce1714a82', 'd2fa659413cb4613b8457a1487bae37a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b3385ec3b1a3494f8cce7a493ff4d8bd' in {'43d6e8ceae7d4d2a8c19a3dce1714a82', '875782c0125848dca313104d94361b8b', 'b3385ec3b1a3494f8cce7a493ff4d8bd', 'd2fa659413cb4613b8457a1487bae37a'}
```

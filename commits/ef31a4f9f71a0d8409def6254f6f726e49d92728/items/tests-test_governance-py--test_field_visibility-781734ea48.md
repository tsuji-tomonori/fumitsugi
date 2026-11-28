# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L23 project["id"] in {g["id"] for g in wiki.groups()} → '314a5ba1a59442b18ae62aa59a442d86' in {'314a5ba1a59442b18ae62aa59a442d86', 'dce8b45c02354559b35d52970ba3d938'}
L24 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b2a42fe4f81f48db88a07fca0523810e' not in {'314a5ba1a59442b18ae62aa59a442d86', 'dce8b45c02354559b35d52970ba3d938'}
L27 project["id"] not in {g["id"] for g in wiki.groups()} → '314a5ba1a59442b18ae62aa59a442d86' not in {'4c07deb93a904ce59d2d5dff663cdbc1', 'dce8b45c02354559b35d52970ba3d938'}
L29 tag["id"] in {g["id"] for g in wiki.groups()} → 'b2a42fe4f81f48db88a07fca0523810e' in {'314a5ba1a59442b18ae62aa59a442d86', '4c07deb93a904ce59d2d5dff663cdbc1', 'b2a42fe4f81f48db88a07fca0523810e', 'dce8b45c02354559b35d52970ba3d938'}
```

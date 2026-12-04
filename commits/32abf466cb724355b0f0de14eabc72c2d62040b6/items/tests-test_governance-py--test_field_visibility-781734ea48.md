# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f4b1a806f69a45488c7513c433975551' in {'80d91c1437b34e298e0e45ea407eb80f', 'f4b1a806f69a45488c7513c433975551'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9e51a5a88b0c42e09e062d0b684b1a22' not in {'80d91c1437b34e298e0e45ea407eb80f', 'f4b1a806f69a45488c7513c433975551'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f4b1a806f69a45488c7513c433975551' not in {'3a736cfc0605435dbfdfa9ec164bc873', '80d91c1437b34e298e0e45ea407eb80f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9e51a5a88b0c42e09e062d0b684b1a22' in {'3a736cfc0605435dbfdfa9ec164bc873', '80d91c1437b34e298e0e45ea407eb80f', '9e51a5a88b0c42e09e062d0b684b1a22', 'f4b1a806f69a45488c7513c433975551'}
```

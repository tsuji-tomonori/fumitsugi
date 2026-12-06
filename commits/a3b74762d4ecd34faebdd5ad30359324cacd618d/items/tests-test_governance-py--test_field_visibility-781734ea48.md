# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'af7b30dd16364d64a22d7fb21631c038' in {'a78f2fd484ca4046b25faf8a1c4a54bf', 'af7b30dd16364d64a22d7fb21631c038'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '3bc3b70c4aed4058b26e01bc327ba038' not in {'a78f2fd484ca4046b25faf8a1c4a54bf', 'af7b30dd16364d64a22d7fb21631c038'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'af7b30dd16364d64a22d7fb21631c038' not in {'99447e95f75c4edc905f7bafc7b14fe7', 'a78f2fd484ca4046b25faf8a1c4a54bf'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '3bc3b70c4aed4058b26e01bc327ba038' in {'3bc3b70c4aed4058b26e01bc327ba038', '99447e95f75c4edc905f7bafc7b14fe7', 'a78f2fd484ca4046b25faf8a1c4a54bf', 'af7b30dd16364d64a22d7fb21631c038'}
```

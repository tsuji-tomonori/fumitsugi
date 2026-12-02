# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6e5592ece3074f7099afcd89049bea1d' in {'6e5592ece3074f7099afcd89049bea1d', '75e5202d012444d79789ec49d8d12cd9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '8d83c1f90e224e369325d4c3bf72aec5' not in {'6e5592ece3074f7099afcd89049bea1d', '75e5202d012444d79789ec49d8d12cd9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6e5592ece3074f7099afcd89049bea1d' not in {'39972dab29164775a06f0fa530a9dc69', '75e5202d012444d79789ec49d8d12cd9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '8d83c1f90e224e369325d4c3bf72aec5' in {'39972dab29164775a06f0fa530a9dc69', '6e5592ece3074f7099afcd89049bea1d', '75e5202d012444d79789ec49d8d12cd9', '8d83c1f90e224e369325d4c3bf72aec5'}
```

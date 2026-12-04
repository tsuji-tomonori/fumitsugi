# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b0885a9a3f614485924e1615035a53f7' in {'2cb3a543b60f4c13ba67e24c09f30067', 'b0885a9a3f614485924e1615035a53f7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ce0dd5b725c74a099bde7240ed6a91d9' not in {'2cb3a543b60f4c13ba67e24c09f30067', 'b0885a9a3f614485924e1615035a53f7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b0885a9a3f614485924e1615035a53f7' not in {'2cb3a543b60f4c13ba67e24c09f30067', '561e0e172c5943029c574922674c0b0d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ce0dd5b725c74a099bde7240ed6a91d9' in {'2cb3a543b60f4c13ba67e24c09f30067', '561e0e172c5943029c574922674c0b0d', 'b0885a9a3f614485924e1615035a53f7', 'ce0dd5b725c74a099bde7240ed6a91d9'}
```

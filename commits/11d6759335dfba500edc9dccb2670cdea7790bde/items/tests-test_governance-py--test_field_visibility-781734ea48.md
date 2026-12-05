# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'dbb5e6eaa2074beda1a1789120e4bd37' in {'dbb5e6eaa2074beda1a1789120e4bd37', 'ee1d6559e8274c11b08b1bb5ba93f729'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7aad936ee2be49128d1cb957c1f528f5' not in {'dbb5e6eaa2074beda1a1789120e4bd37', 'ee1d6559e8274c11b08b1bb5ba93f729'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'dbb5e6eaa2074beda1a1789120e4bd37' not in {'bd00bdd16fa64e5a87f622674ca5f97a', 'ee1d6559e8274c11b08b1bb5ba93f729'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7aad936ee2be49128d1cb957c1f528f5' in {'7aad936ee2be49128d1cb957c1f528f5', 'bd00bdd16fa64e5a87f622674ca5f97a', 'dbb5e6eaa2074beda1a1789120e4bd37', 'ee1d6559e8274c11b08b1bb5ba93f729'}
```

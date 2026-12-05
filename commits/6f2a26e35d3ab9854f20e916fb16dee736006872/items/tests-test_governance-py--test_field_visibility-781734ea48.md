# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e5d8ea9530bc4008ad8f38cd304c403b' in {'7a044edb31dd441f9a7c5ab29ddb4d88', 'e5d8ea9530bc4008ad8f38cd304c403b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd7d9a794f4034c9c99a234e3befb94a8' not in {'7a044edb31dd441f9a7c5ab29ddb4d88', 'e5d8ea9530bc4008ad8f38cd304c403b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e5d8ea9530bc4008ad8f38cd304c403b' not in {'3898a0715bcf41cf911a751d0efc770f', '7a044edb31dd441f9a7c5ab29ddb4d88'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd7d9a794f4034c9c99a234e3befb94a8' in {'3898a0715bcf41cf911a751d0efc770f', '7a044edb31dd441f9a7c5ab29ddb4d88', 'd7d9a794f4034c9c99a234e3befb94a8', 'e5d8ea9530bc4008ad8f38cd304c403b'}
```

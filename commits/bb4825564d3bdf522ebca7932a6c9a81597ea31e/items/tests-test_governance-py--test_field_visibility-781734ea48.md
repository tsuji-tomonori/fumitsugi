# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7608810dd2024b84baaf5d67942c1f94' in {'7608810dd2024b84baaf5d67942c1f94', 'ae6c035baa3f4627a13b48318d3a0a89'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '98aa540618084e9691211248db15998d' not in {'7608810dd2024b84baaf5d67942c1f94', 'ae6c035baa3f4627a13b48318d3a0a89'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7608810dd2024b84baaf5d67942c1f94' not in {'ae6c035baa3f4627a13b48318d3a0a89', 'b5386ac65bc148879b9435bb41675577'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '98aa540618084e9691211248db15998d' in {'7608810dd2024b84baaf5d67942c1f94', '98aa540618084e9691211248db15998d', 'ae6c035baa3f4627a13b48318d3a0a89', 'b5386ac65bc148879b9435bb41675577'}
```

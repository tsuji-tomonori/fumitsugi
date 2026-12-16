# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '038f2cc885384dd78e00cc174fd92d5e' in {'038f2cc885384dd78e00cc174fd92d5e', '79239c07993b438eb8996c8b49394dd8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '2c29bf7078964976b00162630015f2fc' not in {'038f2cc885384dd78e00cc174fd92d5e', '79239c07993b438eb8996c8b49394dd8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '038f2cc885384dd78e00cc174fd92d5e' not in {'79239c07993b438eb8996c8b49394dd8', 'eac673d0397b4d228de0c8eac74cc341'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '2c29bf7078964976b00162630015f2fc' in {'038f2cc885384dd78e00cc174fd92d5e', '2c29bf7078964976b00162630015f2fc', '79239c07993b438eb8996c8b49394dd8', 'eac673d0397b4d228de0c8eac74cc341'}
```

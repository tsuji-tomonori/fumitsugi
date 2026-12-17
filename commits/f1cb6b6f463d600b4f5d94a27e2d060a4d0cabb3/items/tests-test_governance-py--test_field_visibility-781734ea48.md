# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e58e619b111a4782804a4f251c5be803' in {'4d27dba0ac864cb1af1c11b74ac8aa03', 'e58e619b111a4782804a4f251c5be803'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f4e60ff1d9374e2d9c2bde0579ba9162' not in {'4d27dba0ac864cb1af1c11b74ac8aa03', 'e58e619b111a4782804a4f251c5be803'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e58e619b111a4782804a4f251c5be803' not in {'4d27dba0ac864cb1af1c11b74ac8aa03', 'd5898594537943aa99188307ef9b0442'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f4e60ff1d9374e2d9c2bde0579ba9162' in {'4d27dba0ac864cb1af1c11b74ac8aa03', 'd5898594537943aa99188307ef9b0442', 'e58e619b111a4782804a4f251c5be803', 'f4e60ff1d9374e2d9c2bde0579ba9162'}
```

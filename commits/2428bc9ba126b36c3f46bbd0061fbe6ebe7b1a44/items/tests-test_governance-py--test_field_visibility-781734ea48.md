# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'dcf082789c0d4dc7b25b2c5b80c173c7' in {'9f29cf28677e454689dde7f595146eab', 'dcf082789c0d4dc7b25b2c5b80c173c7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4643fd7e192a44febf9cf4fc32154864' not in {'9f29cf28677e454689dde7f595146eab', 'dcf082789c0d4dc7b25b2c5b80c173c7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'dcf082789c0d4dc7b25b2c5b80c173c7' not in {'9f29cf28677e454689dde7f595146eab', 'ec957822fee54d59827255ffb748bfac'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4643fd7e192a44febf9cf4fc32154864' in {'4643fd7e192a44febf9cf4fc32154864', '9f29cf28677e454689dde7f595146eab', 'dcf082789c0d4dc7b25b2c5b80c173c7', 'ec957822fee54d59827255ffb748bfac'}
```

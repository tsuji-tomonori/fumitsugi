# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b62df019e8284dc8b51cc61a282f2e42' in {'8771b6a6e2f84707902a4ccaa3c19dd3', 'b62df019e8284dc8b51cc61a282f2e42'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '876a6ff51ff0441d9ada8b697afbb5e9' not in {'8771b6a6e2f84707902a4ccaa3c19dd3', 'b62df019e8284dc8b51cc61a282f2e42'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b62df019e8284dc8b51cc61a282f2e42' not in {'39be94f4b80a4a3bad3fc9ff270c96e5', '8771b6a6e2f84707902a4ccaa3c19dd3'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '876a6ff51ff0441d9ada8b697afbb5e9' in {'39be94f4b80a4a3bad3fc9ff270c96e5', '876a6ff51ff0441d9ada8b697afbb5e9', '8771b6a6e2f84707902a4ccaa3c19dd3', 'b62df019e8284dc8b51cc61a282f2e42'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7cd2f3cfb2d648f4b6717800cc9e6b56' in {'7cd2f3cfb2d648f4b6717800cc9e6b56', 'a80395d375a14dc8b197a4f2971fa0c2'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5734a1cbcf3549b3b9c3ea6fa1ffc9e9' not in {'7cd2f3cfb2d648f4b6717800cc9e6b56', 'a80395d375a14dc8b197a4f2971fa0c2'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7cd2f3cfb2d648f4b6717800cc9e6b56' not in {'a80395d375a14dc8b197a4f2971fa0c2', 'f897c99217114e149a907238dd62e8a3'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5734a1cbcf3549b3b9c3ea6fa1ffc9e9' in {'5734a1cbcf3549b3b9c3ea6fa1ffc9e9', '7cd2f3cfb2d648f4b6717800cc9e6b56', 'a80395d375a14dc8b197a4f2971fa0c2', 'f897c99217114e149a907238dd62e8a3'}
```

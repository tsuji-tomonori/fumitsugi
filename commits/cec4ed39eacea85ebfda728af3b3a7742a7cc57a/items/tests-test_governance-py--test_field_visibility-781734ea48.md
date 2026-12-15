# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b5291168c32d471a8bbfe626779c7594' in {'b5291168c32d471a8bbfe626779c7594', 'e849a547b8da455ba1492e71625efae7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '2c50d06fab59468cb71fb2ecea49a67e' not in {'b5291168c32d471a8bbfe626779c7594', 'e849a547b8da455ba1492e71625efae7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b5291168c32d471a8bbfe626779c7594' not in {'1421c95b1cfa4e15b89d0dc69fb58470', 'e849a547b8da455ba1492e71625efae7'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '2c50d06fab59468cb71fb2ecea49a67e' in {'1421c95b1cfa4e15b89d0dc69fb58470', '2c50d06fab59468cb71fb2ecea49a67e', 'b5291168c32d471a8bbfe626779c7594', 'e849a547b8da455ba1492e71625efae7'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '11044e70b8cd43a0b424b8f954bd64a8' in {'11044e70b8cd43a0b424b8f954bd64a8', 'b6dd7f04e395453a9a0e4b45076ed792'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '26299baa32f04b10bc0e92a156739c93' not in {'11044e70b8cd43a0b424b8f954bd64a8', 'b6dd7f04e395453a9a0e4b45076ed792'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '11044e70b8cd43a0b424b8f954bd64a8' not in {'b6dd7f04e395453a9a0e4b45076ed792', 'e3e8fd9b6a9342cb913abd24dbfa8ba1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '26299baa32f04b10bc0e92a156739c93' in {'11044e70b8cd43a0b424b8f954bd64a8', '26299baa32f04b10bc0e92a156739c93', 'b6dd7f04e395453a9a0e4b45076ed792', 'e3e8fd9b6a9342cb913abd24dbfa8ba1'}
```

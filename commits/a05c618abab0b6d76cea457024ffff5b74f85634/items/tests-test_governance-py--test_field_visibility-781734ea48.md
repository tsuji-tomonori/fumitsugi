# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c25ebb48b3e44bf6af4a48a4b02b2314' in {'c25ebb48b3e44bf6af4a48a4b02b2314', 'e955be683727452fa55059b7dae925b1'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bcb3e9099c0f4f878300f2641a704a6e' not in {'c25ebb48b3e44bf6af4a48a4b02b2314', 'e955be683727452fa55059b7dae925b1'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c25ebb48b3e44bf6af4a48a4b02b2314' not in {'e955be683727452fa55059b7dae925b1', 'f945d0493d6d403c83388f34143a9f1f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bcb3e9099c0f4f878300f2641a704a6e' in {'bcb3e9099c0f4f878300f2641a704a6e', 'c25ebb48b3e44bf6af4a48a4b02b2314', 'e955be683727452fa55059b7dae925b1', 'f945d0493d6d403c83388f34143a9f1f'}
```

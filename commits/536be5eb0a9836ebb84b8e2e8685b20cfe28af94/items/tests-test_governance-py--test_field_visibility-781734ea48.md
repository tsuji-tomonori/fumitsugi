# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c77738ea5848430ea842819824d57197' in {'0007bb12c782441a9d1852601e03e565', 'c77738ea5848430ea842819824d57197'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0bdb6fadc7ed4d57b2acdfc732266665' not in {'0007bb12c782441a9d1852601e03e565', 'c77738ea5848430ea842819824d57197'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c77738ea5848430ea842819824d57197' not in {'0007bb12c782441a9d1852601e03e565', '6a4a597686e84d1aa4c6a0a526fb7d90'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0bdb6fadc7ed4d57b2acdfc732266665' in {'0007bb12c782441a9d1852601e03e565', '0bdb6fadc7ed4d57b2acdfc732266665', '6a4a597686e84d1aa4c6a0a526fb7d90', 'c77738ea5848430ea842819824d57197'}
```

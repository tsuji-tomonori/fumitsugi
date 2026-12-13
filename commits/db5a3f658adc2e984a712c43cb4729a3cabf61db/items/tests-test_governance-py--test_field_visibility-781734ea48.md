# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5f8d04b2560d4fd9bea78e4bce2753ed' in {'5f8d04b2560d4fd9bea78e4bce2753ed', 'f0c63ab41da546189eb94ece4b1e4a97'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e62e9951c02e4ed79b68d3cd517f09fa' not in {'5f8d04b2560d4fd9bea78e4bce2753ed', 'f0c63ab41da546189eb94ece4b1e4a97'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5f8d04b2560d4fd9bea78e4bce2753ed' not in {'66951bf2454b4b899cdb1344bbda583e', 'f0c63ab41da546189eb94ece4b1e4a97'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e62e9951c02e4ed79b68d3cd517f09fa' in {'5f8d04b2560d4fd9bea78e4bce2753ed', '66951bf2454b4b899cdb1344bbda583e', 'e62e9951c02e4ed79b68d3cd517f09fa', 'f0c63ab41da546189eb94ece4b1e4a97'}
```

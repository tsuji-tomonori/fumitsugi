# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3c8319b63dc4446f8250d85c800d616f' in {'0f97e2384cd44b108e72707f52642cfe', '3c8319b63dc4446f8250d85c800d616f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '496c6ee290f74bb888d51cb86f9947d3' not in {'0f97e2384cd44b108e72707f52642cfe', '3c8319b63dc4446f8250d85c800d616f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3c8319b63dc4446f8250d85c800d616f' not in {'0f97e2384cd44b108e72707f52642cfe', 'fef6b0746be74099845602e9d96e9698'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '496c6ee290f74bb888d51cb86f9947d3' in {'0f97e2384cd44b108e72707f52642cfe', '3c8319b63dc4446f8250d85c800d616f', '496c6ee290f74bb888d51cb86f9947d3', 'fef6b0746be74099845602e9d96e9698'}
```

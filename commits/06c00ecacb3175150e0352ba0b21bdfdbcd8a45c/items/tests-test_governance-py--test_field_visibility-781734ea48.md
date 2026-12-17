# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '633cd6f48f0e47a19534ef90c93f97c5' in {'633cd6f48f0e47a19534ef90c93f97c5', '6ce12d72635042a9bd6c6f9e9d8762df'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c7eec162da0348ec86e5b536f3350835' not in {'633cd6f48f0e47a19534ef90c93f97c5', '6ce12d72635042a9bd6c6f9e9d8762df'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '633cd6f48f0e47a19534ef90c93f97c5' not in {'32cd578d9aa746a7b1bc672d0e096e9e', '6ce12d72635042a9bd6c6f9e9d8762df'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c7eec162da0348ec86e5b536f3350835' in {'32cd578d9aa746a7b1bc672d0e096e9e', '633cd6f48f0e47a19534ef90c93f97c5', '6ce12d72635042a9bd6c6f9e9d8762df', 'c7eec162da0348ec86e5b536f3350835'}
```

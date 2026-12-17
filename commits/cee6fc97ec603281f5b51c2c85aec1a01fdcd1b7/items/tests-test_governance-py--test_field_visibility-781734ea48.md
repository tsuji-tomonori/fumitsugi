# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5ebf8974f1724182ae938ae1232a9096' in {'5ebf8974f1724182ae938ae1232a9096', 'cf34b29fb06a4d95b5e8572ed48e49bb'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c292c1e9096b48e1b7c43be0171d6e08' not in {'5ebf8974f1724182ae938ae1232a9096', 'cf34b29fb06a4d95b5e8572ed48e49bb'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5ebf8974f1724182ae938ae1232a9096' not in {'24f392eb77714ce2a937e8b985e73da2', 'cf34b29fb06a4d95b5e8572ed48e49bb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c292c1e9096b48e1b7c43be0171d6e08' in {'24f392eb77714ce2a937e8b985e73da2', '5ebf8974f1724182ae938ae1232a9096', 'c292c1e9096b48e1b7c43be0171d6e08', 'cf34b29fb06a4d95b5e8572ed48e49bb'}
```

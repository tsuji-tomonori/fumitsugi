# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '68a9bbb0161b4251a665fa556995ff3b' in {'68a9bbb0161b4251a665fa556995ff3b', 'b59e83c609824f01af0da80bdc567623'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '49269988c66b42509264c873da593d12' not in {'68a9bbb0161b4251a665fa556995ff3b', 'b59e83c609824f01af0da80bdc567623'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '68a9bbb0161b4251a665fa556995ff3b' not in {'949f82cbf1144c34971d8b45979e9727', 'b59e83c609824f01af0da80bdc567623'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '49269988c66b42509264c873da593d12' in {'49269988c66b42509264c873da593d12', '68a9bbb0161b4251a665fa556995ff3b', '949f82cbf1144c34971d8b45979e9727', 'b59e83c609824f01af0da80bdc567623'}
```

# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e81ac297fc5743beb1e6dcbb38471508' in {'00739ae5fc644c26894975e6965c7f05', 'e81ac297fc5743beb1e6dcbb38471508'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4f1ce5aa68f64fd6b071ba81de64ef84' not in {'00739ae5fc644c26894975e6965c7f05', 'e81ac297fc5743beb1e6dcbb38471508'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e81ac297fc5743beb1e6dcbb38471508' not in {'00739ae5fc644c26894975e6965c7f05', 'c5d1f9c176de42bababbf6c815ffd409'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4f1ce5aa68f64fd6b071ba81de64ef84' in {'00739ae5fc644c26894975e6965c7f05', '4f1ce5aa68f64fd6b071ba81de64ef84', 'c5d1f9c176de42bababbf6c815ffd409', 'e81ac297fc5743beb1e6dcbb38471508'}
```

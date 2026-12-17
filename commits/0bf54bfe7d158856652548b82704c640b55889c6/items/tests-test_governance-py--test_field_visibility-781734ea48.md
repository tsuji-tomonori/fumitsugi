# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '859370e2e4a74a8fb345adaaa86a1bbf' in {'355f23e71d194510b64978ff5b2defd3', '859370e2e4a74a8fb345adaaa86a1bbf'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f1ae4077475341ff94c6bbb00280ea6e' not in {'355f23e71d194510b64978ff5b2defd3', '859370e2e4a74a8fb345adaaa86a1bbf'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '859370e2e4a74a8fb345adaaa86a1bbf' not in {'355f23e71d194510b64978ff5b2defd3', 'c6997167aeef4b41900cd652e616fef5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f1ae4077475341ff94c6bbb00280ea6e' in {'355f23e71d194510b64978ff5b2defd3', '859370e2e4a74a8fb345adaaa86a1bbf', 'c6997167aeef4b41900cd652e616fef5', 'f1ae4077475341ff94c6bbb00280ea6e'}
```

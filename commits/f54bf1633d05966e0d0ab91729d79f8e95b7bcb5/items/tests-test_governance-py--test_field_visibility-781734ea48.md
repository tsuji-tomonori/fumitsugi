# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b25b3b982a254a458902f395a27470e6' in {'8bfb9e0be39647779523af89f09c8381', 'b25b3b982a254a458902f395a27470e6'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '729d687512384806a6eb78a6cc033313' not in {'8bfb9e0be39647779523af89f09c8381', 'b25b3b982a254a458902f395a27470e6'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b25b3b982a254a458902f395a27470e6' not in {'4bc35948bfa441cb81676c8569b312d3', '8bfb9e0be39647779523af89f09c8381'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '729d687512384806a6eb78a6cc033313' in {'4bc35948bfa441cb81676c8569b312d3', '729d687512384806a6eb78a6cc033313', '8bfb9e0be39647779523af89f09c8381', 'b25b3b982a254a458902f395a27470e6'}
```

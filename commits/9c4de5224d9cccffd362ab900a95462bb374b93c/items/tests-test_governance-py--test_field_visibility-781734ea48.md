# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '24175c7baf2442eb8ee9d9110efbf390' in {'24175c7baf2442eb8ee9d9110efbf390', '6289c1daa5784ee58d505a594e283f6a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd49975eceb89491789b0bcb130a8d9c1' not in {'24175c7baf2442eb8ee9d9110efbf390', '6289c1daa5784ee58d505a594e283f6a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '24175c7baf2442eb8ee9d9110efbf390' not in {'6289c1daa5784ee58d505a594e283f6a', 'a70d9ce428e74ccc877018398f80119d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd49975eceb89491789b0bcb130a8d9c1' in {'24175c7baf2442eb8ee9d9110efbf390', '6289c1daa5784ee58d505a594e283f6a', 'a70d9ce428e74ccc877018398f80119d', 'd49975eceb89491789b0bcb130a8d9c1'}
```

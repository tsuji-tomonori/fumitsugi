# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c1f7f958e24e4f03aa448e60120108b3' in {'c1f7f958e24e4f03aa448e60120108b3', 'f47b090f92254d59ae355ebf60395afe'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bad735f72554448aa4cadea479c53edb' not in {'c1f7f958e24e4f03aa448e60120108b3', 'f47b090f92254d59ae355ebf60395afe'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c1f7f958e24e4f03aa448e60120108b3' not in {'74f21afddf074486a6e37314a1e10c0c', 'f47b090f92254d59ae355ebf60395afe'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bad735f72554448aa4cadea479c53edb' in {'74f21afddf074486a6e37314a1e10c0c', 'bad735f72554448aa4cadea479c53edb', 'c1f7f958e24e4f03aa448e60120108b3', 'f47b090f92254d59ae355ebf60395afe'}
```

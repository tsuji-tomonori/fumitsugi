# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '025353cb7fe14a00abe3916ab948ccda' in {'025353cb7fe14a00abe3916ab948ccda', '11550f8e70d1471397424714516acf6b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6c9835107d8d4e448cb641408e7098cb' not in {'025353cb7fe14a00abe3916ab948ccda', '11550f8e70d1471397424714516acf6b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '025353cb7fe14a00abe3916ab948ccda' not in {'11550f8e70d1471397424714516acf6b', '9d7eea84e60e4154b542f0851af23586'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6c9835107d8d4e448cb641408e7098cb' in {'025353cb7fe14a00abe3916ab948ccda', '11550f8e70d1471397424714516acf6b', '6c9835107d8d4e448cb641408e7098cb', '9d7eea84e60e4154b542f0851af23586'}
```

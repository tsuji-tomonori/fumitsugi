# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '046cb6b73915477c9a178f248700bd06' in {'046cb6b73915477c9a178f248700bd06', 'd5859041a153421dba65f00c7a7c530f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a8413191fbc94566bbdcb5f4b1284ab9' not in {'046cb6b73915477c9a178f248700bd06', 'd5859041a153421dba65f00c7a7c530f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '046cb6b73915477c9a178f248700bd06' not in {'8e100dd871a841d59552f549acff2e6a', 'd5859041a153421dba65f00c7a7c530f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a8413191fbc94566bbdcb5f4b1284ab9' in {'046cb6b73915477c9a178f248700bd06', '8e100dd871a841d59552f549acff2e6a', 'a8413191fbc94566bbdcb5f4b1284ab9', 'd5859041a153421dba65f00c7a7c530f'}
```

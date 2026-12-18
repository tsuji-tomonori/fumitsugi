# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '8139b0177270452bb6f5cdef6095c828' in {'6150f44d2c6c45cc996719647ed3a065', '8139b0177270452bb6f5cdef6095c828'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5b9c9ffc62b74f2da61c57535ee068c3' not in {'6150f44d2c6c45cc996719647ed3a065', '8139b0177270452bb6f5cdef6095c828'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '8139b0177270452bb6f5cdef6095c828' not in {'6150f44d2c6c45cc996719647ed3a065', '72cd132a53264165aaf076d896070a6b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5b9c9ffc62b74f2da61c57535ee068c3' in {'5b9c9ffc62b74f2da61c57535ee068c3', '6150f44d2c6c45cc996719647ed3a065', '72cd132a53264165aaf076d896070a6b', '8139b0177270452bb6f5cdef6095c828'}
```

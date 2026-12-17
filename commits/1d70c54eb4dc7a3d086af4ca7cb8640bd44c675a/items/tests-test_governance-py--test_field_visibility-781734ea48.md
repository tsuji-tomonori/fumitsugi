# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e4996f83bd654c618ccfe62aa25838c7' in {'7bad7baf7e55482a80ff236930cf2c2a', 'e4996f83bd654c618ccfe62aa25838c7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '496831d1d6ce41ad9722a58527ad1828' not in {'7bad7baf7e55482a80ff236930cf2c2a', 'e4996f83bd654c618ccfe62aa25838c7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e4996f83bd654c618ccfe62aa25838c7' not in {'3ca26c373c52443e8276613ac10bd755', '7bad7baf7e55482a80ff236930cf2c2a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '496831d1d6ce41ad9722a58527ad1828' in {'3ca26c373c52443e8276613ac10bd755', '496831d1d6ce41ad9722a58527ad1828', '7bad7baf7e55482a80ff236930cf2c2a', 'e4996f83bd654c618ccfe62aa25838c7'}
```

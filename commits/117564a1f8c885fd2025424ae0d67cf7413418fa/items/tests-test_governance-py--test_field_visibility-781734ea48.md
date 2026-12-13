# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '441090c874de421388f1747a31073569' in {'0b8738e424fa4280aa7629df23390aef', '441090c874de421388f1747a31073569'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '18eef9fdee5d4b05aa92b2ef6a0c12f3' not in {'0b8738e424fa4280aa7629df23390aef', '441090c874de421388f1747a31073569'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '441090c874de421388f1747a31073569' not in {'0b8738e424fa4280aa7629df23390aef', '83217a7198f54fe3b2a013a5844a9d3c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '18eef9fdee5d4b05aa92b2ef6a0c12f3' in {'0b8738e424fa4280aa7629df23390aef', '18eef9fdee5d4b05aa92b2ef6a0c12f3', '441090c874de421388f1747a31073569', '83217a7198f54fe3b2a013a5844a9d3c'}
```

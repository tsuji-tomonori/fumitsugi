# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '91cbb99287b6464198ff09c88960257a' in {'91cbb99287b6464198ff09c88960257a', 'b0f1e74fd14f4375a82c6878b489adca'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a53f08a8735d459d824d86adf7c4d852' not in {'91cbb99287b6464198ff09c88960257a', 'b0f1e74fd14f4375a82c6878b489adca'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '91cbb99287b6464198ff09c88960257a' not in {'b0f1e74fd14f4375a82c6878b489adca', 'b5b19f861a35453481b5cfffa71c342c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a53f08a8735d459d824d86adf7c4d852' in {'91cbb99287b6464198ff09c88960257a', 'a53f08a8735d459d824d86adf7c4d852', 'b0f1e74fd14f4375a82c6878b489adca', 'b5b19f861a35453481b5cfffa71c342c'}
```

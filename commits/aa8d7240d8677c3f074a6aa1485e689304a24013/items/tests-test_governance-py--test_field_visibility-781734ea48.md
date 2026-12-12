# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '53461751d84649fea824e4a2468933f7' in {'53461751d84649fea824e4a2468933f7', 'ee81afae43cc46a699f1333d220bdfde'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd9436defc11a47eab318534368576f55' not in {'53461751d84649fea824e4a2468933f7', 'ee81afae43cc46a699f1333d220bdfde'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '53461751d84649fea824e4a2468933f7' not in {'2d090485846a4b409099fbb67a4c16d8', 'ee81afae43cc46a699f1333d220bdfde'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd9436defc11a47eab318534368576f55' in {'2d090485846a4b409099fbb67a4c16d8', '53461751d84649fea824e4a2468933f7', 'd9436defc11a47eab318534368576f55', 'ee81afae43cc46a699f1333d220bdfde'}
```

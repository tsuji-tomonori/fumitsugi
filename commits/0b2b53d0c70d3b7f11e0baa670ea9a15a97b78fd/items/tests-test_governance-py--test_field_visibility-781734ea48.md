# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6621fa1bf3bc44d7a2c37371791092e7' in {'6621fa1bf3bc44d7a2c37371791092e7', '73956825f7f14739bfa1a64a23d27f1a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '86ade12ec5934de78fcc7971c44987cf' not in {'6621fa1bf3bc44d7a2c37371791092e7', '73956825f7f14739bfa1a64a23d27f1a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6621fa1bf3bc44d7a2c37371791092e7' not in {'3f69b0d060544e598cf7e7641119c9d1', '73956825f7f14739bfa1a64a23d27f1a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '86ade12ec5934de78fcc7971c44987cf' in {'3f69b0d060544e598cf7e7641119c9d1', '6621fa1bf3bc44d7a2c37371791092e7', '73956825f7f14739bfa1a64a23d27f1a', '86ade12ec5934de78fcc7971c44987cf'}
```

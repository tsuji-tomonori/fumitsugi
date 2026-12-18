# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3c365e0f3d8740c89ab314e76cd7112b' in {'3c365e0f3d8740c89ab314e76cd7112b', '57234434468d4fe78b0ba7603a05cd1e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd2d0b1b9771641998082c2c8b871d8f9' not in {'3c365e0f3d8740c89ab314e76cd7112b', '57234434468d4fe78b0ba7603a05cd1e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3c365e0f3d8740c89ab314e76cd7112b' not in {'57234434468d4fe78b0ba7603a05cd1e', 'e88512c26bc747f9a3f00f8cf3aac6a2'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd2d0b1b9771641998082c2c8b871d8f9' in {'3c365e0f3d8740c89ab314e76cd7112b', '57234434468d4fe78b0ba7603a05cd1e', 'd2d0b1b9771641998082c2c8b871d8f9', 'e88512c26bc747f9a3f00f8cf3aac6a2'}
```

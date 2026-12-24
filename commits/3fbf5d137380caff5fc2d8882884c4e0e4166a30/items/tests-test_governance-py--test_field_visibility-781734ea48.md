# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '9c14762cac4d41978208479a8052dd35' in {'35955e061ab44e128b533aaf7dcd84f9', '9c14762cac4d41978208479a8052dd35'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '24c530d07349477e952ddd07c26078f2' not in {'35955e061ab44e128b533aaf7dcd84f9', '9c14762cac4d41978208479a8052dd35'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '9c14762cac4d41978208479a8052dd35' not in {'35955e061ab44e128b533aaf7dcd84f9', '77df9fe5746c409fae07514f1ab8e55b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '24c530d07349477e952ddd07c26078f2' in {'24c530d07349477e952ddd07c26078f2', '35955e061ab44e128b533aaf7dcd84f9', '77df9fe5746c409fae07514f1ab8e55b', '9c14762cac4d41978208479a8052dd35'}
```

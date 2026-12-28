# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'eaad45fdd96d40618a41e59148cbee57' in {'eaad45fdd96d40618a41e59148cbee57', 'fc5241e9512c475dbf966fc3b80bf8ee'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6c970672c9684130a7562bcc78101aa8' not in {'eaad45fdd96d40618a41e59148cbee57', 'fc5241e9512c475dbf966fc3b80bf8ee'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'eaad45fdd96d40618a41e59148cbee57' not in {'f8555d714a0b46ba983ed92eed8208b2', 'fc5241e9512c475dbf966fc3b80bf8ee'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6c970672c9684130a7562bcc78101aa8' in {'6c970672c9684130a7562bcc78101aa8', 'eaad45fdd96d40618a41e59148cbee57', 'f8555d714a0b46ba983ed92eed8208b2', 'fc5241e9512c475dbf966fc3b80bf8ee'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

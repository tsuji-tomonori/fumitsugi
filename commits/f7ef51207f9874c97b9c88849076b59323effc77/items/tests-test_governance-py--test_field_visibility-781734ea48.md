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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '4eda1c7c8596494ebc3c1207ff6d69fb' in {'4eda1c7c8596494ebc3c1207ff6d69fb', '8737fe41095645f1a05a286f0332ff92'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7d24ce69de644b6387ff12520a05f8a6' not in {'4eda1c7c8596494ebc3c1207ff6d69fb', '8737fe41095645f1a05a286f0332ff92'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '4eda1c7c8596494ebc3c1207ff6d69fb' not in {'8737fe41095645f1a05a286f0332ff92', 'a5c36ec61b80411084caa6254704f2d9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7d24ce69de644b6387ff12520a05f8a6' in {'4eda1c7c8596494ebc3c1207ff6d69fb', '7d24ce69de644b6387ff12520a05f8a6', '8737fe41095645f1a05a286f0332ff92', 'a5c36ec61b80411084caa6254704f2d9'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```

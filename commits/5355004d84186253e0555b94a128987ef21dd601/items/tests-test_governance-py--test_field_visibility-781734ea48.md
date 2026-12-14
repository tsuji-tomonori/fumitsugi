# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3b5a5c0df12f4b3ea925297e55122e39' in {'0ddb393cde8e43e985728c2571c04ad6', '3b5a5c0df12f4b3ea925297e55122e39'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4aad59e39576457eafab56efbbf095f9' not in {'0ddb393cde8e43e985728c2571c04ad6', '3b5a5c0df12f4b3ea925297e55122e39'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3b5a5c0df12f4b3ea925297e55122e39' not in {'0ddb393cde8e43e985728c2571c04ad6', 'e998ae93235540ef9d06579ea37b9db2'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4aad59e39576457eafab56efbbf095f9' in {'0ddb393cde8e43e985728c2571c04ad6', '3b5a5c0df12f4b3ea925297e55122e39', '4aad59e39576457eafab56efbbf095f9', 'e998ae93235540ef9d06579ea37b9db2'}
```

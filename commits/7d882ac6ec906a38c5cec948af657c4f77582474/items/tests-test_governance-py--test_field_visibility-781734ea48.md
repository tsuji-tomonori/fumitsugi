# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f6ad33e8acaf41ed9f01990f89212fad' in {'6cbe3ad0649c43c69af4c9ff4e2e796f', 'f6ad33e8acaf41ed9f01990f89212fad'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '71e676ab3a204c02b03fee1eba8fd59c' not in {'6cbe3ad0649c43c69af4c9ff4e2e796f', 'f6ad33e8acaf41ed9f01990f89212fad'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f6ad33e8acaf41ed9f01990f89212fad' not in {'0beaeb96593d4e55adbf69d3f77d0063', '6cbe3ad0649c43c69af4c9ff4e2e796f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '71e676ab3a204c02b03fee1eba8fd59c' in {'0beaeb96593d4e55adbf69d3f77d0063', '6cbe3ad0649c43c69af4c9ff4e2e796f', '71e676ab3a204c02b03fee1eba8fd59c', 'f6ad33e8acaf41ed9f01990f89212fad'}
```

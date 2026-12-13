# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5cab8f3100c9486080d57d00e9e93678' in {'5cab8f3100c9486080d57d00e9e93678', '8a72f61eb0b542e08242b4d099a0a0a6'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7acc77257d7646aba8ff116ab33d0f3e' not in {'5cab8f3100c9486080d57d00e9e93678', '8a72f61eb0b542e08242b4d099a0a0a6'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5cab8f3100c9486080d57d00e9e93678' not in {'8a72f61eb0b542e08242b4d099a0a0a6', '9380e4efb34c412aa1fcd76b980775f5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7acc77257d7646aba8ff116ab33d0f3e' in {'5cab8f3100c9486080d57d00e9e93678', '7acc77257d7646aba8ff116ab33d0f3e', '8a72f61eb0b542e08242b4d099a0a0a6', '9380e4efb34c412aa1fcd76b980775f5'}
```

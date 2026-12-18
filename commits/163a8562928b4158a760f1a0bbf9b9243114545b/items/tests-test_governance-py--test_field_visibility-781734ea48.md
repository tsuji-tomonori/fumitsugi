# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ff772d2721274cd0958953cb94073966' in {'b838d59bcd4444de8faaccbd378bceca', 'ff772d2721274cd0958953cb94073966'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'da61d43f7c91419992edcaf95340195d' not in {'b838d59bcd4444de8faaccbd378bceca', 'ff772d2721274cd0958953cb94073966'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ff772d2721274cd0958953cb94073966' not in {'a3e56c0373114d6fa324308942f8611e', 'b838d59bcd4444de8faaccbd378bceca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'da61d43f7c91419992edcaf95340195d' in {'a3e56c0373114d6fa324308942f8611e', 'b838d59bcd4444de8faaccbd378bceca', 'da61d43f7c91419992edcaf95340195d', 'ff772d2721274cd0958953cb94073966'}
```

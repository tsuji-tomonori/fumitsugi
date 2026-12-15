# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7e81907d79d942b9b780467e65cd973a' in {'7e81907d79d942b9b780467e65cd973a', '9b46b3ad18da4f63adbb2ba8c6e6acc3'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '18e983729bf94681accdf2878dccfea9' not in {'7e81907d79d942b9b780467e65cd973a', '9b46b3ad18da4f63adbb2ba8c6e6acc3'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7e81907d79d942b9b780467e65cd973a' not in {'2ab4d35c043c42af94700356df5beb87', '9b46b3ad18da4f63adbb2ba8c6e6acc3'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '18e983729bf94681accdf2878dccfea9' in {'18e983729bf94681accdf2878dccfea9', '2ab4d35c043c42af94700356df5beb87', '7e81907d79d942b9b780467e65cd973a', '9b46b3ad18da4f63adbb2ba8c6e6acc3'}
```

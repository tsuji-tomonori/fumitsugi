# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a74c1bded64c47289796591f3cfac3c8' in {'a74c1bded64c47289796591f3cfac3c8', 'cff29ca409f245a6966335eba211fb1e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4b8d46927e3b4c2083abccb55a5d0ad8' not in {'a74c1bded64c47289796591f3cfac3c8', 'cff29ca409f245a6966335eba211fb1e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a74c1bded64c47289796591f3cfac3c8' not in {'03584e087d36412ababa894f84af5773', 'cff29ca409f245a6966335eba211fb1e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4b8d46927e3b4c2083abccb55a5d0ad8' in {'03584e087d36412ababa894f84af5773', '4b8d46927e3b4c2083abccb55a5d0ad8', 'a74c1bded64c47289796591f3cfac3c8', 'cff29ca409f245a6966335eba211fb1e'}
```

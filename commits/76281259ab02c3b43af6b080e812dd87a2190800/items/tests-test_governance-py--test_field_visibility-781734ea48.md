# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'feb44dd51d2944b18b9b008fc1817e41' in {'9fde4c29e8154f34b15108482dd42a14', 'feb44dd51d2944b18b9b008fc1817e41'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0d874950504e400e91dec2e8c5a9c995' not in {'9fde4c29e8154f34b15108482dd42a14', 'feb44dd51d2944b18b9b008fc1817e41'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'feb44dd51d2944b18b9b008fc1817e41' not in {'78aad5c9fbda4a9298f446f904fae229', '9fde4c29e8154f34b15108482dd42a14'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0d874950504e400e91dec2e8c5a9c995' in {'0d874950504e400e91dec2e8c5a9c995', '78aad5c9fbda4a9298f446f904fae229', '9fde4c29e8154f34b15108482dd42a14', 'feb44dd51d2944b18b9b008fc1817e41'}
```

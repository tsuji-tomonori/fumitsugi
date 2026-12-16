# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6ad550cc83864c2baeec58ed48a75576' in {'02449c271f66438c8d633a8d80b1fa86', '6ad550cc83864c2baeec58ed48a75576'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ad3dacc1104349358e61558405df2bef' not in {'02449c271f66438c8d633a8d80b1fa86', '6ad550cc83864c2baeec58ed48a75576'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6ad550cc83864c2baeec58ed48a75576' not in {'02449c271f66438c8d633a8d80b1fa86', 'fb3d8b9cd0974f0e8179b46dab51f530'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ad3dacc1104349358e61558405df2bef' in {'02449c271f66438c8d633a8d80b1fa86', '6ad550cc83864c2baeec58ed48a75576', 'ad3dacc1104349358e61558405df2bef', 'fb3d8b9cd0974f0e8179b46dab51f530'}
```

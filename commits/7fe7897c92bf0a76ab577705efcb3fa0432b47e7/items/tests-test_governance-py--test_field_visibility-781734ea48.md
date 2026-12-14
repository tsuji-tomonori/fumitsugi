# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '67467405f26147438b44ec712580b575' in {'4ddf5c06921f40bc84b395d0efc2a0cf', '67467405f26147438b44ec712580b575'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a6a4e2d4e5e848629c6dcdef60c1262e' not in {'4ddf5c06921f40bc84b395d0efc2a0cf', '67467405f26147438b44ec712580b575'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '67467405f26147438b44ec712580b575' not in {'4ddf5c06921f40bc84b395d0efc2a0cf', '88d45f11c3654383afb9d6112b559e6a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a6a4e2d4e5e848629c6dcdef60c1262e' in {'4ddf5c06921f40bc84b395d0efc2a0cf', '67467405f26147438b44ec712580b575', '88d45f11c3654383afb9d6112b559e6a', 'a6a4e2d4e5e848629c6dcdef60c1262e'}
```

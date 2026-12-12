# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '299a07914bae465fbfbc2d2709989fae' in {'299a07914bae465fbfbc2d2709989fae', '9ae6ddc0322e48e287c938b861faeeab'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '972d253af2dc48f88af53bc1561df764' not in {'299a07914bae465fbfbc2d2709989fae', '9ae6ddc0322e48e287c938b861faeeab'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '299a07914bae465fbfbc2d2709989fae' not in {'3dfaf3f9c1f54591b599b4b85f7eb543', '9ae6ddc0322e48e287c938b861faeeab'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '972d253af2dc48f88af53bc1561df764' in {'299a07914bae465fbfbc2d2709989fae', '3dfaf3f9c1f54591b599b4b85f7eb543', '972d253af2dc48f88af53bc1561df764', '9ae6ddc0322e48e287c938b861faeeab'}
```

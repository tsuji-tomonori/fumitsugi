# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5cf353ea82c549d787b0600af0fb5433' in {'5cf353ea82c549d787b0600af0fb5433', 'ddeb6ceeb4c84134b1d861727abe5f7e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e31e1e9970af45b1a374292512a1216e' not in {'5cf353ea82c549d787b0600af0fb5433', 'ddeb6ceeb4c84134b1d861727abe5f7e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5cf353ea82c549d787b0600af0fb5433' not in {'879b80d66f164392b78da3ce994cabbe', 'ddeb6ceeb4c84134b1d861727abe5f7e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e31e1e9970af45b1a374292512a1216e' in {'5cf353ea82c549d787b0600af0fb5433', '879b80d66f164392b78da3ce994cabbe', 'ddeb6ceeb4c84134b1d861727abe5f7e', 'e31e1e9970af45b1a374292512a1216e'}
```

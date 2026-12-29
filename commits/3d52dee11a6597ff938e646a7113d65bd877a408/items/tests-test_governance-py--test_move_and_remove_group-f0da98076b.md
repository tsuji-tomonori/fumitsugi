# 移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

検査項目 `tests/test_governance.py::test_move_and_remove_group`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
L627 initial["documents"] == [first["id"]] → ['be25febf202...34bb51ea56ca'] == ['be25febf202...34bb51ea56ca']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L635 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '0bd25...bd7e39'}, ...} == {'id': '0bd25...bd7e39'}, ...}
L636 wiki.row("group", project["id"])["parent"] == new["id"] → 'ef5a1b2ab172...be65b23bd7e39' == 'ef5a1b2ab172...be65b23bd7e39'
L637 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L638 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L649 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '6e334...': None}, ...} == {'id': '6e334...': None}, ...}
L650 wiki.db.get("group", old["id"]) is None → None is None
```

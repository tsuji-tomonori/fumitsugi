# 移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

検査項目 `tests/test_governance.py::test_move_and_remove_group`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
L565 initial["documents"] == [first["id"]] → ['f38e3666d88...bf2dce5e2a10'] == ['f38e3666d88...bf2dce5e2a10']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L573 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '09d3b...4429ab'}, ...} == {'id': '09d3b...4429ab'}, ...}
L574 wiki.row("group", project["id"])["parent"] == new["id"] → 'd628a8d54a41...c3129a74429ab' == 'd628a8d54a41...c3129a74429ab'
L575 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L576 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L587 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '6d92a...': None}, ...} == {'id': '6d92a...': None}, ...}
L588 wiki.db.get("group", old["id"]) is None → None is None
```

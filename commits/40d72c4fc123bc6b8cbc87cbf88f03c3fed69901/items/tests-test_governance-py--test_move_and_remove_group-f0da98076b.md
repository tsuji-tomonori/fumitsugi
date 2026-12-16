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
L526 initial["documents"] == [first["id"]] → ['c7416e61537...5c4d7a15e854'] == ['c7416e61537...5c4d7a15e854']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L534 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '98d29...097e3a'}, ...} == {'id': '98d29...097e3a'}, ...}
L535 wiki.row("group", project["id"])["parent"] == new["id"] → '4ea722eaeac8...7dc5920097e3a' == '4ea722eaeac8...7dc5920097e3a'
L536 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L537 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L548 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '9b754...': None}, ...} == {'id': '9b754...': None}, ...}
L549 wiki.db.get("group", old["id"]) is None → None is None
```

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
L447 initial["documents"] == [first["id"]] → ['ea652076d4a...7374f96f4378'] == ['ea652076d4a...7374f96f4378']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L455 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '3ccfe...344e9a'}, ...} == {'id': '3ccfe...344e9a'}, ...}
L456 wiki.row("group", project["id"])["parent"] == new["id"] → '65f58c4c0f5a...1e2651f344e9a' == '65f58c4c0f5a...1e2651f344e9a'
L457 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L458 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L469 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '14881...': None}, ...} == {'id': '14881...': None}, ...}
L470 wiki.db.get("group", old["id"]) is None → None is None
```

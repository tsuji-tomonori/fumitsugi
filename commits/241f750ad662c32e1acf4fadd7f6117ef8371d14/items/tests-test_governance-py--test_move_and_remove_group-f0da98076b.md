# 移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

検査項目 `tests/test_governance.py::test_move_and_remove_group`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
L411 initial["documents"] == [first["id"]] → ['5ba515e23b7...02c79bad62a5'] == ['5ba515e23b7...02c79bad62a5']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L419 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': 'e3d3f...12321b'}, ...} == {'id': 'e3d3f...12321b'}, ...}
L420 wiki.row("group", project["id"])["parent"] == new["id"] → 'e5009417b18e...1d2796312321b' == 'e5009417b18e...1d2796312321b'
L421 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L422 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L433 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': 'bc382...': None}, ...} == {'id': 'bc382...': None}, ...}
L434 wiki.db.get("group", old["id"]) is None → None is None
```

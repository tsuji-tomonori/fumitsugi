# 移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

検査項目 `tests/test_governance.py::test_move_and_remove_group`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
L411 initial["documents"] == [first["id"]] → ['0d414de5167...af11e36a291d'] == ['0d414de5167...af11e36a291d']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L419 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': 'bcba4...5155b6'}, ...} == {'id': 'bcba4...5155b6'}, ...}
L420 wiki.row("group", project["id"])["parent"] == new["id"] → '0c405d15e6c7...47e06e85155b6' == '0c405d15e6c7...47e06e85155b6'
L421 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L422 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L433 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': 'dddfc...': None}, ...} == {'id': 'dddfc...': None}, ...}
L434 wiki.db.get("group", old["id"]) is None → None is None
```

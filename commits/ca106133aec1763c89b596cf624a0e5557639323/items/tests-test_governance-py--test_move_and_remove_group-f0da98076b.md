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
L451 initial["documents"] == [first["id"]] → ['459bdb03d56...5fd18e7a0af7'] == ['459bdb03d56...5fd18e7a0af7']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L459 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': 'da44f...cc7e27'}, ...} == {'id': 'da44f...cc7e27'}, ...}
L460 wiki.row("group", project["id"])["parent"] == new["id"] → '84a4137088dc...31f924bcc7e27' == '84a4137088dc...31f924bcc7e27'
L461 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L462 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L473 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '8d130...': None}, ...} == {'id': '8d130...': None}, ...}
L474 wiki.db.get("group", old["id"]) is None → None is None
```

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
L565 initial["documents"] == [first["id"]] → ['42579e7b3d6...97dd72ae0e37'] == ['42579e7b3d6...97dd72ae0e37']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L573 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': 'cdf47...3d7b1a'}, ...} == {'id': 'cdf47...3d7b1a'}, ...}
L574 wiki.row("group", project["id"])["parent"] == new["id"] → '9145d294d140...9662f0b3d7b1a' == '9145d294d140...9662f0b3d7b1a'
L575 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L576 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L587 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': 'db599...': None}, ...} == {'id': 'db599...': None}, ...}
L588 wiki.db.get("group", old["id"]) is None → None is None
```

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
L459 initial["documents"] == [first["id"]] → ['9c898b0ebe6...46565495188b'] == ['9c898b0ebe6...46565495188b']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L467 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '109b2...13f92e'}, ...} == {'id': '109b2...13f92e'}, ...}
L468 wiki.row("group", project["id"])["parent"] == new["id"] → 'b65c276b4829...07238f713f92e' == 'b65c276b4829...07238f713f92e'
L469 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L470 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L481 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '6a28a...': None}, ...} == {'id': '6a28a...': None}, ...}
L482 wiki.db.get("group", old["id"]) is None → None is None
```

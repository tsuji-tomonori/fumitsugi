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
L507 initial["documents"] == [first["id"]] → ['b460c6930b9...1825a1961359'] == ['b460c6930b9...1825a1961359']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L515 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '5a01e...11cb76'}, ...} == {'id': '5a01e...11cb76'}, ...}
L516 wiki.row("group", project["id"])["parent"] == new["id"] → '5539cf4676b7...ae7c60711cb76' == '5539cf4676b7...ae7c60711cb76'
L517 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L518 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L529 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '38cc7...': None}, ...} == {'id': '38cc7...': None}, ...}
L530 wiki.db.get("group", old["id"]) is None → None is None
```

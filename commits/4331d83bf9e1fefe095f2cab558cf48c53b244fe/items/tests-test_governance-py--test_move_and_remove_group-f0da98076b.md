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
L618 initial["documents"] == [first["id"]] → ['7b3e7a18441...d5e013383bcf'] == ['7b3e7a18441...d5e013383bcf']
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L626 apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1 → ({'id': '36680...59bbf2'}, ...} == {'id': '36680...59bbf2'}, ...}
L627 wiki.row("group", project["id"])["parent"] == new["id"] → 'da6ec0f01b17...d8ec6e559bbf2' == 'da6ec0f01b17...d8ec6e559bbf2'
L628 wiki.row("doc", second["id"])["access_epoch"] == 1 → 1 == 1
L629 wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1 → 2 == (1 + 1)
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 使用中の組織は削除できません。
L640 apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt) → {'id': '0ecf0...': None}, ...} == {'id': '0ecf0...': None}, ...}
L641 wiki.db.get("group", old["id"]) is None → None is None
```

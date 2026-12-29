# 編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。

検査項目 `tests/test_governance.py::test_publication_roles_and_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L80 wiki.assigned("provider", {"project": project["id"]}, "editor") → True
L81 not wiki.assigned("person/editor", {}, "other") → not False
期待した例外 Problem → 所属先に登録されている利用者を選択してください。
L85 wiki.read(document["id"], True)["publication_plan"] == ["管理者", "上位部署のリーダー"] → ['管理者', '上位部署のリーダー'] == ['管理者', '上位部署のリーダー']
期待した例外 Problem → 承認状態が変わりました。
L95 progress["status"] == "差戻し" → '\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L96 [s["actor"] for s in progress["stages"]] == ["admin", "manager"] → ['admin', 'manager'] == ['admin', 'manager']
L97 not wiki.listing() → not []
L98 wiki.read(document["id"], True)["progress"] == progress → {'status': '差...: '公開承認', ...} == {'status': '差...: '公開承認', ...}
```

# 並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 並列承認の設定は互換性を確認してから有効になります。
L280 failure.value.code == 409 → 409 == 409
L283 graph.normalize(["department", "admin"]) == ["department", "admin"] → ['department', 'admin'] == ['department', 'admin']
期待した例外 Problem → 試行結果ではなく承認設定を指定してください。
期待した例外 Problem → 順次承認と段階IDの指定を同じ設定に混在させないでください。
期待した例外 Problem → 承認段階のID・担当・先行段階・条件を確認してください。
期待した例外 Problem → 承認段階IDが重複しています。
L299 failure.value.code == 422 → 422 == 422
期待した例外 Problem → 先行段階を確認してください。
L299 failure.value.code == 422 → 422 == 422
期待した例外 Problem → 先行段階を確認してください。
L299 failure.value.code == 422 → 422 == 422
期待した例外 Problem → 循環または到達できない承認段階があります。
L299 failure.value.code == 422 → 422 == 422
期待した例外 Problem → 適用条件が成立しません。
L299 failure.value.code == 422 → 422 == 422
L308 [graph.configured(value)["id"] for value in configured] == ["A", "B", "C"] → ['A', 'B', 'C'] == ['A', 'B', 'C']
L309 graph.configuration_groups(configured[1]) == ["member", "stopped"] → ['member', 'stopped'] == ['member', 'stopped']
L310 graph.configuration_groups("project_leader") == [] → [] == []
L311 graph.assignee(configured[1]) == "delegate/team" → 'delegate/team' == 'delegate/team'
L312 graph.assignee("admin") == "admin" → 'admin' == 'admin'
L325 rows == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/B", "assignee": "team", "after": ["up/A"]},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/B"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ] → [{'after': []...id': 'low/0'}] == [{'id': 'up/A...r': ['up/C']}]
L331 graph.assignee(actual[1]) == "team" → 'team' == 'team'
L333 skipped == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/A"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ] → [{'after': []...id': 'low/0'}] == [{'id': 'up/A...r': ['up/C']}]
L339 unrestricted[1] == {"id": "up/B", "assignee": "delegate/team", "after": ["up/A"]} → {'after': ['u... 'id': 'up/B'} == {'id': 'up/B'...er': ['up/A']}
L340 graph.delegated("delegate/team", belongs, "outsider") == "project_leader" → 'project_leader' == 'project_leader'
L341 graph.ready(rows, {"up/A"}) == [rows[1]] → [{'after': ['...'id': 'up/B'}] == [{'after': ['...'id': 'up/B'}]
L343 graph.history(item) == [("up/A", "admin", "manager"), ("up/B", "team", "leader")] → [('up/A', 'ad...m', 'leader')] == [('up/A', 'ad...m', 'leader')]
L344 graph.unvoted(item) == actual[2:] → ['plan:{"afte...id":"low/0"}'] == ['plan:{"afte...id":"low/0"}']
期待した例外 Problem → 保存された承認段階が一致しません。
L348 failure.value.code == 409 → 409 == 409
期待した例外 Problem → 保存された承認順が一致しません。
L348 failure.value.code == 409 → 409 == 409
L350 graph.history(legacy) == [(None, "admin", "manager")] → [(None, 'admin', 'manager')] == [(None, 'admin', 'manager')]
L351 graph.unvoted(legacy) == ["project_leader"] → ['project_leader'] == ['project_leader']
期待した例外 Problem → 適用される承認段階は320以内にしてください。
L368 png_size(valid) == (2, 1) → (2, 1) == (2, 1)
L370 png_size(rgba) == (2, 1) → (2, 1) == (2, 1)
L374 png_size(signature + header() + palette + gamma + data + text + end) == (2, 1) → (2, 1) == (2, 1)
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
期待した例外 ValueError → 
L405 revision_object(body) == body → {'sections': ...VORK5CYII='}]} == {'sections': ...VORK5CYII='}]}
L406 revision_object(body | {"cover_attachment": "cover.PNG"})["cover"] == {
        "name": "cover.PNG",
        "media_type": "image/png",
        "size": len(valid),
        "width": 2,
        "height": 1,
    } → {'name': 'cov...idth': 2, ...} == {'name': 'cov...idth': 2, ...}
期待した例外 Problem → カバーはこの版に添付するPNGファイルから選択してください。
L419 failure.value.code == 422 → 422 == 422
期待した例外 Problem → カバーは250 KB以内の静止PNG（最大2048ピクセル・約207万画素）を指定してください。
L419 failure.value.code == 422 → 422 == 422
期待した例外 Problem → この操作を行う権限がありません。
L423 (failure.value.code, str(failure.value)) == (403, "この操作を行う権限がありません。") → (403, 'この操作を行う権限がありません。') == (403, 'この操作を行う権限がありません。')
期待した例外 Problem → 世代不一致
L426 (failure.value.code, str(failure.value)) == (409, "世代不一致") → (409, '世代不一致') == (409, '世代不一致')
L429 before <= observed <= datetime.now(UTC) and observed.utcoffset().total_seconds() == 0 → (datetime.datetime(2026, 12, 28, 23, 50, 38, 141744, tzinfo=datetime.timezone.utc) <= datetime.datetime(2026, 12, 28, 23, 50, 38, 141754, tzinfo=datetime.timezone.utc) and 0.0 == 0)
```

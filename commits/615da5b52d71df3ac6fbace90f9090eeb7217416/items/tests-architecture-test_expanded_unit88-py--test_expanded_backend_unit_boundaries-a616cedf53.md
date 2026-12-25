# 並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L202 failure.value.code == 409 → 409 == 409
L205 graph.normalize(["department", "admin"]) == ["department", "admin"] → ['department', 'admin'] == ['department', 'admin']
L221 failure.value.code == 422 → 422 == 422
L221 failure.value.code == 422 → 422 == 422
L221 failure.value.code == 422 → 422 == 422
L221 failure.value.code == 422 → 422 == 422
L221 failure.value.code == 422 → 422 == 422
L230 [graph.configured(value)["id"] for value in configured] == ["A", "B", "C"] → ['A', 'B', 'C'] == ['A', 'B', 'C']
L231 graph.configuration_groups(configured[1]) == ["member", "stopped"] → ['member', 'stopped'] == ['member', 'stopped']
L232 graph.configuration_groups("project_leader") == [] → [] == []
L233 graph.assignee(configured[1]) == "delegate/team" → 'delegate/team' == 'delegate/team'
L234 graph.assignee("admin") == "admin" → 'admin' == 'admin'
L247 rows == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/B", "assignee": "team", "after": ["up/A"]},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/B"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ] → [{'after': []...id': 'low/0'}] == [{'id': 'up/A...r': ['up/C']}]
L253 graph.assignee(actual[1]) == "team" → 'team' == 'team'
L255 skipped == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/A"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ] → [{'after': []...id': 'low/0'}] == [{'id': 'up/A...r': ['up/C']}]
L261 unrestricted[1] == {"id": "up/B", "assignee": "delegate/team", "after": ["up/A"]} → {'after': ['u... 'id': 'up/B'} == {'id': 'up/B'...er': ['up/A']}
L262 graph.delegated("delegate/team", belongs, "outsider") == "project_leader" → 'project_leader' == 'project_leader'
L263 graph.ready(rows, {"up/A"}) == [rows[1]] → [{'after': ['...'id': 'up/B'}] == [{'after': ['...'id': 'up/B'}]
L265 graph.history(item) == [("up/A", "admin", "manager"), ("up/B", "team", "leader")] → [('up/A', 'ad...m', 'leader')] == [('up/A', 'ad...m', 'leader')]
L266 graph.unvoted(item) == actual[2:] → ['plan:{"afte...id":"low/0"}'] == ['plan:{"afte...id":"low/0"}']
L270 failure.value.code == 409 → 409 == 409
L270 failure.value.code == 409 → 409 == 409
L272 graph.history(legacy) == [(None, "admin", "manager")] → [(None, 'admin', 'manager')] == [(None, 'admin', 'manager')]
L273 graph.unvoted(legacy) == ["project_leader"] → ['project_leader'] == ['project_leader']
L290 png_size(valid) == (2, 1) → (2, 1) == (2, 1)
L292 png_size(rgba) == (2, 1) → (2, 1) == (2, 1)
L296 png_size(signature + header() + palette + gamma + data + text + end) == (2, 1) → (2, 1) == (2, 1)
L327 revision_object(body) == body → {'sections': ...VORK5CYII='}]} == {'sections': ...VORK5CYII='}]}
L328 revision_object(body | {"cover_attachment": "cover.PNG"})["cover"] == {
        "name": "cover.PNG",
        "media_type": "image/png",
        "size": len(valid),
        "width": 2,
        "height": 1,
    } → {'name': 'cov...idth': 2, ...} == {'name': 'cov...idth': 2, ...}
L341 failure.value.code == 422 → 422 == 422
L341 failure.value.code == 422 → 422 == 422
L345 (failure.value.code, str(failure.value)) == (403, "この操作を行う権限がありません。") → (403, 'この操作を行う権限がありません。') == (403, 'この操作を行う権限がありません。')
L348 (failure.value.code, str(failure.value)) == (409, "世代不一致") → (409, '世代不一致') == (409, '世代不一致')
L351 before <= observed <= datetime.now(UTC) and observed.utcoffset().total_seconds() == 0 → (datetime.datetime(2026, 12, 25, 3, 16, 46, 166909, tzinfo=datetime.timezone.utc) <= datetime.datetime(2026, 12, 25, 3, 16, 46, 166918, tzinfo=datetime.timezone.utc) and 0.0 == 0)
```

# 表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L300 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L329 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
L3746 storage.verified(normalized, doc, stored_digest=marker, sections=sections) == normalized → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
L3747 storage.read_data({"spreadsheet": normalized, "sections": sections}, doc, marker) == normalized → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
L3748 storage.read_data({"sections": [{"text": "旧版"}]}, doc) is None → None is None
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
期待した例外 Problem → 版の形式が不明です。公開版を保持したまま再取得してください。
期待した例外 Problem → 表計算データが不足しています。公開版を保持したまま再取得してください。
期待した例外 Problem → 表計算データが不足しています。公開版を保持したまま再取得してください。
期待した例外 ValueError → 節の形式を確認してください。
期待した例外 ValueError → 節の形式を確認してください。
期待した例外 ValueError → 節の形式を確認してください。
期待した例外 ValueError → 節の本文または同じ節の表を指定してください。
期待した例外 ValueError → 本文の表計算参照と表の位置が一致しません。
期待した例外 ValueError → 本文のグラフ参照とグラフの位置が一致しません。
期待した例外 ValueError → 節の本文または同じ節の表を指定してください。
L3779 revision == "r1" → 'r1' == 'r1'
L3782 storage.load_body(Objects(), "r1") == {"spreadsheet": normalized} → {'spreadsheet...2ad8'}], ...}} == {'spreadsheet...2ad8'}], ...}}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま再取得してください。
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま再取得してください。
L3796 storage.native_enabled() is False → False is False
L3797 storage.new_data(doc, None, None) is None → None is None
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算の編集は互換性の確認後に利用できます。
L3805 storage.native_enabled() is True → True is True
L3809 storage.native_enabled() is False → False is False
L3809 storage.native_enabled() is False → False is False
L3809 storage.native_enabled() is False → False is False
期待した例外 Problem → 表は同じ文書に所属させてください。
L3812 storage.new_data(doc, normalized, None, sections=sections) == normalized → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
L3813 storage.new_data(doc, normalized, normalized, sections=sections) == normalized → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → 旧クライアントによるグラフ定義の消失を拒否しました。
L3821 old == original → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → グラフの元の表がありません。
L3821 old == original → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → 集計定義を旧形式で失わないよう再読込してください。
L3821 old == original → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
L3821 old == original → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
L3821 old == original → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
L3832 storage.new_data(doc, candidate, normalized)["removed_charts"] == [cid] → ['aaaaaaaaaaa...aaaaaa/chart'] == ['aaaaaaaaaaa...aaaaaa/chart']
期待した例外 Problem → 集計を更新してください: A1 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 Problem → A1 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 Problem → D8 範囲内の整数を入力してください。
L3851 good["tables"][0]["sheets"][1]["validation_rules"] and storage.digest(good) != marker → ([{'id': 'ruled4a2934bba454db8b3233045c1a56f99', 'range': {'first_row': 'r8', 'last_row': 'r8', 'first_column': 'c4', 'last_column': 'c4'}, 'kind': 'integer', 'choices': [], ...}] and 'e87b0c3424ca6cc503dbb0f7c245a55448cb4f6c610271f74f58810e0f1fa806' != 'f17efe8df9b86a352e9cecf57d5b3d964686ef3ebb0d26b19446ff5fe4c6148f')
期待した例外 Problem → 規則を解除する操作で明示してから変更してください。
期待した例外 Problem → 管理表は明示的に削除してください。最新版を再取得してください。
期待した例外 Problem → 規則付きの表・シートを暗黙に削除できません。
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
期待した例外 ValidationError → 1 validation error for Value
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '23:59' == '23:59'
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '2024-02-29T12:00' == '2024-02-29T12:00'
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '2024-02-29' == '2024-02-29'
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → 1000000000000000 == 1000000000000000
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → True == True
L3891 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → None == None
期待した例外 ValidationError → 1 validation error for Cell
L3902 (
        storage.Sheet.model_validate(
            sheet | {"pivots": [pivot], "charts": [chart, chart | {"id": "c2", "source": None, "pivot": "p"}]}
        ).name
        == "シート1"
    ) → '\u30b7\u30fc\u30c81' == '\u30b7\u30fc\u30c81'
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 ValidationError → 1 validation error for Sheet
期待した例外 Problem → 計算時点がサーバー時刻より未来です。
L3954 storage.validate_draft_references(source, normalized) is True → True is True
L3956 storage.validate_draft_references(fake, normalized) is False → False is False
L3957 storage.validate_draft_references("旧版本文だけ\n", normalized) is False → False is False
L3958 (
        storage.validate_draft_references(
            "前置き\n<!--表計算:" + tid + "-->\n<!--グラフ:" + cid + "-->", normalized
        )
        is True
    ) → True is True
期待した例外 ValueError → 表計算やグラフは節の本文に置いてください。
期待した例外 ValueError → 表計算やグラフは節の本文に置いてください。
期待した例外 ValueError → 下書き本文の表計算・グラフ参照と配置が一致しません。編集画面で再取得してください。
期待した例外 ValueError → 下書き本文の表計算・グラフ参照と配置が一致しません。編集画面で再取得してください。
期待した例外 ValueError → 下書き本文の表計算・グラフ参照と配置が一致しません。編集画面で再取得してください。
期待した例外 ValueError → 下書き本文の表計算・グラフ参照と配置が一致しません。編集画面で再取得してください。
L3974 storage.read_revision_data({"spreadsheet": normalized, "sections": sections}, doc, marker) == normalized → {'format_vers...a2ad8'}], ...} == {'format_vers...a2ad8'}], ...}
期待した例外 Problem → 版の本文を復元できません。公開版を保持したまま再取得してください。
期待した例外 Problem → 版の本文を復元できません。公開版を保持したまま再取得してください。
期待した例外 Problem → 版の本文を復元できません。公開版を保持したまま再取得してください。
期待した例外 Problem → 版の本文を復元できません。公開版を保持したまま再取得してください。
L3994 storage.new_data(doc, removed, normalized)["removed_tables"] == [tid] → ['aaaaaaaaaaa...f20a5f8a2ad8'] == ['aaaaaaaaaaa...f20a5f8a2ad8']
期待した例外 Problem → 表の削除記録がなくなりました。最新版を再取得してください。
期待した例外 ValidationError → 1 validation error for Workbook
期待した例外 ValidationError → 1 validation error for Workbook
期待した例外 ValidationError → 1 validation error for Workbook
期待した例外 ValidationError → 1 validation error for Workbook
期待した例外 Problem → グラフの元の表を復元できません。公開版を保持したまま再取得してください。
L4015 storage.DataFilter.model_validate(query).text == expected → '\u55b6\u696d' == '\u55b6\u696d'
L4015 storage.DataFilter.model_validate(query).text == expected → None == None
期待した例外 ValidationError → 1 validation error for DataFilter
L4088 owner.policy()["steps"] == [] and "部署" in owner.fields() → ([] == []
期待した例外 Problem → この操作を行う権限がありません。
L4091 (
        admin.configure("field", "category", {"expected": 0, "label": "分類", "visibility": "所属者"})[
            "generation"
        ]
        == 1
    ) → 1 == 1
期待した例外 Problem → 設定が更新されています。
L4099 (
        admin.configure("policy", "workflow", {"expected": 0, "steps": ["admin"], "access_steps": []})[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4105 next(r for r in admin.groups() if r["id"] == "project")["members"] == ["writer", "reader"] → ['writer', 'reader'] == ['writer', 'reader']
L4106 "verified" not in next(r for r in admin.groups() if r["id"] == "project") → 'verified' not in {'id': 'project', 'kind': 'プロジェクト', 'name': 'project', 'parent': 'dept', ...}
L4107 "members" in next(r for r in admin.groups() if r["id"] == "childtag") → 'members' in {'id': 'childtag', 'kind': 'category', 'name': 'childtag', 'parent': 'auto', ...}
L4108 "members" not in next(r for r in reader.groups() if r["id"] == "dept") → 'members' not in {'id': 'dept', 'kind': '部署', 'name': 'dept', 'is_member': True, ...}
L4109 "auto" not in {r["id"] for r in viewer.groups()} → 'auto' not in {'dept', 'peers'}
L4110 "childtag" not in {r["id"] for r in reader.groups()} → 'childtag' not in {'auto', 'dept', 'peers', 'project'}
L4111 "project" in {r["id"] for r in lead.groups()} → 'project' in {'dept', 'peers', 'project'}
L4112 "members" not in next(r for r in lead.groups() if r["id"] == "project") → 'members' not in {'id': 'project', 'kind': 'プロジェクト', 'name': 'project', 'is_member': False, ...}
L4113 "childtag" in {r["id"] for r in owner.groups()} → 'childtag' in {'childtag', 'dept', 'peers', 'project'}
L4115 owner.steps(document) == ["admin", "department"] → ['admin', 'department'] == ['admin', 'department']
L4116 owner.assignee_candidates("admin", document) is None → None is None
L4117 owner.assignee_candidates("provider", document) == {"owner", "review-a", "writer", "reader"} → {'owner', 're...-a', 'writer'} == {'owner', 're...-a', 'writer'}
L4118 owner.assignee_candidates("department", document) == {"lead", "owner"} → {'lead', 'owner'} == {'lead', 'owner'}
L4119 owner.assignee_candidates("peers", document) == {"review-b"} → {'review-b'} == {'review-b'}
L4120 owner.assignee_candidates("person/review-a", document) == {"review-a"} → {'review-a'} == {'review-a'}
L4121 ra.assigned("project_leader", document, "review-a") → True
L4122 not viewer.assigned("admin", document, "outsider") → not False
L4123 admin.assigned("admin", document, "admin") → True
L4124 owner.requires_access(document) → True
L4127 owner.steps(document | delegated, "access_steps", "reader") == [] → [] == []
L4128 owner.steps(document | delegated, "access_steps", "outsider") == ["project_leader"] → ['project_leader'] == ['project_leader']
期待した例外 Problem → 所属先に登録されている利用者を選択してください。
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → 承認先に部署かプロジェクトを指定してください。
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 文書の設定が更新されています。
L4153 simulation["saved"]["publication"] == ["admin", "department"] → ['admin', 'department'] == ['admin', 'department']
L4154 simulation["candidate"]["publication"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L4155 simulation["pending_access"] is None and db.writes == before → (None is None and [('put', 'fie...oup', 'auto')] == [('put', 'fie...oup', 'auto')]
L4159 req["steps"] == ["project_leader", "person/review-b"] and req["status"] == "承認待ち" → (['project_lea...son/review-b'] == ['project_lea...son/review-b']
L4160 reader.request_access("doc") == req → {'id': 'cc1e1...1+00:00', ...} == {'id': 'cc1e1...1+00:00', ...}
L4161 reader.access_requests()[0]["next_action"] == "担当者の決定を待つ" → '\u62c5\u5f53...2\u5f85\u3064' == '\u62c5\u5f53...2\u5f85\u3064'
L4162 ra.access_requests()[0]["can_vote"] → True
L4163 viewer.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 順次承認には段階IDを指定しません。
期待した例外 Problem → 申請状態または承認経路が変わりました。
L4173 rejected["status"] == "差戻し" and rejected["generation"] == 2 → ('\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L4174 reader.access_requests()[0]["decision"]["reason"] == "再提出" → '\u518d\u63d0\u51fa' == '\u518d\u63d0\u51fa'
L4176 replacement["generation"] == 3 and db.get("access-history", key + "/2")["status"] == "差戻し" → (3 == 3 and '\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L4177 reader.withdraw_access(key, 3)["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
期待した例外 Problem → 申請状態が変わりました。
L4181 replacement["generation"] == 5 → 5 == 5
L4183 first["votes"] == ["review-a"] and first["status"] == "承認待ち" → (['review-a'] == ['review-a']
L4184 rb.access_requests()[0]["can_vote"] → True
L4186 final["status"] == "承認済み" and final["votes"] == ["review-a", "review-b"] → ('\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4187 db.get("decision", f"access/{key}/7")["reason_recorded"] is True → True is True
L4188 db.get("decision", f"access/{key}/6") is None → None is None
L4189 reader.valid_access(document, final) and not reader.valid_access(document | {"access_epoch": 1}, final) → (True and not False)
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 申請状態が変わりました。
L4194 owner.revoke_access(key, 7)["status"] == "取消済み" → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
期待した例外 Problem → 現在は新規の閲覧申請を受け付けていません。
期待した例外 Problem → 申請できる文書がありません。
L4201 reader.access_requests() == [] → [] == []
L4203 reader.request_access("doc")["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4209 not reader.active_route(document, ["person/review-b"], "reader") → not False
L4210 not rb.assigned("person/review-b", document, "review-b") → not False
L4211 not admin.prior_voter("admin", document, "admin") → not False
期待した例外 Problem → 利用停止した担当者の承認経路を確認してください。
期待した例外 Problem → 登録済みの申請者を指定してください。
期待した例外 Problem → 利用中の申請者を指定してください。
L4249 simulation["saved"]["access_graph"][-1] == {
        "id": "doc/joint",
        "assignee": "department",
        "after": ["doc/b", "doc/c"],
    } → {'after': ['d...: 'doc/joint'} == {'id': 'doc/j.../b', 'doc/c']}
L4254 simulation["candidate"]["access_blocked"] == [] → [] == []
L4255 simulation["pending_publication"]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4256 db.writes == before → [('put', 'fie... 'auto'), ...] == [('put', 'fie... 'auto'), ...]
L4259 ids == ["doc/a", "doc/b", "doc/c", "doc/joint"] → ['doc/a', 'do..., 'doc/joint'] == ['doc/a', 'do..., 'doc/joint']
L4260 owner.blocked_stages(candidate, g_req["steps"], "reader") == [] → [] == []
L4261 not reader.graph_progress(candidate, g_req, "access_steps", {})["can_vote"] → not False
L4262 ra.graph_progress(candidate, g_req, "access_steps", {})["can_vote"] → True
L4263 [s["status"] for s in ra.graph_progress(candidate, g_req, "access_steps", {})["stages"]] == [
        "承認待ち",
        "承認待ち",
        "未到達",
        "未到達",
    ] → ['承認待ち', '承認待ち', '未到達', '未到達'] == ['承認待ち', '承認待ち', '未到達', '未到達']
期待した例外 Problem → 承認段階と現在の世代を指定してください。
期待した例外 Problem → この段階の先行承認が完了していないか、処理済みです。
L4277 finished["status"] == "承認済み" and finished["vote_stages"] == ["doc/b", "doc/a", "doc/c", "doc/joint"] → ('\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4278 reader.voted_by_current(candidate, finished) → True
L4279 reader.graph_progress(candidate, finished, "access_steps", {})["next_action"] == "処理結果を確認" → '\u51e6\u7406...2\u78ba\u8a8d' == '\u51e6\u7406...2\u78ba\u8a8d'
L4281 not reader.voted_by_current(candidate, bad) → not False
L4282 reader.graph_progress(candidate, bad, "access_steps", {})["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L4286 rejected["rejected_stage"] == "doc/a" → 'doc/a' == 'doc/a'
L4287 reader.graph_progress(candidate, rejected, "access_steps", {})["stages"][0]["status"] == "差戻し" → '\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L4291 not rc.route_assigned(c_stage, candidate, "review-c") → not False
L4292 "doc/c" in owner.blocked_stages(candidate, g_req["steps"], "reader") → 'doc/c' in ['doc/c']
L4293 not reader.voted_by_current(candidate, finished) → not False
L4294 reader.graph_progress(candidate, finished, "access_steps", {})["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L4301 owner.blocked_stages(candidate, alternate, "reader") == [] → [] == []
L4303 owner.blocked_stages(candidate, alternate, "reader") == ["group-stage"] → ['group-stage'] == ['group-stage']
```

# 表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L286 observed["matrix"][-1][1]["value"] == 30 → 30 == 30
L315 [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]] → [[10], [20]] == [[10], [20]]
L3131 storage.verified(normalized, doc, stored_digest=marker, sections=sections) == normalized → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
L3132 storage.read_data({"spreadsheet": normalized, "sections": sections}, doc, marker) == normalized → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
L3133 storage.read_data({"sections": [{"text": "旧版"}]}, doc) is None → None is None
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
L3164 revision == "r1" → 'r1' == 'r1'
L3167 storage.load_body(Objects(), "r1") == {"spreadsheet": normalized} → {'spreadsheet...a67b'}], ...}} == {'spreadsheet...a67b'}], ...}}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま再取得してください。
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま再取得してください。
L3181 storage.native_enabled() is False → False is False
L3182 storage.new_data(doc, None, None) is None → None is None
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算の編集は互換性の確認後に利用できます。
L3190 storage.native_enabled() is True → True is True
L3194 storage.native_enabled() is False → False is False
L3194 storage.native_enabled() is False → False is False
L3194 storage.native_enabled() is False → False is False
期待した例外 Problem → 表は同じ文書に所属させてください。
L3197 storage.new_data(doc, normalized, None, sections=sections) == normalized → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
L3198 storage.new_data(doc, normalized, normalized, sections=sections) == normalized → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
期待した例外 Problem → 旧クライアントによるグラフ定義の消失を拒否しました。
L3206 old == original → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
期待した例外 Problem → グラフの元の表がありません。
L3206 old == original → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
期待した例外 Problem → 集計定義を旧形式で失わないよう再読込してください。
L3206 old == original → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
L3206 old == original → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
期待した例外 Problem → 表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。
L3206 old == original → {'format_vers...2a67b'}], ...} == {'format_vers...2a67b'}], ...}
L3217 storage.new_data(doc, candidate, normalized)["removed_charts"] == [cid] → ['aaaaaaaaaaa...aaaaaa/chart'] == ['aaaaaaaaaaa...aaaaaa/chart']
期待した例外 Problem → 集計を更新してください: A1 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 Problem → A1 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 Problem → D8 範囲内の整数を入力してください。
L3236 good["tables"][0]["sheets"][1]["validation_rules"] and storage.digest(good) != marker → ([{'id': 'rule93778f6bb10d464fb8e92d3b1828bcbc', 'range': {'first_row': 'r8', 'last_row': 'r8', 'first_column': 'c4', 'last_column': 'c4'}, 'kind': 'integer', 'choices': [], ...}] and '583b405da1081bee0bba2dc8115ef3c89eeae4e3400167a986e78b63492487ca' != '5d7a1a40cd23c669e919e33ac9790a559228ce6b3cf4c3c34ba84b01ca8820c3')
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
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '23:59' == '23:59'
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '2024-02-29T12:00' == '2024-02-29T12:00'
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → '2024-02-29' == '2024-02-29'
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → 1000000000000000 == 1000000000000000
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → True == True
L3276 storage.Value.model_validate({"kind": kind, "value": raw}).value == raw → None == None
期待した例外 ValidationError → 1 validation error for Cell
L3287 (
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
L3407 owner.policy()["steps"] == [] and "部署" in owner.fields() → ([] == []
期待した例外 Problem → この操作を行う権限がありません。
L3410 (
        admin.configure("field", "category", {"expected": 0, "label": "分類", "visibility": "所属者"})[
            "generation"
        ]
        == 1
    ) → 1 == 1
期待した例外 Problem → 設定が更新されています。
L3418 (
        admin.configure("policy", "workflow", {"expected": 0, "steps": ["admin"], "access_steps": []})[
            "generation"
        ]
        == 1
    ) → 1 == 1
L3424 next(r for r in admin.groups() if r["id"] == "project")["members"] == ["writer", "reader"] → ['writer', 'reader'] == ['writer', 'reader']
L3425 "verified" not in next(r for r in admin.groups() if r["id"] == "project") → 'verified' not in {'id': 'project', 'kind': 'プロジェクト', 'name': 'project', 'parent': 'dept', ...}
L3426 "members" in next(r for r in admin.groups() if r["id"] == "childtag") → 'members' in {'id': 'childtag', 'kind': 'category', 'name': 'childtag', 'parent': 'auto', ...}
L3427 "members" not in next(r for r in reader.groups() if r["id"] == "dept") → 'members' not in {'id': 'dept', 'kind': '部署', 'name': 'dept', 'is_member': True, ...}
L3428 "auto" not in {r["id"] for r in viewer.groups()} → 'auto' not in {'dept', 'peers'}
L3429 "childtag" not in {r["id"] for r in reader.groups()} → 'childtag' not in {'auto', 'dept', 'peers', 'project'}
L3430 "project" in {r["id"] for r in lead.groups()} → 'project' in {'dept', 'peers', 'project'}
L3431 "members" not in next(r for r in lead.groups() if r["id"] == "project") → 'members' not in {'id': 'project', 'kind': 'プロジェクト', 'name': 'project', 'is_member': False, ...}
L3432 "childtag" in {r["id"] for r in owner.groups()} → 'childtag' in {'childtag', 'dept', 'peers', 'project'}
L3434 owner.steps(document) == ["admin", "department"] → ['admin', 'department'] == ['admin', 'department']
L3435 owner.assignee_candidates("admin", document) is None → None is None
L3436 owner.assignee_candidates("provider", document) == {"owner", "review-a", "writer", "reader"} → {'owner', 're...-a', 'writer'} == {'owner', 're...-a', 'writer'}
L3437 owner.assignee_candidates("department", document) == {"lead", "owner"} → {'lead', 'owner'} == {'lead', 'owner'}
L3438 owner.assignee_candidates("peers", document) == {"review-b"} → {'review-b'} == {'review-b'}
L3439 owner.assignee_candidates("person/review-a", document) == {"review-a"} → {'review-a'} == {'review-a'}
L3440 ra.assigned("project_leader", document, "review-a") → True
L3441 not viewer.assigned("admin", document, "outsider") → not False
L3442 admin.assigned("admin", document, "admin") → True
L3443 owner.requires_access(document) → True
L3446 owner.steps(document | delegated, "access_steps", "reader") == [] → [] == []
L3447 owner.steps(document | delegated, "access_steps", "outsider") == ["project_leader"] → ['project_leader'] == ['project_leader']
期待した例外 Problem → 所属先に登録されている利用者を選択してください。
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → 承認先に部署かプロジェクトを指定してください。
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 文書の設定が更新されています。
L3472 simulation["saved"]["publication"] == ["admin", "department"] → ['admin', 'department'] == ['admin', 'department']
L3473 simulation["candidate"]["publication"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L3474 simulation["pending_access"] is None and db.writes == before → (None is None and [('put', 'fie...oup', 'auto')] == [('put', 'fie...oup', 'auto')]
L3478 req["steps"] == ["project_leader", "person/review-b"] and req["status"] == "承認待ち" → (['project_lea...son/review-b'] == ['project_lea...son/review-b']
L3479 reader.request_access("doc") == req → {'id': 'cc1e1...3+00:00', ...} == {'id': 'cc1e1...3+00:00', ...}
L3480 reader.access_requests()[0]["next_action"] == "担当者の決定を待つ" → '\u62c5\u5f53...2\u5f85\u3064' == '\u62c5\u5f53...2\u5f85\u3064'
L3481 ra.access_requests()[0]["can_vote"] → True
L3482 viewer.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 順次承認には段階IDを指定しません。
期待した例外 Problem → 申請状態または承認経路が変わりました。
L3492 rejected["status"] == "差戻し" and rejected["generation"] == 2 → ('\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L3493 reader.access_requests()[0]["decision"]["reason"] == "再提出" → '\u518d\u63d0\u51fa' == '\u518d\u63d0\u51fa'
L3495 replacement["generation"] == 3 and db.get("access-history", key + "/2")["status"] == "差戻し" → (3 == 3 and '\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L3496 reader.withdraw_access(key, 3)["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
期待した例外 Problem → 申請状態が変わりました。
L3500 replacement["generation"] == 5 → 5 == 5
L3502 first["votes"] == ["review-a"] and first["status"] == "承認待ち" → (['review-a'] == ['review-a']
L3503 rb.access_requests()[0]["can_vote"] → True
L3505 final["status"] == "承認済み" and final["votes"] == ["review-a", "review-b"] → ('\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L3506 db.get("decision", f"access/{key}/7")["reason_recorded"] is True → True is True
L3507 db.get("decision", f"access/{key}/6") is None → None is None
L3508 reader.valid_access(document, final) and not reader.valid_access(document | {"access_epoch": 1}, final) → (True and not False)
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 申請状態が変わりました。
L3513 owner.revoke_access(key, 7)["status"] == "取消済み" → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
期待した例外 Problem → 現在は新規の閲覧申請を受け付けていません。
期待した例外 Problem → 申請できる文書がありません。
L3520 reader.access_requests() == [] → [] == []
L3522 reader.request_access("doc")["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L3528 not reader.active_route(document, ["person/review-b"], "reader") → not False
L3529 not rb.assigned("person/review-b", document, "review-b") → not False
L3530 not admin.prior_voter("admin", document, "admin") → not False
期待した例外 Problem → 利用停止した担当者の承認経路を確認してください。
期待した例外 Problem → 登録済みの申請者を指定してください。
期待した例外 Problem → 利用中の申請者を指定してください。
L3568 simulation["saved"]["access_graph"][-1] == {
        "id": "doc/joint",
        "assignee": "department",
        "after": ["doc/b", "doc/c"],
    } → {'after': ['d...: 'doc/joint'} == {'id': 'doc/j.../b', 'doc/c']}
L3573 simulation["candidate"]["access_blocked"] == [] → [] == []
L3574 simulation["pending_publication"]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L3575 db.writes == before → [('put', 'fie... 'auto'), ...] == [('put', 'fie... 'auto'), ...]
L3578 ids == ["doc/a", "doc/b", "doc/c", "doc/joint"] → ['doc/a', 'do..., 'doc/joint'] == ['doc/a', 'do..., 'doc/joint']
L3579 owner.blocked_stages(candidate, g_req["steps"], "reader") == [] → [] == []
L3580 not reader.graph_progress(candidate, g_req, "access_steps", {})["can_vote"] → not False
L3581 ra.graph_progress(candidate, g_req, "access_steps", {})["can_vote"] → True
L3582 [s["status"] for s in ra.graph_progress(candidate, g_req, "access_steps", {})["stages"]] == [
        "承認待ち",
        "承認待ち",
        "未到達",
        "未到達",
    ] → ['承認待ち', '承認待ち', '未到達', '未到達'] == ['承認待ち', '承認待ち', '未到達', '未到達']
期待した例外 Problem → 承認段階と現在の世代を指定してください。
期待した例外 Problem → この段階の先行承認が完了していないか、処理済みです。
L3596 finished["status"] == "承認済み" and finished["vote_stages"] == ["doc/b", "doc/a", "doc/c", "doc/joint"] → ('\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L3597 reader.voted_by_current(candidate, finished) → True
L3598 reader.graph_progress(candidate, finished, "access_steps", {})["next_action"] == "処理結果を確認" → '\u51e6\u7406...2\u78ba\u8a8d' == '\u51e6\u7406...2\u78ba\u8a8d'
L3600 not reader.voted_by_current(candidate, bad) → not False
L3601 reader.graph_progress(candidate, bad, "access_steps", {})["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L3605 rejected["rejected_stage"] == "doc/a" → 'doc/a' == 'doc/a'
L3606 reader.graph_progress(candidate, rejected, "access_steps", {})["stages"][0]["status"] == "差戻し" → '\u5dee\u623b\u3057' == '\u5dee\u623b\u3057'
L3610 not rc.route_assigned(c_stage, candidate, "review-c") → not False
L3611 "doc/c" in owner.blocked_stages(candidate, g_req["steps"], "reader") → 'doc/c' in ['doc/c']
L3612 not reader.voted_by_current(candidate, finished) → not False
L3613 reader.graph_progress(candidate, finished, "access_steps", {})["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L3620 owner.blocked_stages(candidate, alternate, "reader") == [] → [] == []
L3622 owner.blocked_stages(candidate, alternate, "reader") == ["group-stage"] → ['group-stage'] == ['group-stage']
```

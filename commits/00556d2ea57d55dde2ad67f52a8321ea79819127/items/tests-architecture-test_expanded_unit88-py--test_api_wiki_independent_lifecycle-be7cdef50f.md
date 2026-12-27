# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3668 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L3675 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L3675 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L3675 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L3675 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3728 context.admin is False → False is False
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3721 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3722 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3734 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3735 db.renewals == 7 → 7 == 7
L3736 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L3751 api.me(owner)["admin"] is False → False is False
L3757 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L3765 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L3772 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L3773 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L3776 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L3781 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L3785 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L3787 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L3788 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L3794 api.approval_policy(admin)["steps"] == [] → [] == []
L3795 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L3810 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L3811 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L3816 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L3823 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L3824 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L3825 api.documents(w=reader) == [] → [] == []
L3826 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L3836 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L3838 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L3846 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L3847 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L3625 key not in self.saved → '1e0aca01a06d4d12844580dd890374ea' not in {}
L3858 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L3859 api.doc_read(key, w=reader)["id"] == first → '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3861 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L3862 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L3867 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'b01e266d247...391019': '分類'} == {'b01e266d247...391019': '分類'}
L3868 api.documents(document=key, w=reader)[0]["id"] == key → '81e9550caa00...43b5dae2b76db' == '81e9550caa00...43b5dae2b76db'
L3869 api.documents(document="b" * 32, w=reader) == [] → [] == []
L3870 api.documents(limit=1, w=reader)[0]["id"] == key → '81e9550caa00...43b5dae2b76db' == '81e9550caa00...43b5dae2b76db'
L3871 api.documents(after=key, w=reader) == [] → [] == []
L3872 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L3874 api.notices(w=reader)[0]["revision"] == first → '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3875 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L3876 api.personal_shelf("お気に入り", reader)[0]["id"] == key → '81e9550caa00...43b5dae2b76db' == '81e9550caa00...43b5dae2b76db'
L3877 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L3878 api.personal_shelf("お気に入り", reader) == [] → [] == []
L3879 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3881 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3882 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L3883 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L3886 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L3887 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L3888 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L3889 api.audit_export(document=key, w=auditor) → [{'id': 'y/81e9550caa004af489043b5dae2b76db/27aec84460e04ec0b9e00515e866a68a', 'trace': '562de43b-8ac1-4b64-89cb-cea34...', 'trace': 'dbf69624-b173-4115-8dbb-43bf954f3a5e', 'time': '2026-12-27T09:31:46.610631+00:00', 'actor': 'owner', ...}]
L3892 api.activity_detail(trace, w=reader) → [{'time': '2026-12-27T09:31:46.626690+00:00', 'kind': '回答参照', 'trace': '562de43b-8ac1-4b64-89cb-cea3449568db'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L3897 api.operator_inbox(admin)[0]["id"] == ticket["id"] → '8573943284ec...b8363b7461751' == '8573943284ec...b8363b7461751'
L3898 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L3899 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L3903 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L3910 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L3912 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L3915 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L3916 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L3929 document["published"] == first and document["access_epoch"] == 2 → ('1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3930 api.approval_preview(
        key,
        schemas.ApprovalPreview(
            applicant="owner",
            settings=schemas.Document(
                project=project["id"],
                expected=document["sequence"],
                steps=["person/reviewer"],
                request_access=True,
                access_steps=["project_leader"],
            ),
        ),
        owner,
    )["saved"]["publication"] == ["person/reviewer"] → ['person/reviewer'] == ['person/reviewer']
L3944 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L3948 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L3950 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L3953 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L3954 api.doc_read(key, w=reader)["id"] == first → '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3625 key not in self.saved → '1e5d80aa37664be9a809f3602104f44b' not in {'1e0aca01a06d4d12844580dd890374ea': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3964 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3965 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '1e5d80aa3766...9f3602104f44b' == '1e5d80aa3766...9f3602104f44b'
L3966 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L3977 old["published"] == first and old["draft"] is None → ('1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3978 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L3979 api.doc_read(key, w=reader)["id"] == first → '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3625 key not in self.saved → '31e5dc3bee3a426ab8b204c768939547' not in {'1e0aca01a06d4d12844580dd890374ea': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...4f44b': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3982 result["draft"] is None and result["published"] == first → (None is None and '1e0aca01a06d...580dd890374ea' == '1e0aca01a06d...580dd890374ea'
L3625 key not in self.saved → 'a619ddab66fc4c1680250684ef74a0c0' not in {'1e0aca01a06d4d12844580dd890374ea': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...39547': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3990 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('a619ddab66fc4c1680250684ef74a0c0' != '1e0aca01a06d4d12844580dd890374ea' and '2営業日' in '申請締切は2営業日以内。')
L3991 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['a619ddab66f...80dd890374ea'] == ['a619ddab66f...80dd890374ea']
L3992 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L3997 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4001 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4005 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4009 status["paused"] is False → False is False
L4013 status["closed"] is True → True is True
L4017 status["closed"] is False → False is False
L4020 api.rules(owner)[0]["id"] == rule["id"] → 'ed239e6cb152...898574b88a208' == 'ed239e6cb152...898574b88a208'
L4021 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4033 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4088 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('1088cd27a1ed...d3a1d01102369' == '1088cd27a1ed...d3a1d01102369'
L4092 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L3625 key not in self.saved → '5716dca57dd841f9bf63caf47516097a' not in {'1e0aca01a06d4d12844580dd890374ea': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...4a0c0': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4096 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '320bc5312fd8...1eb25bd45e0d7' == '320bc5312fd8...1eb25bd45e0d7'
L4097 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '1088cd27a1ed...d3a1d01102369' == '1088cd27a1ed...d3a1d01102369'
L4098 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4099 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...da18fb18f3'}]} == {'format_vers...da18fb18f3'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4114 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4115 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4116 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4119 api.current_hits(reader, native_hits) == [] → [] == []
L4120 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4134 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4141 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4142 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4152 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4161 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4191 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4198 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4204 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4207 api.doc_read(nk, source="検索", w=reader)["id"] == nr → '5716dca57dd8...3caf47516097a' == '5716dca57dd8...3caf47516097a'
L4208 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4209 api.notices(w=reader, limit=1) == [] → [] == []
L4210 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4211 api.documents(workspace=True, w=outsider) == [] → [] == []
L4217 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4219 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('e8a7ae3bfbc1...62239f41fd12a' == 'e8a7ae3bfbc1...62239f41fd12a'
L4222 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4226 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4232 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4236 result["statusCode"] == 403 → 403 == 403
L4240 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f0404c7ea50> is <fastapi.applications.FastAPI object at 0x7f0404c7ea50> and 'off' == 'off'
L4248 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4240 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f0404c7ea50> is <fastapi.applications.FastAPI object at 0x7f0404c7ea50> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4251 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4252 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4254 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

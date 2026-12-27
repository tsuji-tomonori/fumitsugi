# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3608 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L3615 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L3615 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L3615 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L3615 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3667 context.admin is False → False is False
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3660 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3661 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3673 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3674 db.renewals == 6 → 6 == 6
L3675 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L3690 api.me(owner)["admin"] is False → False is False
L3696 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L3704 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L3711 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L3712 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L3715 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L3720 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L3724 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L3726 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L3727 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L3733 api.approval_policy(admin)["steps"] == [] → [] == []
L3734 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L3749 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L3750 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L3755 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L3762 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L3763 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L3764 api.documents(w=reader) == [] → [] == []
L3765 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L3775 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L3777 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L3785 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L3786 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L3565 key not in self.saved → 'e24fa1a234ac450791bb8f9c092870f3' not in {}
L3797 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L3798 api.doc_read(key, w=reader)["id"] == first → 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3800 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L3801 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L3806 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'028beedbcf7...385054': '分類'} == {'028beedbcf7...385054': '分類'}
L3807 api.documents(document=key, w=reader)[0]["id"] == key → '1c6a555a67cb...1b2ca722ae145' == '1c6a555a67cb...1b2ca722ae145'
L3808 api.documents(document="b" * 32, w=reader) == [] → [] == []
L3809 api.documents(limit=1, w=reader)[0]["id"] == key → '1c6a555a67cb...1b2ca722ae145' == '1c6a555a67cb...1b2ca722ae145'
L3810 api.documents(after=key, w=reader) == [] → [] == []
L3811 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L3813 api.notices(w=reader)[0]["revision"] == first → 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3814 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L3815 api.personal_shelf("お気に入り", reader)[0]["id"] == key → '1c6a555a67cb...1b2ca722ae145' == '1c6a555a67cb...1b2ca722ae145'
L3816 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L3817 api.personal_shelf("お気に入り", reader) == [] → [] == []
L3818 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3820 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3821 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L3822 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L3825 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L3826 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L3827 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L3828 api.audit_export(document=key, w=auditor) → [{'id': 'y/1c6a555a67cb4ad69821b2ca722ae145/74745746fcd44523ada6f790e839dd35', 'trace': '22eb2cd1-69e8-4bb4-abd9-13653...', 'trace': '6074d4b8-5aa7-49df-a9ed-0e2ef9121ba0', 'time': '2026-12-27T07:52:45.274608+00:00', 'actor': 'owner', ...}]
L3831 api.activity_detail(trace, w=reader) → [{'time': '2026-12-27T07:52:45.291091+00:00', 'kind': '回答参照', 'trace': '22eb2cd1-69e8-4bb4-abd9-136534ac54f2'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L3836 api.operator_inbox(admin)[0]["id"] == ticket["id"] → '7e8e2286dcd0...e6db9d11e33d3' == '7e8e2286dcd0...e6db9d11e33d3'
L3837 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L3838 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L3842 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L3849 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L3851 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L3854 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L3855 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L3868 document["published"] == first and document["access_epoch"] == 2 → ('e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3869 api.approval_preview(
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
L3883 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L3887 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L3889 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L3892 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L3893 api.doc_read(key, w=reader)["id"] == first → 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3565 key not in self.saved → '4f6085890c2643a0ac341a6059c961a8' not in {'e24fa1a234ac450791bb8f9c092870f3': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3903 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3904 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '4f6085890c26...41a6059c961a8' == '4f6085890c26...41a6059c961a8'
L3905 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L3916 old["published"] == first and old["draft"] is None → ('e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3917 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L3918 api.doc_read(key, w=reader)["id"] == first → 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3565 key not in self.saved → '3c850f0aa773499c9b1e935ab9ef935f' not in {'e24fa1a234ac450791bb8f9c092870f3': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...961a8': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3921 result["draft"] is None and result["published"] == first → (None is None and 'e24fa1a234ac...b8f9c092870f3' == 'e24fa1a234ac...b8f9c092870f3'
L3565 key not in self.saved → '2cfc12aace3d498799850741ad52b190' not in {'e24fa1a234ac450791bb8f9c092870f3': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...f935f': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L3929 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('2cfc12aace3d498799850741ad52b190' != 'e24fa1a234ac450791bb8f9c092870f3' and '2営業日' in '申請締切は2営業日以内。')
L3930 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['2cfc12aace3...8f9c092870f3'] == ['2cfc12aace3...8f9c092870f3']
L3931 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L3936 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L3940 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L3944 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L3948 status["paused"] is False → False is False
L3952 status["closed"] is True → True is True
L3956 status["closed"] is False → False is False
L3959 api.rules(owner)[0]["id"] == rule["id"] → '62c0e511ef95...f7ebda3ba574a' == '62c0e511ef95...f7ebda3ba574a'
L3960 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L3972 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4027 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('29c757746e36...00ce560fead7e' == '29c757746e36...00ce560fead7e'
L4031 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L3565 key not in self.saved → '73cadb576a13486d9fcbcdc57f1d5411' not in {'e24fa1a234ac450791bb8f9c092870f3': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...2b190': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4035 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '01e1be4aef0c...7aa5ebab260af' == '01e1be4aef0c...7aa5ebab260af'
L4036 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '29c757746e36...00ce560fead7e' == '29c757746e36...00ce560fead7e'
L4037 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4038 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...105e8f405f'}]} == {'format_vers...105e8f405f'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4053 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4054 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4055 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4058 api.current_hits(reader, native_hits) == [] → [] == []
L4059 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4073 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4080 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4081 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4091 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4100 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4130 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4137 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4143 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4146 api.doc_read(nk, source="検索", w=reader)["id"] == nr → '73cadb576a13...bcdc57f1d5411' == '73cadb576a13...bcdc57f1d5411'
L4147 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4148 api.notices(w=reader, limit=1) == [] → [] == []
L4149 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4150 api.documents(workspace=True, w=outsider) == [] → [] == []
L4156 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4158 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('62af7f23066e...a327ad54e342f' == '62af7f23066e...a327ad54e342f'
L4161 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4165 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4171 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4175 result["statusCode"] == 403 → 403 == 403
L4179 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f790ba5f770> is <fastapi.applications.FastAPI object at 0x7f790ba5f770> and 'off' == 'off'
L4187 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4179 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f790ba5f770> is <fastapi.applications.FastAPI object at 0x7f790ba5f770> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4190 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4191 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4193 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

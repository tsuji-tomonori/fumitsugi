# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3714 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L3721 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L3721 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L3721 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L3721 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3774 context.admin is False → False is False
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3767 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3768 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3780 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3781 db.renewals == 7 → 7 == 7
L3782 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L3797 api.me(owner)["admin"] is False → False is False
L3803 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L3811 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L3818 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L3819 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L3822 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L3828 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L3832 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L3833 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L3835 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L3836 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L3842 api.approval_policy(admin)["steps"] == [] → [] == []
L3843 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L3858 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L3859 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L3864 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L3871 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L3872 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L3873 api.documents(w=reader) == [] → [] == []
L3874 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L3884 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L3886 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L3894 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L3895 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L3671 key not in self.saved → 'd5a9ba0aee8249adae83cfd4de99f611' not in {}
L3906 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L3907 api.doc_read(key, w=reader)["id"] == first → 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3909 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L3910 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L3915 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'028a91a5e1a...0c5321': '分類'} == {'028a91a5e1a...0c5321': '分類'}
L3916 api.documents(document=key, w=reader)[0]["id"] == key → 'c7b53c045232...00d1f9d8f50cb' == 'c7b53c045232...00d1f9d8f50cb'
L3917 api.documents(document="b" * 32, w=reader) == [] → [] == []
L3918 api.documents(limit=1, w=reader)[0]["id"] == key → 'c7b53c045232...00d1f9d8f50cb' == 'c7b53c045232...00d1f9d8f50cb'
L3919 api.documents(after=key, w=reader) == [] → [] == []
L3920 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L3922 api.notices(w=reader)[0]["revision"] == first → 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3923 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L3924 api.personal_shelf("お気に入り", reader)[0]["id"] == key → 'c7b53c045232...00d1f9d8f50cb' == 'c7b53c045232...00d1f9d8f50cb'
L3925 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L3926 api.personal_shelf("お気に入り", reader) == [] → [] == []
L3927 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3929 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3930 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L3931 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L3934 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L3935 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L3936 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L3937 api.audit_export(document=key, w=auditor) → [{'id': 'y/c7b53c0452324b73bb600d1f9d8f50cb/2132ac5225354aba841a4b375b43a3e2', 'trace': '365293e0-e81b-4424-abb5-771b8...', 'trace': '0e8cd5ab-a33a-401b-9069-e328022a28e7', 'time': '2026-12-27T12:31:45.257314+00:00', 'actor': 'owner', ...}]
L3940 api.activity_detail(trace, w=reader) → [{'time': '2026-12-27T12:31:45.272880+00:00', 'kind': '回答参照', 'trace': '365293e0-e81b-4424-abb5-771b84c31dd8'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L3945 api.operator_inbox(admin)[0]["id"] == ticket["id"] → 'cb95017f4fc4...ca08705c2e841' == 'cb95017f4fc4...ca08705c2e841'
L3946 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L3947 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L3951 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L3958 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L3960 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L3963 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L3964 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L3977 document["published"] == first and document["access_epoch"] == 2 → ('d5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3978 api.approval_preview(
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
L3992 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L3996 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L3998 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4001 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4002 api.doc_read(key, w=reader)["id"] == first → 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3671 key not in self.saved → 'ee8305e53dd4484294c641817e2ba319' not in {'d5a9ba0aee8249adae83cfd4de99f611': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4012 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('d5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L4013 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → 'ee8305e53dd4...641817e2ba319' == 'ee8305e53dd4...641817e2ba319'
L4014 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4025 old["published"] == first and old["draft"] is None → ('d5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L4026 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4027 api.doc_read(key, w=reader)["id"] == first → 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3671 key not in self.saved → 'e2c81890e28d404c95a5d0bd03613949' not in {'d5a9ba0aee8249adae83cfd4de99f611': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...ba319': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4030 result["draft"] is None and result["published"] == first → (None is None and 'd5a9ba0aee82...3cfd4de99f611' == 'd5a9ba0aee82...3cfd4de99f611'
L3671 key not in self.saved → 'cef25facaa4744bb8ffe286f151a0069' not in {'d5a9ba0aee8249adae83cfd4de99f611': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...13949': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4038 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('cef25facaa4744bb8ffe286f151a0069' != 'd5a9ba0aee8249adae83cfd4de99f611' and '2営業日' in '申請締切は2営業日以内。')
L4039 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['cef25facaa4...cfd4de99f611'] == ['cef25facaa4...cfd4de99f611']
L4040 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4045 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4049 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4053 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4057 status["paused"] is False → False is False
L4061 status["closed"] is True → True is True
L4065 status["closed"] is False → False is False
L4068 api.rules(owner)[0]["id"] == rule["id"] → 'abdff0531bea...69f77628ef8c2' == 'abdff0531bea...69f77628ef8c2'
L4069 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4081 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4136 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('24d6c531611d...4f1472ad7c306' == '24d6c531611d...4f1472ad7c306'
L4140 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L3671 key not in self.saved → 'd8eab8c291374d119d2db7900db05e05' not in {'d5a9ba0aee8249adae83cfd4de99f611': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...a0069': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4144 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → 'f9e38df482d3...d2cbb21311eff' == 'f9e38df482d3...d2cbb21311eff'
L4145 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '24d6c531611d...4f1472ad7c306' == '24d6c531611d...4f1472ad7c306'
L4146 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4147 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...65d139ab5a'}]} == {'format_vers...65d139ab5a'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4162 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4163 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4164 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4167 api.current_hits(reader, native_hits) == [] → [] == []
L4168 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4182 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4189 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4190 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4200 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4209 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4239 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4246 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4252 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4255 api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'd8eab8c29137...db7900db05e05' == 'd8eab8c29137...db7900db05e05'
L4256 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4257 api.notices(w=reader, limit=1) == [] → [] == []
L4258 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4259 api.documents(workspace=True, w=outsider) == [] → [] == []
L4265 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4267 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('c0e4cf512ccb...87c3d392bd544' == 'c0e4cf512ccb...87c3d392bd544'
L4270 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4274 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4280 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4284 result["statusCode"] == 403 → 403 == 403
L4288 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f6a7a85f0e0> is <fastapi.applications.FastAPI object at 0x7f6a7a85f0e0> and 'off' == 'off'
L4296 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4288 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f6a7a85f0e0> is <fastapi.applications.FastAPI object at 0x7f6a7a85f0e0> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4299 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4300 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4302 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

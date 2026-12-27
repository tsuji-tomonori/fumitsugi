# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3719 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L3726 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L3726 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L3726 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L3726 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L3779 context.admin is False → False is False
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3772 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L3773 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L3785 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L3786 db.renewals == 7 → 7 == 7
L3787 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L3802 api.me(owner)["admin"] is False → False is False
L3808 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L3816 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L3823 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L3824 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L3827 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L3833 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L3837 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L3838 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L3840 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L3841 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L3847 api.approval_policy(admin)["steps"] == [] → [] == []
L3848 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L3863 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L3864 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L3869 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L3876 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L3877 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L3878 api.documents(w=reader) == [] → [] == []
L3879 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L3889 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L3891 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L3899 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L3900 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L3676 key not in self.saved → 'ce48edcafbdf462481073fbe3a31e54f' not in {}
L3911 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L3912 api.doc_read(key, w=reader)["id"] == first → 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3914 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L3915 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L3920 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'566226b7b7a...68f18f': '分類'} == {'566226b7b7a...68f18f': '分類'}
L3921 api.documents(document=key, w=reader)[0]["id"] == key → 'e17991523c45...6021d273f3a77' == 'e17991523c45...6021d273f3a77'
L3922 api.documents(document="b" * 32, w=reader) == [] → [] == []
L3923 api.documents(limit=1, w=reader)[0]["id"] == key → 'e17991523c45...6021d273f3a77' == 'e17991523c45...6021d273f3a77'
L3924 api.documents(after=key, w=reader) == [] → [] == []
L3925 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L3927 api.notices(w=reader)[0]["revision"] == first → 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3928 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L3929 api.personal_shelf("お気に入り", reader)[0]["id"] == key → 'e17991523c45...6021d273f3a77' == 'e17991523c45...6021d273f3a77'
L3930 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L3931 api.personal_shelf("お気に入り", reader) == [] → [] == []
L3932 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3934 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3935 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L3936 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L3939 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L3940 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L3941 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L3942 api.audit_export(document=key, w=auditor) → [{'id': 'y/e17991523c454067b8a6021d273f3a77/c6bfba23782a4fb886351e4b0c8becb1', 'trace': 'ccba60ba-d0d4-49f0-b5f5-0c134...', 'trace': 'f6138724-fe15-4a2f-acfb-da001bc59046', 'time': '2026-12-27T16:39:59.650801+00:00', 'actor': 'owner', ...}]
L3945 api.activity_detail(trace, w=reader) → [{'time': '2026-12-27T16:39:59.663830+00:00', 'kind': '回答参照', 'trace': 'ccba60ba-d0d4-49f0-b5f5-0c1344d6a602'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L3950 api.operator_inbox(admin)[0]["id"] == ticket["id"] → '9c88b4b76636...bebccfffd5aed' == '9c88b4b76636...bebccfffd5aed'
L3951 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L3952 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L3956 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L3963 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L3965 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L3968 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L3969 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L3982 document["published"] == first and document["access_epoch"] == 2 → ('ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3983 api.approval_preview(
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
L3997 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4001 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4003 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4006 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4007 api.doc_read(key, w=reader)["id"] == first → 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3676 key not in self.saved → 'a7eb8c91cbd143298b5cb7392770cfb2' not in {'ce48edcafbdf462481073fbe3a31e54f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4017 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L4018 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → 'a7eb8c91cbd1...cb7392770cfb2' == 'a7eb8c91cbd1...cb7392770cfb2'
L4019 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4030 old["published"] == first and old["draft"] is None → ('ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L4031 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4032 api.doc_read(key, w=reader)["id"] == first → 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3676 key not in self.saved → '69474f51d247437eb879e7ced3243746' not in {'ce48edcafbdf462481073fbe3a31e54f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...0cfb2': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4035 result["draft"] is None and result["published"] == first → (None is None and 'ce48edcafbdf...73fbe3a31e54f' == 'ce48edcafbdf...73fbe3a31e54f'
L3676 key not in self.saved → '95fd39999d744689843102a28870e590' not in {'ce48edcafbdf462481073fbe3a31e54f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...43746': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4043 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('95fd39999d744689843102a28870e590' != 'ce48edcafbdf462481073fbe3a31e54f' and '2営業日' in '申請締切は2営業日以内。')
L4044 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['95fd39999d7...3fbe3a31e54f'] == ['95fd39999d7...3fbe3a31e54f']
L4045 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4050 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4054 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4058 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4062 status["paused"] is False → False is False
L4066 status["closed"] is True → True is True
L4070 status["closed"] is False → False is False
L4073 api.rules(owner)[0]["id"] == rule["id"] → '78f35e849485...6ea2f8dda4fd9' == '78f35e849485...6ea2f8dda4fd9'
L4074 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4086 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4141 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('5514dd112bb3...27c62937fd03c' == '5514dd112bb3...27c62937fd03c'
L4145 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L3676 key not in self.saved → 'a09df4db17634804a50874bedd3ae607' not in {'ce48edcafbdf462481073fbe3a31e54f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...0e590': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4149 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '0e472e610a09...55167a3908114' == '0e472e610a09...55167a3908114'
L4150 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '5514dd112bb3...27c62937fd03c' == '5514dd112bb3...27c62937fd03c'
L4151 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4152 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...2f8f7c4b2e'}]} == {'format_vers...2f8f7c4b2e'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4167 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4168 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4169 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4172 api.current_hits(reader, native_hits) == [] → [] == []
L4173 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4187 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4194 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4195 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4205 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4214 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4244 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4251 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4257 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4260 api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'a09df4db1763...874bedd3ae607' == 'a09df4db1763...874bedd3ae607'
L4261 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4262 api.notices(w=reader, limit=1) == [] → [] == []
L4263 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4264 api.documents(workspace=True, w=outsider) == [] → [] == []
L4270 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4272 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('fe32a0c9fa40...c2de8c5830616' == 'fe32a0c9fa40...c2de8c5830616'
L4275 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4279 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4285 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4289 result["statusCode"] == 403 → 403 == 403
L4293 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7ff438792f90> is <fastapi.applications.FastAPI object at 0x7ff438792f90> and 'off' == 'off'
L4301 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4293 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7ff438792f90> is <fastapi.applications.FastAPI object at 0x7ff438792f90> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4304 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4305 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4307 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

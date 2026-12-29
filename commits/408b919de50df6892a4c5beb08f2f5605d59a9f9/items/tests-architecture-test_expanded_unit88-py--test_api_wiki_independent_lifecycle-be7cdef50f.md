# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4453 authentication.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4460 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, True) == ('owner', True, True)
L4460 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', False, True) == ('owner', False, True)
L4460 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, False) == ('owner', True, False)
L4460 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4518 context.admin is False → False is False
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4511 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4512 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4524 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4525 db.renewals == 7 → 7 == 7
L4526 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4541 profiles_api.me(owner)["admin"] is False → False is False
L4547 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4555 (
        profiles_api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4562 profiles_api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4563 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4566 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4572 (
        profiles_api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"]
        == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4577 profiles_api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4578 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4580 sorted(x["id"] for x in profiles_api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4581 (
        profiles_api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)[
            "generation"
        ]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4589 approvals_api.approval_policy(admin)["steps"] == [] → [] == []
L4590 approvals_api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4607 [g["name"] for g in organizations_api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4608 [p["subject"] for p in organizations_api.group_members(project["id"], admin)] == [
        "owner",
        "reviewer",
        "writer",
    ] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4617 organizations_api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4624 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4625 documents_api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4626 documents_api.documents(w=reader) == [] → [] == []
L4627 publication_api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4637 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4639 publication_api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4647 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4648 publication_api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L4410 key not in self.saved → '29650d2447d64388a4b78dcd90bcd3fb' not in {}
L4659 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4660 documents_api.doc_read(key, w=reader)["id"] == first → '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4662 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4663 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4668 documents_api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'700ae95dc57...68490c': '分類'} == {'700ae95dc57...68490c': '分類'}
L4669 documents_api.documents(document=key, w=reader)[0]["id"] == key → '2e47cd77732e...ab847da4a5911' == '2e47cd77732e...ab847da4a5911'
L4670 documents_api.documents(document="b" * 32, w=reader) == [] → [] == []
L4671 documents_api.documents(limit=1, w=reader)[0]["id"] == key → '2e47cd77732e...ab847da4a5911' == '2e47cd77732e...ab847da4a5911'
L4672 documents_api.documents(after=key, w=reader) == [] → [] == []
L4353 kind == "doc" → 'doc' == 'doc'
L4369 kind == "doc" → 'doc' == 'doc'
L4673 documents_api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4675 announcements_api.notices(w=reader)[0]["revision"] == first → '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4676 documents_api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {
        "favorite": True
    } → {'favorite': True} == {'favorite': True}
L4679 documents_api.personal_shelf("お気に入り", reader)[0]["id"] == key → '2e47cd77732e...ab847da4a5911' == '2e47cd77732e...ab847da4a5911'
L4680 documents_api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {
        "favorite": False
    } → {'favorite': False} == {'favorite': False}
L4683 documents_api.personal_shelf("お気に入り", reader) == [] → [] == []
L4684 knowledge_api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4686 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4687 documents_api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4688 documents_api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4691 any(r["kind"] == "回答参照" for r in documents_api.audit(key, w=auditor)) → True
L4692 reports_api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4693 reports_api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4694 reports_api.audit_export(document=key, w=auditor) → [{'id': 'y/2e47cd77732e4842bb4ab847da4a5911/7b442cfc27f84228914b327629e819ef', 'trace': 'a195ff0c-cb66-4313-b04c-0b69e...', 'trace': '991bbe9d-9b7a-4430-a49c-e0fec75b4733', 'time': '2026-12-29T08:24:40.203837+00:00', 'actor': 'owner', ...}]
L4697 inquiries_api.activity_detail(trace, w=reader) → [{'time': '2026-12-29T08:24:40.221726+00:00', 'kind': '回答参照', 'trace': 'a195ff0c-cb66-4313-b04c-0b69e1bd8689'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4702 inquiries_api.operator_inbox(admin)[0]["id"] == ticket["id"] → 'c3348c4e93e1...3f3950edc3096' == 'c3348c4e93e1...3f3950edc3096'
L4703 inquiries_api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4704 (
        inquiries_api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)[
            "status"
        ]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4710 (
        inquiries_api.inquiry_action(
            ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin
        )["status"]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4717 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4719 announcements_api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4722 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4723 announcements_api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)[
        "sent"
    ] → True
L4738 document["published"] == first and document["access_epoch"] == 2 → ('29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4739 documents_api.approval_preview(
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
L4753 documents_api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4757 approvals_api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4761 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4766 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4767 documents_api.doc_read(key, w=reader)["id"] == first → '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4410 key not in self.saved → '5a533b192e1040dcbace5aa8861f61cb' not in {'29650d2447d64388a4b78dcd90bcd3fb': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4777 waiting["published"] == first and documents_api.doc_read(key, w=reader)["id"] == first → ('29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4778 documents_api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '5a533b192e10...e5aa8861f61cb' == '5a533b192e10...e5aa8861f61cb'
L4779 (
        documents_api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4792 old["published"] == first and old["draft"] is None → ('29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4793 documents_api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4794 documents_api.doc_read(key, w=reader)["id"] == first → '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4410 key not in self.saved → '2077791edb8e426b9387e420f7fd4ec6' not in {'29650d2447d64388a4b78dcd90bcd3fb': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...f61cb': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4799 result["draft"] is None and result["published"] == first → (None is None and '29650d2447d6...78dcd90bcd3fb' == '29650d2447d6...78dcd90bcd3fb'
L4410 key not in self.saved → '9e959f1a56e743aaac16eb8b8ec996f5' not in {'29650d2447d64388a4b78dcd90bcd3fb': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...d4ec6': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4807 second != first and "2営業日" in documents_api.doc_read(key, w=reader)["sections"][0]["text"] → ('9e959f1a56e743aaac16eb8b8ec996f5' != '29650d2447d64388a4b78dcd90bcd3fb' and '2営業日' in '申請締切は2営業日以内。')
L4808 [r["id"] for r in publication_api.public_history(key, owner)] == [second, first] → ['9e959f1a56e...8dcd90bcd3fb'] == ['9e959f1a56e...8dcd90bcd3fb']
L4809 publication_api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4814 (
        approvals_api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)[
            "status"
        ]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4820 knowledge_api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4824 status["paused"] is True and documents_api.documents(w=reader) == [] → (True is True and [] == []
L4828 status["paused"] is False → False is False
L4832 status["closed"] is True → True is True
L4836 status["closed"] is False → False is False
L4839 regulations_api.rules(owner)[0]["id"] == rule["id"] → '83b4c1987f03...6165bd0079e40' == '83b4c1987f03...6165bd0079e40'
L4840 regulations_api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4852 regulations_api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4907 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('bfad7ac6465f...80abe6c2c7af4' == 'bfad7ac6465f...80abe6c2c7af4'
L4911 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L4410 key not in self.saved → 'd86bbc720c1c4a2f82b7536d8def8268' not in {'29650d2447d64388a4b78dcd90bcd3fb': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...996f5': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4915 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → 'bdbd49b408bd...d6fa30c85a2e4' == 'bdbd49b408bd...d6fa30c85a2e4'
L4916 documents_api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → 'bfad7ac6465f...80abe6c2c7af4' == 'bfad7ac6465f...80abe6c2c7af4'
L4917 documents_api.download(
        nk, "cover.png", revision=nr, purpose="cover", w=reader
    ).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4920 publication_api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...ae78552ecd'}]} == {'format_vers...ae78552ecd'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4937 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4938 citations.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4939 all("_native_stamp" not in citations.public_hit(r) for r in evidence) → True
L4942 citations.current_hits(reader, native_hits) == [] → [] == []
L4943 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4957 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4964 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4965 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4975 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4984 citations.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L5014 citations.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L5021 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L5027 documents_api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L5030 documents_api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'd86bbc720c1c...7536d8def8268' == 'd86bbc720c1c...7536d8def8268'
L5031 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L5032 announcements_api.notices(w=reader, limit=1) == [] → [] == []
L5033 documents_api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L5034 documents_api.documents(workspace=True, w=outsider) == [] → [] == []
L5040 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L5044 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('55b989b92233...222c168036d62' == '55b989b92233...222c168036d62'
L5047 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L5051 (
        organizations_api.invite_member(
            schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin
        )["id"]
        == "invited"
    ) → 'invited' == 'invited'
L5057 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L5061 result["statusCode"] == 403 → 403 == 403
L5065 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7fc19e73b4d0> is <fastapi.applications.FastAPI object at 0x7fc19e73b4d0> and 'off' == 'off'
L5073 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L5065 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7fc19e73b4d0> is <fastapi.applications.FastAPI object at 0x7fc19e73b4d0> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L5076 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L5077 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L5079 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

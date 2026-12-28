# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4450 authentication.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4457 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, True) == ('owner', True, True)
L4457 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', False, True) == ('owner', False, True)
L4457 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, False) == ('owner', True, False)
L4457 (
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
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4515 context.admin is False → False is False
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4508 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4509 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4521 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4522 db.renewals == 7 → 7 == 7
L4523 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4538 profiles_api.me(owner)["admin"] is False → False is False
L4544 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4552 (
        profiles_api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4559 profiles_api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4560 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4563 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4569 (
        profiles_api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"]
        == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4574 profiles_api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4575 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4577 sorted(x["id"] for x in profiles_api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4578 (
        profiles_api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)[
            "generation"
        ]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4586 approvals_api.approval_policy(admin)["steps"] == [] → [] == []
L4587 approvals_api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4604 [g["name"] for g in organizations_api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4605 [p["subject"] for p in organizations_api.group_members(project["id"], admin)] == [
        "owner",
        "reviewer",
        "writer",
    ] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4614 organizations_api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4621 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4622 documents_api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4623 documents_api.documents(w=reader) == [] → [] == []
L4624 publication_api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4634 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4636 publication_api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4644 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4645 publication_api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L4407 key not in self.saved → 'd849ab0b2ce044d8a039fbd966a84448' not in {}
L4656 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4657 documents_api.doc_read(key, w=reader)["id"] == first → 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4659 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4660 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4665 documents_api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'f108dad9ea5...6f647d': '分類'} == {'f108dad9ea5...6f647d': '分類'}
L4666 documents_api.documents(document=key, w=reader)[0]["id"] == key → '202f761ee06a...37d604792f839' == '202f761ee06a...37d604792f839'
L4667 documents_api.documents(document="b" * 32, w=reader) == [] → [] == []
L4668 documents_api.documents(limit=1, w=reader)[0]["id"] == key → '202f761ee06a...37d604792f839' == '202f761ee06a...37d604792f839'
L4669 documents_api.documents(after=key, w=reader) == [] → [] == []
L4350 kind == "doc" → 'doc' == 'doc'
L4366 kind == "doc" → 'doc' == 'doc'
L4670 documents_api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4672 announcements_api.notices(w=reader)[0]["revision"] == first → 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4673 documents_api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {
        "favorite": True
    } → {'favorite': True} == {'favorite': True}
L4676 documents_api.personal_shelf("お気に入り", reader)[0]["id"] == key → '202f761ee06a...37d604792f839' == '202f761ee06a...37d604792f839'
L4677 documents_api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {
        "favorite": False
    } → {'favorite': False} == {'favorite': False}
L4680 documents_api.personal_shelf("お気に入り", reader) == [] → [] == []
L4681 knowledge_api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4683 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4684 documents_api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4685 documents_api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4688 any(r["kind"] == "回答参照" for r in documents_api.audit(key, w=auditor)) → True
L4689 reports_api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4690 reports_api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4691 reports_api.audit_export(document=key, w=auditor) → [{'id': 'y/202f761ee06a4f9388737d604792f839/695367d1385c4dc097d899b02bd8503a', 'trace': '401cb024-a44e-477e-a9df-d0219...', 'trace': 'ebf2158c-2fd1-4df7-84ad-121b0130a973', 'time': '2026-12-28T22:21:14.021691+00:00', 'actor': 'owner', ...}]
L4694 inquiries_api.activity_detail(trace, w=reader) → [{'time': '2026-12-28T22:21:14.033394+00:00', 'kind': '回答参照', 'trace': '401cb024-a44e-477e-a9df-d021949675b0'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4699 inquiries_api.operator_inbox(admin)[0]["id"] == ticket["id"] → '048d48f663b6...d23ba15d70d33' == '048d48f663b6...d23ba15d70d33'
L4700 inquiries_api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4701 (
        inquiries_api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)[
            "status"
        ]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4707 (
        inquiries_api.inquiry_action(
            ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin
        )["status"]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4714 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4716 announcements_api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4719 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4720 announcements_api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)[
        "sent"
    ] → True
L4735 document["published"] == first and document["access_epoch"] == 2 → ('d849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4736 documents_api.approval_preview(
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
L4750 documents_api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4754 approvals_api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4758 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4763 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4764 documents_api.doc_read(key, w=reader)["id"] == first → 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4407 key not in self.saved → '738bcbb5c1df49258804ccd63ee0c7eb' not in {'d849ab0b2ce044d8a039fbd966a84448': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4774 waiting["published"] == first and documents_api.doc_read(key, w=reader)["id"] == first → ('d849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4775 documents_api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '738bcbb5c1df...4ccd63ee0c7eb' == '738bcbb5c1df...4ccd63ee0c7eb'
L4776 (
        documents_api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4789 old["published"] == first and old["draft"] is None → ('d849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4790 documents_api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4791 documents_api.doc_read(key, w=reader)["id"] == first → 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4407 key not in self.saved → 'a53e6e7bf38a462581f6a435ef0f0943' not in {'d849ab0b2ce044d8a039fbd966a84448': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...0c7eb': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4796 result["draft"] is None and result["published"] == first → (None is None and 'd849ab0b2ce0...9fbd966a84448' == 'd849ab0b2ce0...9fbd966a84448'
L4407 key not in self.saved → 'ecbcffa7d8f54a20becbf1213778f50a' not in {'d849ab0b2ce044d8a039fbd966a84448': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...f0943': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4804 second != first and "2営業日" in documents_api.doc_read(key, w=reader)["sections"][0]["text"] → ('ecbcffa7d8f54a20becbf1213778f50a' != 'd849ab0b2ce044d8a039fbd966a84448' and '2営業日' in '申請締切は2営業日以内。')
L4805 [r["id"] for r in publication_api.public_history(key, owner)] == [second, first] → ['ecbcffa7d8f...fbd966a84448'] == ['ecbcffa7d8f...fbd966a84448']
L4806 publication_api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4811 (
        approvals_api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)[
            "status"
        ]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4817 knowledge_api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4821 status["paused"] is True and documents_api.documents(w=reader) == [] → (True is True and [] == []
L4825 status["paused"] is False → False is False
L4829 status["closed"] is True → True is True
L4833 status["closed"] is False → False is False
L4836 regulations_api.rules(owner)[0]["id"] == rule["id"] → 'cfce2079cb7a...f725b5c4d82d4' == 'cfce2079cb7a...f725b5c4d82d4'
L4837 regulations_api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4849 regulations_api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4904 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('0a39c3058ea9...8b3cd7a37fb92' == '0a39c3058ea9...8b3cd7a37fb92'
L4908 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L4407 key not in self.saved → '9b4ca4e28050427a9df161ffb858a212' not in {'d849ab0b2ce044d8a039fbd966a84448': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...8f50a': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4912 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '3d718cba9442...68777d752ef03' == '3d718cba9442...68777d752ef03'
L4913 documents_api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '0a39c3058ea9...8b3cd7a37fb92' == '0a39c3058ea9...8b3cd7a37fb92'
L4914 documents_api.download(
        nk, "cover.png", revision=nr, purpose="cover", w=reader
    ).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4917 publication_api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...fe3966a6ac'}]} == {'format_vers...fe3966a6ac'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4934 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4935 citations.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4936 all("_native_stamp" not in citations.public_hit(r) for r in evidence) → True
L4939 citations.current_hits(reader, native_hits) == [] → [] == []
L4940 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4954 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4961 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4962 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4972 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4981 citations.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L5011 citations.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L5018 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L5024 documents_api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L5027 documents_api.doc_read(nk, source="検索", w=reader)["id"] == nr → '9b4ca4e28050...161ffb858a212' == '9b4ca4e28050...161ffb858a212'
L5028 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L5029 announcements_api.notices(w=reader, limit=1) == [] → [] == []
L5030 documents_api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L5031 documents_api.documents(workspace=True, w=outsider) == [] → [] == []
L5037 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L5041 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('f7b6b97dcbf3...9b8c160dddec0' == 'f7b6b97dcbf3...9b8c160dddec0'
L5044 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L5048 (
        organizations_api.invite_member(
            schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin
        )["id"]
        == "invited"
    ) → 'invited' == 'invited'
L5054 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L5058 result["statusCode"] == 403 → 403 == 403
L5062 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8a72a3b620> is <fastapi.applications.FastAPI object at 0x7f8a72a3b620> and 'off' == 'off'
L5070 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L5062 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8a72a3b620> is <fastapi.applications.FastAPI object at 0x7f8a72a3b620> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L5073 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L5074 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L5076 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

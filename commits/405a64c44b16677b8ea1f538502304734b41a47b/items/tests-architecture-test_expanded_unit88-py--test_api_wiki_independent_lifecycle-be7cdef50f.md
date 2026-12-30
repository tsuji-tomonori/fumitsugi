# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4454 authentication.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4461 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, True) == ('owner', True, True)
L4461 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', False, True) == ('owner', False, True)
L4461 (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        ) → ('owner', True, False) == ('owner', True, False)
L4461 (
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
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4519 context.admin is False → False is False
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4512 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4513 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4525 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4526 db.renewals == 7 → 7 == 7
L4527 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4542 profiles_api.me(owner)["admin"] is False → False is False
L4548 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4556 (
        profiles_api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4563 profiles_api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4564 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4567 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4573 (
        profiles_api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"]
        == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4578 profiles_api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4579 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4581 sorted(x["id"] for x in profiles_api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4582 (
        profiles_api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)[
            "generation"
        ]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4590 approvals_api.approval_policy(admin)["steps"] == [] → [] == []
L4591 approvals_api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4608 [g["name"] for g in organizations_api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4609 [p["subject"] for p in organizations_api.group_members(project["id"], admin)] == [
        "owner",
        "reviewer",
        "writer",
    ] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4618 organizations_api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4625 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4626 documents_api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4627 documents_api.documents(w=reader) == [] → [] == []
L4628 publication_api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4638 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4640 publication_api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4648 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4649 publication_api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L4411 key not in self.saved → '5275173b74344070adbea9ca4b43bc9b' not in {}
L4660 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4661 documents_api.doc_read(key, w=reader)["id"] == first → '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4663 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4664 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4669 documents_api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'932ba9e9a5f...772a42': '分類'} == {'932ba9e9a5f...772a42': '分類'}
L4670 documents_api.documents(document=key, w=reader)[0]["id"] == key → '5b8f648da715...f48eb70a7b402' == '5b8f648da715...f48eb70a7b402'
L4671 documents_api.documents(document="b" * 32, w=reader) == [] → [] == []
L4672 documents_api.documents(limit=1, w=reader)[0]["id"] == key → '5b8f648da715...f48eb70a7b402' == '5b8f648da715...f48eb70a7b402'
L4673 documents_api.documents(after=key, w=reader) == [] → [] == []
L4354 kind == "doc" → 'doc' == 'doc'
L4370 kind == "doc" → 'doc' == 'doc'
L4674 documents_api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4676 announcements_api.notices(w=reader)[0]["revision"] == first → '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4677 documents_api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {
        "favorite": True
    } → {'favorite': True} == {'favorite': True}
L4680 documents_api.personal_shelf("お気に入り", reader)[0]["id"] == key → '5b8f648da715...f48eb70a7b402' == '5b8f648da715...f48eb70a7b402'
L4681 documents_api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {
        "favorite": False
    } → {'favorite': False} == {'favorite': False}
L4684 documents_api.personal_shelf("お気に入り", reader) == [] → [] == []
L4685 knowledge_api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4687 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4688 documents_api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4689 documents_api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4692 any(r["kind"] == "回答参照" for r in documents_api.audit(key, w=auditor)) → True
L4693 reports_api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4694 reports_api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4695 reports_api.audit_export(document=key, w=auditor) → [{'id': 'y/5b8f648da715471ca2df48eb70a7b402/e09ab3cdcf2b47ff9e6b11083fd8b4a8', 'trace': 'eba40f55-5786-4408-83c1-7b5a2...', 'trace': '59e01422-e7fe-43c9-b26e-25bc6b5467e3', 'time': '2026-12-30T09:50:05.768287+00:00', 'actor': 'owner', ...}]
L4698 inquiries_api.activity_detail(trace, w=reader) → [{'time': '2026-12-30T09:50:05.778987+00:00', 'kind': '回答参照', 'trace': 'eba40f55-5786-4408-83c1-7b5a2b17e574'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4703 inquiries_api.operator_inbox(admin)[0]["id"] == ticket["id"] → '8906a848b5f0...39366e69863ab' == '8906a848b5f0...39366e69863ab'
L4704 inquiries_api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4705 (
        inquiries_api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)[
            "status"
        ]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4711 (
        inquiries_api.inquiry_action(
            ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin
        )["status"]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4718 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4720 announcements_api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4723 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4724 announcements_api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)[
        "sent"
    ] → True
L4739 document["published"] == first and document["access_epoch"] == 2 → ('5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4740 documents_api.approval_preview(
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
L4754 documents_api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4758 approvals_api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4762 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4767 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4768 documents_api.doc_read(key, w=reader)["id"] == first → '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4411 key not in self.saved → '26cf002e24db451098aae4b86cc94aa1' not in {'5275173b74344070adbea9ca4b43bc9b': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4778 waiting["published"] == first and documents_api.doc_read(key, w=reader)["id"] == first → ('5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4779 documents_api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '26cf002e24db...ae4b86cc94aa1' == '26cf002e24db...ae4b86cc94aa1'
L4780 (
        documents_api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4793 old["published"] == first and old["draft"] is None → ('5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4794 documents_api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4795 documents_api.doc_read(key, w=reader)["id"] == first → '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4411 key not in self.saved → '0532e703f73146358c24cda2a5408d58' not in {'5275173b74344070adbea9ca4b43bc9b': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...94aa1': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4800 result["draft"] is None and result["published"] == first → (None is None and '5275173b7434...ea9ca4b43bc9b' == '5275173b7434...ea9ca4b43bc9b'
L4411 key not in self.saved → '950833948d104a9ab501b2944598fa43' not in {'5275173b74344070adbea9ca4b43bc9b': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...08d58': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4808 second != first and "2営業日" in documents_api.doc_read(key, w=reader)["sections"][0]["text"] → ('950833948d104a9ab501b2944598fa43' != '5275173b74344070adbea9ca4b43bc9b' and '2営業日' in '申請締切は2営業日以内。')
L4809 [r["id"] for r in publication_api.public_history(key, owner)] == [second, first] → ['950833948d1...a9ca4b43bc9b'] == ['950833948d1...a9ca4b43bc9b']
L4810 publication_api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4815 (
        approvals_api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)[
            "status"
        ]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4821 knowledge_api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4825 status["paused"] is True and documents_api.documents(w=reader) == [] → (True is True and [] == []
L4829 status["paused"] is False → False is False
L4833 status["closed"] is True → True is True
L4837 status["closed"] is False → False is False
L4840 regulations_api.rules(owner)[0]["id"] == rule["id"] → '5804b5fa0eee...a0029282c6e7c' == '5804b5fa0eee...a0029282c6e7c'
L4841 regulations_api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4853 regulations_api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4908 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('300861ae396e...fd83605c5d7f9' == '300861ae396e...fd83605c5d7f9'
L4912 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L4411 key not in self.saved → 'a28b8c6fe88d41b6b6446bd0580c2cbc' not in {'5275173b74344070adbea9ca4b43bc9b': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...8fa43': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4916 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → 'a2a87395753d...6924224ec2ac3' == 'a2a87395753d...6924224ec2ac3'
L4917 documents_api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '300861ae396e...fd83605c5d7f9' == '300861ae396e...fd83605c5d7f9'
L4918 documents_api.download(
        nk, "cover.png", revision=nr, purpose="cover", w=reader
    ).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4921 publication_api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...ab3d2462bb'}]} == {'format_vers...ab3d2462bb'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4938 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4939 citations.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4940 all("_native_stamp" not in citations.public_hit(r) for r in evidence) → True
L4943 citations.current_hits(reader, native_hits) == [] → [] == []
L4944 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4958 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4965 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4966 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4976 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4985 citations.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L5015 citations.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L5022 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L5028 documents_api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L5031 documents_api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'a28b8c6fe88d...46bd0580c2cbc' == 'a28b8c6fe88d...46bd0580c2cbc'
L5032 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L5033 announcements_api.notices(w=reader, limit=1) == [] → [] == []
L5034 documents_api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L5035 documents_api.documents(workspace=True, w=outsider) == [] → [] == []
L5041 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L5045 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('8221965239aa...1a8f6a5c9c5db' == '8221965239aa...1a8f6a5c9c5db'
L5048 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L5052 (
        organizations_api.invite_member(
            schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin
        )["id"]
        == "invited"
    ) → 'invited' == 'invited'
L5058 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L5062 result["statusCode"] == 403 → 403 == 403
L5066 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8d9553d940> is <fastapi.applications.FastAPI object at 0x7f8d9553d940> and 'off' == 'off'
L5074 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L5066 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8d9553d940> is <fastapi.applications.FastAPI object at 0x7f8d9553d940> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L5077 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L5078 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L5080 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

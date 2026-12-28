# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4365 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4372 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L4372 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L4372 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L4372 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4425 context.admin is False → False is False
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4418 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4419 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4431 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4432 db.renewals == 7 → 7 == 7
L4433 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4448 api.me(owner)["admin"] is False → False is False
L4454 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4462 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4469 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4470 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4473 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4479 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4483 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4484 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4486 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4487 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4493 api.approval_policy(admin)["steps"] == [] → [] == []
L4494 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4509 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4510 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4515 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4522 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4523 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4524 api.documents(w=reader) == [] → [] == []
L4525 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4535 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4537 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4545 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4546 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L4322 key not in self.saved → '4d9005128c9a4b33bb3ced94faab612f' not in {}
L4557 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4558 api.doc_read(key, w=reader)["id"] == first → '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4560 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4561 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4566 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'5efb2837eaa...d1a79b': '分類'} == {'5efb2837eaa...d1a79b': '分類'}
L4567 api.documents(document=key, w=reader)[0]["id"] == key → '57321cf753a6...fe122f7b30627' == '57321cf753a6...fe122f7b30627'
L4568 api.documents(document="b" * 32, w=reader) == [] → [] == []
L4569 api.documents(limit=1, w=reader)[0]["id"] == key → '57321cf753a6...fe122f7b30627' == '57321cf753a6...fe122f7b30627'
L4570 api.documents(after=key, w=reader) == [] → [] == []
L4265 kind == "doc" → 'doc' == 'doc'
L4281 kind == "doc" → 'doc' == 'doc'
L4571 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4573 api.notices(w=reader)[0]["revision"] == first → '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4574 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L4575 api.personal_shelf("お気に入り", reader)[0]["id"] == key → '57321cf753a6...fe122f7b30627' == '57321cf753a6...fe122f7b30627'
L4576 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L4577 api.personal_shelf("お気に入り", reader) == [] → [] == []
L4578 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4580 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4581 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4582 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4585 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L4586 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4587 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4588 api.audit_export(document=key, w=auditor) → [{'id': 'y/57321cf753a64ff4a63fe122f7b30627/38f0ae4dd5bb4466b8ab79c84b615560', 'trace': '6ca27116-a4fd-43c7-92e0-fa7b5...', 'trace': '68eafaaf-0d4d-4f60-aea2-63d349177b30', 'time': '2026-12-28T03:47:36.168415+00:00', 'actor': 'owner', ...}]
L4591 api.activity_detail(trace, w=reader) → [{'time': '2026-12-28T03:47:36.181644+00:00', 'kind': '回答参照', 'trace': '6ca27116-a4fd-43c7-92e0-fa7b58102bed'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4596 api.operator_inbox(admin)[0]["id"] == ticket["id"] → 'ccf733579b75...03da13a6896cb' == 'ccf733579b75...03da13a6896cb'
L4597 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4598 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4602 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4609 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4611 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4614 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4615 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L4628 document["published"] == first and document["access_epoch"] == 2 → ('4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4629 api.approval_preview(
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
L4643 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4647 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4649 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4652 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4653 api.doc_read(key, w=reader)["id"] == first → '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4322 key not in self.saved → '59793ac8222c44f782679ef62a03e01d' not in {'4d9005128c9a4b33bb3ced94faab612f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4663 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4664 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → '59793ac8222c...79ef62a03e01d' == '59793ac8222c...79ef62a03e01d'
L4665 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4676 old["published"] == first and old["draft"] is None → ('4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4677 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4678 api.doc_read(key, w=reader)["id"] == first → '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4322 key not in self.saved → 'f01d81e5f2fa4087be349ae610fc5dc8' not in {'4d9005128c9a4b33bb3ced94faab612f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...3e01d': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4681 result["draft"] is None and result["published"] == first → (None is None and '4d9005128c9a...ced94faab612f' == '4d9005128c9a...ced94faab612f'
L4322 key not in self.saved → '10379bcaadf2481e8e28dbfcd82d55ff' not in {'4d9005128c9a4b33bb3ced94faab612f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...c5dc8': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4689 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('10379bcaadf2481e8e28dbfcd82d55ff' != '4d9005128c9a4b33bb3ced94faab612f' and '2営業日' in '申請締切は2営業日以内。')
L4690 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['10379bcaadf...ed94faab612f'] == ['10379bcaadf...ed94faab612f']
L4691 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4696 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4700 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4704 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4708 status["paused"] is False → False is False
L4712 status["closed"] is True → True is True
L4716 status["closed"] is False → False is False
L4719 api.rules(owner)[0]["id"] == rule["id"] → '24211af52326...ee01475bf7659' == '24211af52326...ee01475bf7659'
L4720 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4732 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4787 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('30b49a379fd9...26d41ecbc6363' == '30b49a379fd9...26d41ecbc6363'
L4791 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L4322 key not in self.saved → 'f5b5f9093f5346d9885f76fc4b96e259' not in {'4d9005128c9a4b33bb3ced94faab612f': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...d55ff': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4795 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '8cfcfcde2ff1...70c2517aec47d' == '8cfcfcde2ff1...70c2517aec47d'
L4796 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → '30b49a379fd9...26d41ecbc6363' == '30b49a379fd9...26d41ecbc6363'
L4797 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4798 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...421bbf11ae'}]} == {'format_vers...421bbf11ae'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4813 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4814 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4815 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4818 api.current_hits(reader, native_hits) == [] → [] == []
L4819 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4833 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4840 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4841 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4851 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4860 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4890 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4897 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4903 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4906 api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'f5b5f9093f53...f76fc4b96e259' == 'f5b5f9093f53...f76fc4b96e259'
L4907 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4908 api.notices(w=reader, limit=1) == [] → [] == []
L4909 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4910 api.documents(workspace=True, w=outsider) == [] → [] == []
L4916 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4918 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('c6dd15b0f726...0ecde43487856' == 'c6dd15b0f726...0ecde43487856'
L4921 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4925 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4931 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4935 result["statusCode"] == 403 → 403 == 403
L4939 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7fa52866b380> is <fastapi.applications.FastAPI object at 0x7fa52866b380> and 'off' == 'off'
L4947 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4939 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7fa52866b380> is <fastapi.applications.FastAPI object at 0x7fa52866b380> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4950 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4951 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4953 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

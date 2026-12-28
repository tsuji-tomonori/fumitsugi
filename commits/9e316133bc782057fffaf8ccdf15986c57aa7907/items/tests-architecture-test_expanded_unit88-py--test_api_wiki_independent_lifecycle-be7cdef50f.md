# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4439 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4446 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L4446 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L4446 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L4446 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4499 context.admin is False → False is False
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4492 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4493 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4505 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4506 db.renewals == 7 → 7 == 7
L4507 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4522 api.me(owner)["admin"] is False → False is False
L4528 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4536 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4543 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4544 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4547 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4553 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4557 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4558 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4560 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4561 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4567 api.approval_policy(admin)["steps"] == [] → [] == []
L4568 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4583 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4584 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4589 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4596 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4597 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4598 api.documents(w=reader) == [] → [] == []
L4599 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4609 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4611 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4619 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4620 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L4396 key not in self.saved → 'c9ff10a0fe9a435bb706dd307f2338d4' not in {}
L4631 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4632 api.doc_read(key, w=reader)["id"] == first → 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4634 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4635 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4640 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'2f66b079cdf...1db057': '分類'} == {'2f66b079cdf...1db057': '分類'}
L4641 api.documents(document=key, w=reader)[0]["id"] == key → 'db8a3898e044...9f39e3710778c' == 'db8a3898e044...9f39e3710778c'
L4642 api.documents(document="b" * 32, w=reader) == [] → [] == []
L4643 api.documents(limit=1, w=reader)[0]["id"] == key → 'db8a3898e044...9f39e3710778c' == 'db8a3898e044...9f39e3710778c'
L4644 api.documents(after=key, w=reader) == [] → [] == []
L4339 kind == "doc" → 'doc' == 'doc'
L4355 kind == "doc" → 'doc' == 'doc'
L4645 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4647 api.notices(w=reader)[0]["revision"] == first → 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4648 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L4649 api.personal_shelf("お気に入り", reader)[0]["id"] == key → 'db8a3898e044...9f39e3710778c' == 'db8a3898e044...9f39e3710778c'
L4650 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L4651 api.personal_shelf("お気に入り", reader) == [] → [] == []
L4652 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4654 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4655 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4656 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4659 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L4660 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4661 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4662 api.audit_export(document=key, w=auditor) → [{'id': 'y/db8a3898e0444193b769f39e3710778c/c9a29a99bac145b1adf62adecfbc9564', 'trace': '2d0afa3a-15ab-45d8-accc-8324b...', 'trace': '483e594c-23af-469d-a7be-12ca2af31bf3', 'time': '2026-12-28T20:19:39.466066+00:00', 'actor': 'owner', ...}]
L4665 api.activity_detail(trace, w=reader) → [{'time': '2026-12-28T20:19:39.482755+00:00', 'kind': '回答参照', 'trace': '2d0afa3a-15ab-45d8-accc-8324b5cdff97'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4670 api.operator_inbox(admin)[0]["id"] == ticket["id"] → '9a56007c24d2...ca676f7dcc7d0' == '9a56007c24d2...ca676f7dcc7d0'
L4671 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4672 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4676 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4683 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4685 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4688 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4689 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L4702 document["published"] == first and document["access_epoch"] == 2 → ('c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4703 api.approval_preview(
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
L4717 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4721 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4723 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4726 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4727 api.doc_read(key, w=reader)["id"] == first → 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4396 key not in self.saved → 'f870679a92ca4fc7a2252959e27f6a46' not in {'c9ff10a0fe9a435bb706dd307f2338d4': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4737 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4738 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → 'f870679a92ca...52959e27f6a46' == 'f870679a92ca...52959e27f6a46'
L4739 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4750 old["published"] == first and old["draft"] is None → ('c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4751 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4752 api.doc_read(key, w=reader)["id"] == first → 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4396 key not in self.saved → 'e3127d1b9507454a90cbf08ba3661178' not in {'c9ff10a0fe9a435bb706dd307f2338d4': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...f6a46': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4755 result["draft"] is None and result["published"] == first → (None is None and 'c9ff10a0fe9a...6dd307f2338d4' == 'c9ff10a0fe9a...6dd307f2338d4'
L4396 key not in self.saved → 'a4aa2fc9546c42769aaf579b27893fce' not in {'c9ff10a0fe9a435bb706dd307f2338d4': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...61178': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4763 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('a4aa2fc9546c42769aaf579b27893fce' != 'c9ff10a0fe9a435bb706dd307f2338d4' and '2営業日' in '申請締切は2営業日以内。')
L4764 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['a4aa2fc9546...dd307f2338d4'] == ['a4aa2fc9546...dd307f2338d4']
L4765 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4770 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4774 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4778 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4782 status["paused"] is False → False is False
L4786 status["closed"] is True → True is True
L4790 status["closed"] is False → False is False
L4793 api.rules(owner)[0]["id"] == rule["id"] → 'be0e25abe9ac...1dfbbd909a8df' == 'be0e25abe9ac...1dfbbd909a8df'
L4794 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4806 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4861 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('ccbfd66deb53...68548642908e4' == 'ccbfd66deb53...68548642908e4'
L4865 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L4396 key not in self.saved → 'b8420dd896da4e87a94e30bcf4c031d1' not in {'c9ff10a0fe9a435bb706dd307f2338d4': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...93fce': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4869 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → 'bdff5f9ac529...9f5160226cb10' == 'bdff5f9ac529...9f5160226cb10'
L4870 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → 'ccbfd66deb53...68548642908e4' == 'ccbfd66deb53...68548642908e4'
L4871 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4872 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...f6766b35c4'}]} == {'format_vers...f6766b35c4'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4887 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4888 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4889 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4892 api.current_hits(reader, native_hits) == [] → [] == []
L4893 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4907 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4914 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4915 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4925 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4934 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4964 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4971 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4977 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4980 api.doc_read(nk, source="検索", w=reader)["id"] == nr → 'b8420dd896da...e30bcf4c031d1' == 'b8420dd896da...e30bcf4c031d1'
L4981 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4982 api.notices(w=reader, limit=1) == [] → [] == []
L4983 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4984 api.documents(workspace=True, w=outsider) == [] → [] == []
L4990 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4992 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('ad9204a17654...fd5fcccbc9d89' == 'ad9204a17654...fd5fcccbc9d89'
L4995 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4999 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L5005 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L5009 result["statusCode"] == 403 → 403 == 403
L5013 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8c03b7b380> is <fastapi.applications.FastAPI object at 0x7f8c03b7b380> and 'off' == 'off'
L5021 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L5013 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f8c03b7b380> is <fastapi.applications.FastAPI object at 0x7f8c03b7b380> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L5024 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L5025 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L5027 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

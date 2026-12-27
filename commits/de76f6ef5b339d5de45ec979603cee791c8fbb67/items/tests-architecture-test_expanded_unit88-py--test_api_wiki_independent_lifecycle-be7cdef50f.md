# 公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4034 api.jwt_claims(request(claims=claims)) == claims → {'sub': 'owne...'owner-login'} == {'sub': 'owne...'owner-login'}
L4041 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, True) == ('owner', True, True)
L4041 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, True) == ('owner', False, True)
L4041 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', True, False) == ('owner', True, False)
L4041 api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected → ('owner', False, False) == ('owner', False, False)
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → ログインが必要です。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
期待した例外 Problem → 再度ログインしてください。
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (True == True and ('enter', False) == ('enter', False)
L4094 context.admin is False → False is False
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', False) == ('enter', False)
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', False) == ('exit', False)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4087 context.me == "admin" and context.admin is True → ('admin' == 'admin'
L4088 bool(context.refresh) == handoff and transactions[-1] == ("enter", write) → (False == False and ('enter', True) == ('enter', True)
期待した例外 StopIteration → 
L4100 transactions[-1] == ("exit", write) → ('exit', True) == ('exit', True)
L4101 db.renewals == 7 → 7 == 7
L4102 dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ] → [('recover', ...exit', True))] == [('recover', ...exit', True))]
期待した例外 Problem → このアカウントの利用は停止されています。
期待した例外 Problem → このアカウントの利用は停止されています。
L4117 api.me(owner)["admin"] is False → False is False
L4123 (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    ) → (True is True and True is True and True)
L4131 (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    ) → 1 == 1
L4138 api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者" → '\u6240\u6709\u8005' == '\u6240\u6709\u8005'
L4139 response.headers["Cache-Control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L4142 (wiki.me, username) == ("owner", "owner-login") → ('owner', 'owner-login') == ('owner', 'owner-login')
L4148 (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "[非表示]"
    ) → '[非表示]' == '[非表示]'
L4152 api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認" → '\u672a\u78ba\u8a8d' == '\u672a\u78ba\u8a8d'
L4153 db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。 → 12 == (8 + 4)
L4155 sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"] → ['プロジェクト', '部署'] == ['プロジェクト', '部署']
L4156 (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    ) → 1 == 1
期待した例外 Problem → 管理者権限が必要です。
L4162 api.approval_policy(admin)["steps"] == [] → [] == []
L4163 api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1 → 1 == 1
L4178 [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"] → ['プロジェクト'] == ['プロジェクト']
L4179 [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"] → ['owner', 're...er', 'writer'] == ['owner', 're...er', 'writer']
L4184 api.group_edit(project["id"], updated, admin)["generation"] == 2 → 2 == 2
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → この操作を行う権限がありません。
L4191 created["sequence"] == 1 and created["publication_plan"] == [] → (1 == 1 and [] == []
L4192 api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書" → '\u672a\u57f7...e\u6587\u66f8' == '\u672a\u57f7...e\u6587\u66f8'
L4193 api.documents(w=reader) == [] → [] == []
L4194 api.draft_read(key, owner) == {"draft": None} → {'draft': None} == {'draft': None}
L4204 stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}] → (1 == 1 and [{'name': '手順...ata': 'YQ=='}] == [{'name': '手順...ata': 'YQ=='}]
L4206 api.draft_store(key, draft, owner) == stored and db.writes == writes → ({'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
期待した例外 Problem → 同じ再試行IDで作業内容または版が変わりました。
期待した例外 Problem → この操作を行う権限がありません。
L4214 removed["attachments"] == [] and removed["generation"] == 2 → ([] == []
L4215 api.draft_read(key, owner)["draft"] == removed → {'title': '作業...cted': 1, ...} == {'title': '作業...cted': 1, ...}
L3991 key not in self.saved → '3ef1edc740c54c2d8f177749fa27b507' not in {}
L4226 published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。" → (None is None and '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
L4227 api.doc_read(key, w=reader)["id"] == first → '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4229 attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store" → (b'a' == b'a'
L4230 attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt" → "attachment; ...%E9%A0%86.txt" == "attachment; ...%E9%A0%86.txt"
期待した例外 Problem → 添付が見つかりません。
期待した例外 Problem → カバーが見つかりません。
L4235 api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"} → {'d2efc8aa14c...ceac5e': '分類'} == {'d2efc8aa14c...ceac5e': '分類'}
L4236 api.documents(document=key, w=reader)[0]["id"] == key → '57538156943d...aad862fd1047e' == '57538156943d...aad862fd1047e'
L4237 api.documents(document="b" * 32, w=reader) == [] → [] == []
L4238 api.documents(limit=1, w=reader)[0]["id"] == key → '57538156943d...aad862fd1047e' == '57538156943d...aad862fd1047e'
L4239 api.documents(after=key, w=reader) == [] → [] == []
L3934 kind == "doc" → 'doc' == 'doc'
L3950 kind == "doc" → 'doc' == 'doc'
L4240 api.catalog_page(w=reader, number=1)["total"] == 1 → 1 == 1
L4242 api.notices(w=reader)[0]["revision"] == first → '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4243 api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L4244 api.personal_shelf("お気に入り", reader)[0]["id"] == key → '57538156943d...aad862fd1047e' == '57538156943d...aad862fd1047e'
L4245 api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L4246 api.personal_shelf("お気に入り", reader) == [] → [] == []
L4247 api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first → '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4249 "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first → ('8営業日' in '申請締切は8営業日以内。' and '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4250 api.metrics(key, w=owner)["citations"] == 1 → 1 == 1
L4251 api.metrics(key, by_group=True, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → この操作を行う権限がありません。
L4254 any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor)) → True
L4255 api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。 → 0 == 0
L4256 api.audit_records(document=key, w=auditor)["total"] > 0 → 5 > 0
L4257 api.audit_export(document=key, w=auditor) → [{'id': 'y/57538156943d4789aebaad862fd1047e/6244e63ddaa94c7fb1e7a28b3b89399a', 'trace': '4950c63c-f54c-4498-a4ca-cf27d...', 'trace': 'eadda898-ddb6-4bd2-936e-0c52d81af9fe', 'time': '2026-12-27T18:32:19.026462+00:00', 'actor': 'owner', ...}]
L4260 api.activity_detail(trace, w=reader) → [{'time': '2026-12-27T18:32:19.042812+00:00', 'kind': '回答参照', 'trace': '4950c63c-f54c-4498-a4ca-cf27dc4bb7c4'}]
期待した例外 Problem → 本文は受け付けません。
期待した例外 Problem → 本文は受け付けません。
L4265 api.operator_inbox(admin)[0]["id"] == ticket["id"] → '80f665295932...2e7ffa626e6df' == '80f665295932...2e7ffa626e6df'
L4266 api.inquiry_threads(reader)[0]["status"] == "受付" → '\u53d7\u4ed8' == '\u53d7\u4ed8'
L4267 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    ) → '\u5bfe\u5fdc\u4e2d' == '\u5bfe\u5fdc\u4e2d'
L4271 (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    ) → '\u56de\u7b54\u6e08\u307f' == '\u56de\u7b54\u6e08\u307f'
L4278 feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"]) → (1 == 1 and True)
L4280 api.read_message(mark, reader)["unread"] == feed["unread"] - 1 → 1 == (2 - 1)
L4283 preview["sent"] is False and preview["count"] == 3 → (False is False and 3 == 3)
L4284 api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"] → True
L4297 document["published"] == first and document["access_epoch"] == 2 → ('3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4298 api.approval_preview(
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
L4312 api.documents(w=reader)[0]["requires_request"] → True
期待した例外 Problem → 文書が見つかりません。
L4316 api.requests(reader)[0]["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L4318 denied["status"] == "取下げ" → '\u53d6\u4e0b\u3052' == '\u53d6\u4e0b\u3052'
L4321 grant["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
L4322 api.doc_read(key, w=reader)["id"] == first → '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L3991 key not in self.saved → 'ca52947557da404eb19d03ae5a5c92e3' not in {'3ef1edc740c54c2d8f177749fa27b507': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4332 waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first → ('3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4333 api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"] → 'ca52947557da...d03ae5a5c92e3' == 'ca52947557da...d03ae5a5c92e3'
L4334 (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    ) → 2 == 2
期待した例外 Problem → この操作を行う権限がありません。
L4345 old["published"] == first and old["draft"] is None → ('3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L4346 api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正" → '\u4fee\u6b63' == '\u4fee\u6b63'
L4347 api.doc_read(key, w=reader)["id"] == first → '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L3991 key not in self.saved → 'c9b3db6131df43e4a58a51023c21956d' not in {'3ef1edc740c54c2d8f177749fa27b507': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...c92e3': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4350 result["draft"] is None and result["published"] == first → (None is None and '3ef1edc740c5...77749fa27b507' == '3ef1edc740c5...77749fa27b507'
L3991 key not in self.saved → '30e3c5382947479985cd678913355404' not in {'3ef1edc740c54c2d8f177749fa27b507': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...1956d': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4358 second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"] → ('30e3c5382947479985cd678913355404' != '3ef1edc740c54c2d8f177749fa27b507' and '2営業日' in '申請締切は2営業日以内。')
L4359 [r["id"] for r in api.public_history(key, owner)] == [second, first] → ['30e3c538294...7749fa27b507'] == ['30e3c538294...7749fa27b507']
L4360 api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。" → '\u7533\u8acb...5\u5185\u3002' == '\u7533\u8acb...5\u5185\u3002'
期待した例外 Problem → 公開履歴の閲覧権限がありません。
期待した例外 Problem → この版を参照できません。
L4365 (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    ) → '\u53d6\u6d88\u6e08\u307f' == '\u53d6\u6d88\u6e08\u307f'
L4369 api.search(schemas.Query(query="申請締切"), reader) == [] → [] == []
L4373 status["paused"] is True and api.documents(w=reader) == [] → (True is True and [] == []
L4377 status["paused"] is False → False is False
L4381 status["closed"] is True → True is True
L4385 status["closed"] is False → False is False
L4388 api.rules(owner)[0]["id"] == rule["id"] → 'cf529f175ef8...81fb057b079a4' == 'cf529f175ef8...81fb057b079a4'
L4389 api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer" → 'reviewer' == 'reviewer'
L4401 api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"] → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L4456 pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png" → ('a8f04f36442c...b5654a7d4a68a' == 'a8f04f36442c...b5654a7d4a68a'
L4460 pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png → ('cover.png' == 'cover.png'
L3991 key not in self.saved → '9d09d880c3cb4939a7c88bb0a73304af' not in {'3ef1edc740c54c2d8f177749fa27b507': {'sections': [{'heading': '手順', 'text': '申請締切は8営業日以内。'}], 'attachments': [{'name'...55404': {'sections': [{'heading': '新版', 'text': '申請締切は2営業日以内。'}], 'attachments': [{'name': '手順.txt', 'data': 'YQ=='}]}}
L4464 original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"]) → '6e5865cac6dd...9b78e5899b15d' == '6e5865cac6dd...9b78e5899b15d'
L4465 api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk → 'a8f04f36442c...b5654a7d4a68a' == 'a8f04f36442c...b5654a7d4a68a'
L4466 api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png) → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L4467 api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"] → {'format_vers...30e635ca2e'}]} == {'format_vers...30e635ca2e'}]}
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 表計算対応の編集画面で最新版を再取得してください。
期待した例外 Problem → 作業内容または公開版が変わりました。
L4482 any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence) → (True and True)
L4483 api.current_hits(reader, evidence) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4484 all("_native_stamp" not in api.public_hit(r) for r in evidence) → True
L4487 api.current_hits(reader, native_hits) == [] → [] == []
L4488 list(reader.evidence_sections({}, nk)) == [] → [] == []
L4502 list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {} → ([{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4509 all("native" not in r for r in reader.evidence_sections(stale_scores, nk)) → True
L4510 stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]} → {'model': 'sy...alues': [1.0]} == {'model': 'sy...alues': [1.0]}
L4520 list(reader.evidence_sections({}, nk)) == evidence → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
期待した例外 Problem → 文書が見つかりません。
L4529 api.current_hits(reader, native_hits) == [] → [] == []
期待した例外 Problem → 対象版の表計算を再取得してください。
期待した例外 Problem → 公開履歴の版を再取得してください。
L4559 api.matches(reader, "在庫", nk) == [evidence[0]] → [{'document':...': '在庫', ...}] == [{'document':...': '在庫', ...}]
L4566 denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == [] → ('\u95b2\u89a7...7\u305f\u3002' == '\u95b2\u89a7...7\u305f\u3002'
L4572 api.metrics(nk, start=today, end=today, w=owner)["views"] == 1 → 1 == 1
期待した例外 Problem → 開始日は終了日以前にしてください。
L4575 api.doc_read(nk, source="検索", w=reader)["id"] == nr → '9d09d880c3cb...88bb0a73304af' == '9d09d880c3cb...88bb0a73304af'
L4576 db.rows("audit")[-1]["source"] == "検索" → '\u691c\u7d22' == '\u691c\u7d22'
L4577 api.notices(w=reader, limit=1) == [] → [] == []
L4578 api.documents(metadata=tag["id"], w=reader) == [] → [] == []
L4579 api.documents(workspace=True, w=outsider) == [] → [] == []
L4585 impact["documents"] == [] and impact["references"] == 0 → ([] == []
L4587 answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None → ('92dcda5c18bf...ceef71ef74b77' == '92dcda5c18bf...ceef71ef74b77'
L4590 payload == {"email": "[非表示]", "name": "新規", "display_name": "新"} → {'email': 'ne...ay_name': '新'} == {'email': 'ne...ay_name': '新'}
L4594 (
        api.invite_member(schemas.Invitation(email="[非表示]", name="新規", display_name="新"), admin)[
            "id"
        ]
        == "invited"
    ) → 'invited' == 'invited'
L4600 db.get("profile", "invited")["name"] == "新規" → '\u65b0\u898f' == '\u65b0\u898f'
L4604 result["statusCode"] == 403 → 403 == 403
L4608 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f49e267b0e0> is <fastapi.applications.FastAPI object at 0x7f49e267b0e0> and 'off' == 'off'
L4616 api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport" → 'transport' == 'transport'
L4608 app is api.app and lifespan == "off" → (<fastapi.applications.FastAPI object at 0x7f49e267b0e0> is <fastapi.applications.FastAPI object at 0x7f49e267b0e0> and 'off' == 'off'
期待した例外 RuntimeError → synthetic transport exception
L4619 asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422 → 422 == 422
L4620 asyncio.run(api.conflict(None, Conflict())).status_code == 409 → 409 == 409
L4622 unexpected.status_code == 500 and "秘密" not in unexpected.body.decode() → (500 == 500 and '秘密' not in '{"detail":"...障害が発生しました。"}'
```

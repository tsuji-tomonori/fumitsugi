# 通知・問い合わせ・名簿・本人連絡先・監査・組織変更は現在の権限、正確な範囲、世代を照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 宛先を確認してください。
L2174 preview["count"] == 3 and preview["sent"] is False and db.writes == [] → (3 == 3 and False is False and [] == []
期待した例外 Problem → 周知の対象が変わりました。もう一度確認してください。
L2179 messages.bulletin(admin, body)["sent"] is True → True is True
L2180 messages.bulletin(admin, body)["sent"] is True → True is True
L2181 db.writes == [("put", "bulletin", preview["receipt"])] → [('put', 'bul...8a5f6b960a0')] == [('put', 'bul...8a5f6b960a0')]
L2182 db.get("bulletin", preview["receipt"])["people"] == ["admin", "other", "reader"] → ['admin', 'other', 'reader'] == ['admin', 'other', 'reader']
L2185 [r["time"] for r in own] == [date, earlier] → ['2027-01-01T...:00:00+00:00'] == ['2027-01-01T...:00:00+00:00']
L2186 len(activity.history(admin, "organization")) == 3 → 3 == 3
L2187 len(activity.history(admin, "organization", "t")) == 2 → 2 == 2
L2188 activity.history(other, "self", "t") == [
        {"time": date, "kind": "閲覧", "trace": "t"},
        {"time": date, "kind": "閲覧", "trace": "t"},
    ] → [{'time': '20...'trace': 't'}] == [{'time': '20...'trace': 't'}]
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 履歴が見つかりません。
L2196 activity.audit_documents(admin, db.rows("audit")) == {"public"} → {'public'} == {'public'}
L2200 activity.inquire(reader, "t", "self")["id"] == key → 'ecb3d8540914...c2235ef09fa21' == 'ecb3d8540914...c2235ef09fa21'
L2202 signed["reporter"] == "reader" → 'reader' == 'reader'
期待した例外 Problem → 履歴が見つかりません。
期待した例外 Problem → 履歴が見つかりません。
期待した例外 Problem → 履歴が見つかりません。
期待した例外 Problem → この操作を行う権限がありません。
L2212 {r["id"] for r in activity.inbox(admin)} == {key, signed["id"]} → {'3d4046e8dd7...2235ef09fa21'} == {'3d4046e8dd7...2235ef09fa21'}
期待した例外 Problem → 受付がありません。
期待した例外 Problem → この操作を行う権限がありません。
L2217 activity.transition(admin, key, Cmd(action="引受", expected=0))["actions"] == ["回答"] → ['回答'] == ['回答']
L2218 activity.transition(second, key, Cmd(action="引継", expected=1))["assignee"] == "second" → 'second' == 'second'
期待した例外 Problem → 別の操作が確定しました。一覧を更新してください。
L2222 row["generation"] == 3 and row["answer"] == "秘密の回答" → (3 == 3 and '\u79d8\u5bc6...e\u56de\u7b54' == '\u79d8\u5bc6...e\u56de\u7b54'
L2223 activity.presentation(admin, db.get("inquiry", key))["answer"] is None → None is None
L2224 activity.presentation(admin, db.get("inquiry", key))["history"] == [] → [] == []
L2225 activity.presentation(reader, db.get("inquiry", key))["actions"] == ["確認"] → ['確認'] == ['確認']
L2227 sorted(r["kind"] for r in feed["items"]) == sorted(
        ["周知", "公開", "公開承認依頼", "公開差戻し", "閲覧承認依頼", "閲覧差戻し", "問い合わせ回答"]
    ) → ['公開', '公開差戻し... '閲覧差戻し', ...] == ['公開', '公開差戻し... '閲覧差戻し', ...]
L2230 (feed["unread"], feed["pending"]) == (7, 5) → (7, 5) == (7, 5)
L2231 feed["items"][0]["action"] is True → True is True
L2233 messages.feed(reader, mark)["unread"] == 6 → 6 == 6
L2234 messages.feed(reader, mark)["unread"] == 6 → 6 == 6
期待した例外 Problem → 対象の通知がありません。
L2237 db.get("read-receipt", mark)["owner"] == "reader" → 'reader' == 'reader'
L2238 activity.transition(reader, key, Cmd(action="確認", expected=3))["status"] == "完了" → '\u5b8c\u4e86' == '\u5b8c\u4e86'
L2239 messages.feed(reader)["pending"] == 4 → 4 == 4
L2241 activity.shelf(reader, "お気に入り") == [] → [] == []
L2242 [r["id"] for r in activity.shelf(reader, "履歴")] == ["public"] → ['public'] == ['public']
期待した例外 Problem → 公開版が変わりました。
L2067 doc["id"] == "public" → 'public' == 'public'
L2245 activity.bookmark(reader, "public", Cmd(revision="r1", action="登録")) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L2067 doc["id"] == "public" → 'public' == 'public'
L2246 activity.bookmark(reader, "public", Cmd(revision="r1", action="登録")) == {"favorite": True} → {'favorite': True} == {'favorite': True}
L2247 [r["id"] for r in activity.shelf(reader, "お気に入り")] == ["public"] → ['public'] == ['public']
L2067 doc["id"] == "public" → 'public' == 'public'
L2248 activity.bookmark(reader, "public", Cmd(revision="r1", action="解除")) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L2067 doc["id"] == "public" → 'public' == 'public'
L2249 activity.bookmark(reader, "public", Cmd(revision="r1", action="解除")) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L2067 doc["id"] == "public" → 'public' == 'public'
L2251 activity.bookmark(reader, "public", Cmd(revision="r1", action="履歴から削除")) == {"favorite": False} → {'favorite': False} == {'favorite': False}
L2252 activity.shelf(reader, "履歴") == [] → [] == []
期待した例外 Problem → 所属一覧が見つかりません。
期待した例外 Problem → 所属一覧が見つかりません。
L2309 [p["subject"] for p in visible] == ["lead", "member"] → ['lead', 'member'] == ['lead', 'member']
L2310 all(p["membership"] == "直接" for p in visible) → True
L2312 [p["subject"] for p in all_lead] == ["lead", "member", "unverified", "lead2"] → ['lead', 'mem...ied', 'lead2'] == ['lead', 'mem...ied', 'lead2']
L2313 all_lead[2]["status"] == "利用停止" and all_lead[2]["name"] is None → ('\u5229\u7528\u505c\u6b62' == '\u5229\u7528\u505c\u6b62'
L2314 all_lead[-1]["membership"] == "継承" and all_lead[-1]["name"] == "氏名lead2" → ('\u7d99\u627f' == '\u7d99\u627f'
L2316 len(all_admin) == 5 and all_admin[2]["name"] == "氏名unverified" → (5 == 5 and '\u6c0f\u540dunverified' == '\u6c0f\u540dunverified'
L2317 directory.roster(admin, "parent", 2, 1) == all_admin[1:3] → [{'subject': ...': '直接', ...}] == [{'subject': ...': '直接', ...}]
L2318 directory.roster(admin, "parent", 2, 3) == all_admin[3:5] → [{'subject': ...': '継承', ...}] == [{'subject': ...': '継承', ...}]
L2319 directory.roster(admin, "parent", 2, 9) == [] → [] == []
L2320 directory.own_profile(absent) == {"id": "absent", "name": "", "display_name": "", "generation": 0} → {'id': 'absen...eneration': 0} == {'id': 'absen...eneration': 0}
L2321 directory.own_profile(member)["generation"] == 0 → 0 == 0
L2322 (
        directory.own_profile(member, Cmd(expected=0, name="新しい名前", display_name="名称"))["generation"] == 1
    ) → 1 == 1
期待した例外 Problem → プロフィールが変更されました。再度確認してください。
L2327 directory.own_profile(member)["name"] == "新しい名前" → '\u65b0\u3057...4\u540d\u524d' == '\u65b0\u3057...4\u540d\u524d'
L2328 directory.own_profile(absent, Cmd(expected=0, name="追加", display_name="追加"))["generation"] == 1 → 1 == 1
L2351 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2352 kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
L2376 directory.provision(event, None) == {"subject": "new-id"} → {'subject': 'new-id'} == {'subject': 'new-id'}
L2351 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2352 kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2378 directory.provision(event, None) == {"subject": "new-id"} → {'subject': 'new-id'} == {'subject': 'new-id'}
L2351 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2352 kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2379 directory.provision(event | {"name": "別名"}, None) == {"conflict": True} → {'conflict': True} == {'conflict': True}
L2351 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2352 kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
期待した例外 ClientError → An error occurred (AccessDenied) when calling the AdminCreateUser operation: synthetic
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2384 directory.provision(request, None) == {"subject": "new-id", "contact": "[非表示]"} → {'subject': '...example.test'} == {'subject': '...example.test'}
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2385 directory.provision(request | {"subject": "other"}, None) == {"conflict": True} → {'conflict': True} == {'conflict': True}
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2387 directory.provision(request, None) == {"conflict": True} → {'conflict': True} == {'conflict': True}
L2360 kwargs["UserPoolId"] == "synthetic-pool" → 'synthetic-pool' == 'synthetic-pool'
L2390 directory.provision(request, None) == {"subject": "new-id", "contact": None} → {'subject': '...ontact': None} == {'subject': '...ontact': None}
L2391 not directory.valid_contact(None) and not directory.valid_contact("a" * 254 + "@x.jp") → (not False and not False)
L2392 not directory.valid_contact("not-an-email") → not None
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 失敗
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 失敗
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 失敗
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 失敗
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 失敗
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 確認済みの連絡先を取得できません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 確認済みの連絡先を取得できません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 確認済みの連絡先を取得できません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 確認済みの連絡先を取得できません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
L2412 directory.verified_contact(member, "member-name") is None → None is None
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
L2414 directory.verified_contact(member, "member-name") == "[非表示]" → '[非表示]' == '[非表示]'
L2415 external.payload == {"operation": "verified_contact", "username": "member-name", "subject": "member"} → {'operation':...ct': 'member'} == {'operation':...ct': 'member'}
期待した例外 Problem → 確認済みの連絡先を取得できません。
期待した例外 Problem → 確認済みの連絡先を取得できません。
期待した例外 Problem → 確認済みの連絡先を取得できません。
期待した例外 Problem → この操作を行う権限がありません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 登録済みの利用者情報と一致しません。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 招待の結果を取得できません。同じ内容で再度お試しください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 招待の結果を取得できません。同じ内容で再度お試しください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 招待の結果を取得できません。同じ内容で再度お試しください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 招待の結果を取得できません。同じ内容で再度お試しください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 招待の結果を取得できません。同じ内容で再度お試しください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
L2431 saved == {"id": "new-id", "name": "招待", "display_name": "表示"} → {'id': 'new-i...y_name': '表示'} == {'id': 'new-i...y_name': '表示'}
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
L2433 directory.invite(admin, invitation) == saved and db.writes == before → ({'id': 'new-i...y_name': '表示'} == {'id': 'new-i...y_name': '表示'}
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 既存の利用者情報を確認してください。
L2339 kwargs["FunctionName"] == "synthetic-invite" → 'synthetic-invite' == 'synthetic-invite'
期待した例外 Problem → 既存の利用者情報を確認してください。
L2452 insights.during({"time": at}, day, day) → True
L2453 not insights.during({"time": previous}, day, None) → not False
L2454 not insights.during({"time": after}, None, day) → not False
L2455 insights.during({"time": previous}, None, None) → True
L2543 insights.report(admin, day, day) == [
        {
            "document": "public",
            "title": "公開",
            "audience": 2,
            "views": 2,
            "citations": 1,
            "arrivals": 1,
            "readers": 1,
        }
    ] → [{'document':...ews': 2, ...}] == [{'document':...ews': 2, ...}]
L2554 insights.report(reader, day, day) == [] → [] == []
期待した例外 Problem → 期間を確認してください。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 期間を確認してください。
L2562 [r["id"] for r in output] == ["j", "i", "h", "g", "d", "c", "b", "a"] → ['j', 'i', 'h...'d', 'c', ...] == ['j', 'i', 'h...'d', 'c', ...]
L2563 "decision" not in output[0] and output[1]["reason_recorded"] is False → ('decision' not in {'id': 'j', 'trace': 'trace', 'time': '2026-12-30T15:00:00+00:00', 'actor': 'lead', ...} and False is False)
L2564 output[2]["reason_recorded"] is False and output[3]["reason_recorded"] is True → (False is False and True is True)
L2565 "本文は非公開" not in str(output) → '本文は非公開' not in "[{'id': 'j'...ind': '閲覧'}]"
L2566 insights.audit_rows(admin, day, day, None, "hidden", None) == [] → [] == []
L2567 insights.audit_rows(admin, day, day, None, "missing", None) == [] → [] == []
L2568 insights.audit_rows(admin, day, day, "trace", "public", "承認") == [output[2], output[3]] → [{'id': 'h', ... 'lead', ...}] == [{'id': 'h', ... 'lead', ...}]
L2569 insights.audit_rows(admin, day, day, None, "public", "承認") == [output[2], output[3]] → [{'id': 'h', ... 'lead', ...}] == [{'id': 'h', ... 'lead', ...}]
L2570 insights.audit_rows(admin, day, day, "trace", None, None) == output → [{'id': 'j', ...r', ...}, ...] == [{'id': 'j', ...r', ...}, ...]
L2571 insights.audit_rows(admin, day, day, "other", None, None) == [] → [] == []
L2579 insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None → None is None
L2579 insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None → None is None
L2579 insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None → None is None
L2579 insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None → None is None
L2579 insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None → None is None
L2581 insights.audit_decision(rows[-4], legacy) is None → None is None
L2582 insights.audit_decision(rows[-4], None) is None → None is None
L2583 insights.audit_decision_key({"kind": "差戻し"}) is None → None is None
期待した例外 Problem → 検索時点にタイムゾーンを指定してください。
期待した例外 Problem → 検索時点を指定してください。
期待した例外 Problem → 未来の検索時点は指定できません。
L2593 (page["total"], page["pages"], page["rows"]) == (8, 3, output[:3]) → (8, 3, [{'id'...'lead', ...}]) == (8, 3, [{'id'...'lead', ...}])
期待した例外 Problem → 検索時点を指定してください。
L2596 (
        insights.audit_page(admin, day, day, None, None, None, observed, page["snapshot"], 2, 3)["rows"]
        == output[3:6]
    ) → [{'id': 'g', ...reader', ...}] == [{'id': 'g', ...reader', ...}]
期待した例外 Problem → 存在するページを指定してください。
期待した例外 Problem → 監査範囲または記録が変わりました。検索し直してください。
L2604 insights.export(admin, day, day, None, None, None, observed, page["snapshot"]) == output → [{'id': 'j', ...r', ...}, ...] == [{'id': 'j', ...r', ...}, ...]
L2606 len(exported) == 1 and exported[0]["count"] == 8 and exported[0]["snapshot"] == page["snapshot"] → (1 == 1 and 8 == 8 and 'dfc9e8ed835b...5245cde05ab2c' == 'dfc9e8ed835b...5245cde05ab2c'
L2607 insights.audit_rows(admin, day, day, None, None, None, datetime.fromisoformat(at)) == [] → [] == []
L2736 org.administrators(UnitRecords({})) == {"id": "administrators", "generation": 0, "roles": {}} → {'id': 'admin..., 'roles': {}} == {'id': 'admin..., 'roles': {}}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 操作中の管理者を停止できません。
期待した例外 Problem → 利用停止済みです。
L2745 preview["generation"] == 2 and preview["profile_generation"] == 4 → (2 == 2 and 4 == 4)
L2746 preview["documents"] == ["one", "two"] and preview["groups"] == ["p"] → (['one', 'two'] == ['one', 'two']
L2747 preview["sole"] == ["p"] and preview["tickets"] == ["ticket"] → (['p'] == ['p']
L2748 preview["pending"] == ["pending", "voted"] and preview["grants"] == ["grant"] → (['pending', 'voted'] == ['pending', 'voted']
L2749 preview["reviews"] == ["one"] and preview["admin_possible"] == ["possible", "two"] → (['one'] == ['one']
L2750 preview["references"] == 3 and preview["admin_retained"] == "admin" → (3 == 3 and 'admin' == 'admin'
L2751 db.writes == [] → [] == []
L2753 org.preview(admin, c)["receipt"] != preview["receipt"] → 'cbb9ba5f20e0b050d02761255c07eed68503d993f122d3d17eab24ccab2cafc7' != '6768ea45d58f701c9f4eb2b4b3322945d3286c7307f224fe337325b071990d2c'
期待した例外 Problem → 影響範囲が変わりました。再確認してください。
L2756 "disabled" not in db.get("profile", "target") → 'disabled' not in {'id': 'target', 'generation': 4}
L2759 saved["actor"] == "admin" and saved["impact"] == preview → ('admin' == 'admin'
L2760 db.get("profile", "target")["disabled"] is True → True is True
L2761 db.get("profile", "target")["generation"] == 5 → 5 == 5
L2763 roles["disabled"] == ["disabled", "target"] and roles["roles"]["target"] is False → (['disabled', 'target'] == ['disabled', 'target']
L2765 org.apply(admin, c, preview["receipt"]) == saved and db.writes == writes → ({'id': 'cbb9b...': None}, ...} == {'id': 'cbb9b...': None}, ...}
期待した例外 Problem → 確認内容が異なります。
期待した例外 Problem → 利用停止済みです。
期待した例外 Problem → 自分の管理権限は変更できません。
期待した例外 Problem → 利用者が見つかりません。
L2777 preview["documents"] == [] and preview["references"] == 0 → ([] == []
L2779 org.administrators(db)["roles"]["other"] is state → True is True
L2777 preview["documents"] == [] and preview["references"] == 0 → ([] == []
L2779 org.administrators(db)["roles"]["other"] is state → False is False
期待した例外 Problem → 部署またはプロジェクトを選択してください。
L2784 preview["groups"] == ["child"] and preview["documents"] == ["one", "two"] and preview["references"] == 3 → (['child'] == ['child']
期待した例外 Problem → 使用中の組織は削除できません。
L2787 db.get("group", "p")["parent"] is None → None is None
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 移管先の部署を確認してください。
期待した例外 Problem → 現在と異なる移管先を指定してください。
期待した例外 Problem → 移管先の部署を確認してください。
L2793 preview["documents"] == ["two"] → ['two'] == ['two']
L2795 db.get("group", "child")["parent"] == "next" and db.get("group", "child")["generation"] == 2 → ('next' == 'next'
L2796 db.get("doc", "two")["sequence"] == 3 and db.get("doc", "two")["access_epoch"] == 1 → (3 == 3 and 1 == 1)
L2797 db.get("doc", "one")["sequence"] == 3 → 3 == 3
L2801 db.get("group", "empty") is None → None is None
```

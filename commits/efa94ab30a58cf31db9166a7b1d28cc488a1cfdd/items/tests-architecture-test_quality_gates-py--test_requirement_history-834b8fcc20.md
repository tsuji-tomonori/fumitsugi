# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1224 list(transition(old, old)) == [] → [] == []
L1225 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L1226 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L1245 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L1246 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L1249 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L1298 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['9ca00c0d0d5...c06ed44bcf35'] == ['9ca00c0d0d5...c06ed44bcf35']
L1299 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L1300 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1301 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1302 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1303 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, '9ca00...d1de0f4aa67f'] == [None, '9ca00...d1de0f4aa67f']
L1304 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1305 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L1306 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L1353 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L1356 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L1357 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L1358 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L1359 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L1360 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1361 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L1362 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1364 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1364 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1364 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1364 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1366 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '77b064e90ec9102df0914f9dc5de9da5b82a422c', 'first_parent': 'a052fabf9c20ea099fb332e2ab985b17fc63ac97', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L1366 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '67dfc4a0f10b3bcba5de414ca3e9817ca4dc6eac', 'first_parent': '082a9c7ed703dda95c676ff1360a4173707be048', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L1368 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Change model with unreadable correspondence\n\n受入テスト定義の変更なし\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Cha
L1463 branch not in rows and rows[merged]["first_parent"] == parent → ('a7c4cdb3b0a5a96d7a9fbc0c46ad777f4c853609' not in {'9ca00c0d0d54d6a9a434adb6d4ff20b557305354': {'sha': '9ca00c0d0d54d6a9a434adb6d4ff20b557305354', 'first_parent': None,...t': '365734563f7f665f569b164e23ccad503edf7adb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '391f1f262e7d...dffaf355ecb45' == '391f1f262e7d...dffaf355ecb45'
L1464 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': 'd6b8ea337701d097e7ecc6c30a73867f67d36cb2', 'first_parent': '391f1f262e7d237f28532c1df96dffaf355ecb45', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L1466 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L1467 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L1473 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1474 not rows[merged]["changes"] → not []
L1475 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L1477 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L1478 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L1480 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1487 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1488 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1487 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1488 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1487 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L1488 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1491 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1491 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1491 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1491 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1495 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1498 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L1499 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e versioning assertion\n\n- 変更\u3000OPS-011\u3000`tests/architecture/test_infrastructure.py::test_durable_storage`\n\n'
L1549 side not in rows and rows[merged]["first_parent"] == parent → ('6200495dff9df4d4bc94afeb16524e762e90f5f6' not in {'9ca00c0d0d54d6a9a434adb6d4ff20b557305354': {'sha': '9ca00c0d0d54d6a9a434adb6d4ff20b557305354', 'first_parent': None,...t': '365734563f7f665f569b164e23ccad503edf7adb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '5a22414e2040...bc3a55c088522' == '5a22414e2040...bc3a55c088522'
L1550 "database_migration" in rows[merged] → 'database_migration' in {'sha': '5957397fcf3404408279ed09406f89a1366ca463', 'first_parent': '5a22414e204031058480c9ffbebbc3a55c088522', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L1552 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L1553 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L1558 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1559 not rows[merged]["changes"] → not []
L1560 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L1565 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1567 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1567 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1567 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1572 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1573 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': '5a22414e204031058480c9ffbebbc3a55c088522', 'first_parent': '77f75a48542e67b7e026697d01b27a5cfbbffe72', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L1575 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L1706 source.count(old) == 1 → 1 == 1
L1706 source.count(old) == 1 → 1 == 1
L1706 source.count(old) == 1 → 1 == 1
L1706 source.count(old) == 1 → 1 == 1
L1671 branch not in rows and rows[merged]["first_parent"] == check_source → ('650a012cb7372cd1605cf39a14c60616cf9acb5b' not in {'9ca00c0d0d54d6a9a434adb6d4ff20b557305354': {'sha': '9ca00c0d0d54d6a9a434adb6d4ff20b557305354', 'first_parent': None,...t': '365734563f7f665f569b164e23ccad503edf7adb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'a3d9c1920d9b...0cfa8f1e337c7' == 'a3d9c1920d9b...0cfa8f1e337c7'
L1672 "session_route" in rows[merged] → 'session_route' in {'sha': '0a3fa25a975a30cb5d1036d41b2eaa18a33c15fb', 'first_parent': 'a3d9c1920d9b5486e8d2846700b0cfa8f1e337c7', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L1674 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L1683 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '0a3fa25a975a30cb5d1036d41b2eaa18a33c15fb', 'first_parent': 'a3d9c1920d9b5486e8d2846700b0cfa8f1e337c7', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L1684 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L1685 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L1686 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L1687 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1688 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L1689 not rows[reroute]["session_route"]["links"] → not {}
L1694 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1695 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1694 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1695 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1694 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1695 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1694 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1695 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1694 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1695 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L1698 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1698 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1698 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1698 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1701 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...033894e34bdf2810c2\nGitの件名：Restore the implementation\n\n受入テスト定義の変更なし\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

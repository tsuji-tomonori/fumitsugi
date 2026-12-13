# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1059 list(transition(old, old)) == [] → [] == []
L1060 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L1061 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L1080 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L1081 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L1084 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L1133 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['a76bcd7f52b...522fb9ceba1f'] == ['a76bcd7f52b...522fb9ceba1f']
L1134 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L1135 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1136 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1137 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1138 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, 'a76bc...5086b2ba6d3a'] == [None, 'a76bc...5086b2ba6d3a']
L1139 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1140 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L1141 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L1188 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L1191 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L1192 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L1193 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L1194 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L1195 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1196 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L1197 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1199 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1199 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1199 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1199 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1201 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': 'ea478bab780465eddb4e861e5933276a0f17c0ca', 'first_parent': '08cf04fcc5a170ac56d594192288cf9239f846f1', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L1201 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': 'c213db8a8912b18acba2102bf0228c5cdaff4a2c', 'first_parent': 'fb7c3945005f53287ce284e39f21e88667784ba6', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L1203 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Change model with unreadable correspondence\n\n受入テスト定義の変更なし\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Cha
L1298 branch not in rows and rows[merged]["first_parent"] == parent → ('ab26e3e31b94eb52fb42854ce3e11e3a47b892df' not in {'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d': {'sha': 'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d', 'first_parent': None,...t': '48137d6874fab742fa066d5c2797b566c90ac8dc', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '46d108d2330a...710e3fe360f18' == '46d108d2330a...710e3fe360f18'
L1299 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': 'b7d0db452ee42d1f0b8e1ef7e31251312ccc8aa5', 'first_parent': '46d108d2330a89209c74e196d46710e3fe360f18', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L1301 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L1302 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L1308 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1309 not rows[merged]["changes"] → not []
L1310 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L1312 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L1313 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L1315 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1322 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1323 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1322 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1323 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1322 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L1323 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1326 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1326 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1326 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1326 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1330 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1333 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L1334 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e versioning assertion\n\n- 変更\u3000OPS-011\u3000`tests/architecture/test_infrastructure.py::test_durable_storage`\n\n'
L1384 side not in rows and rows[merged]["first_parent"] == parent → ('82b31f01c399e25d16d9c2c38ae6778a63c2b502' not in {'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d': {'sha': 'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d', 'first_parent': None,...t': '48137d6874fab742fa066d5c2797b566c90ac8dc', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '60aa774596e2...90bc0eb9c6da4' == '60aa774596e2...90bc0eb9c6da4'
L1385 "database_migration" in rows[merged] → 'database_migration' in {'sha': '0223ad6c04c7753da1d242d22d8fbaf8cf9be196', 'first_parent': '60aa774596e295f87d63ad3c62e90bc0eb9c6da4', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L1387 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L1388 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L1393 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1394 not rows[merged]["changes"] → not []
L1395 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L1400 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1402 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1402 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1402 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1407 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1408 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': '60aa774596e295f87d63ad3c62e90bc0eb9c6da4', 'first_parent': 'e8f0de90a5fa484cde2f6c23d371f56116100fcf', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L1410 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L1541 source.count(old) == 1 → 1 == 1
L1541 source.count(old) == 1 → 1 == 1
L1541 source.count(old) == 1 → 1 == 1
L1541 source.count(old) == 1 → 1 == 1
L1506 branch not in rows and rows[merged]["first_parent"] == check_source → ('069aeb04db93c21439da0ad8a6497356cdb594ef' not in {'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d': {'sha': 'a76bcd7f52bc0fe8c1d580f1aa01bb0e83a1e41d', 'first_parent': None,...t': '48137d6874fab742fa066d5c2797b566c90ac8dc', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '0bd57f53b15d...2fadf516c7cb4' == '0bd57f53b15d...2fadf516c7cb4'
L1507 "session_route" in rows[merged] → 'session_route' in {'sha': '833a9c1623e2daae7c6e69e49a7e35146d49372e', 'first_parent': '0bd57f53b15d6b32f8a74e3a82e2fadf516c7cb4', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L1509 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L1518 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '833a9c1623e2daae7c6e69e49a7e35146d49372e', 'first_parent': '0bd57f53b15d6b32f8a74e3a82e2fadf516c7cb4', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L1519 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L1520 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L1521 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L1522 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1523 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L1524 not rows[reroute]["session_route"]["links"] → not {}
L1529 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1530 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1529 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1530 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1529 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1530 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1529 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1530 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1529 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1530 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L1533 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1533 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1533 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1533 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1536 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...5d0ea61244f7a45945\nGitの件名：Restore the implementation\n\n受入テスト定義の変更なし\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

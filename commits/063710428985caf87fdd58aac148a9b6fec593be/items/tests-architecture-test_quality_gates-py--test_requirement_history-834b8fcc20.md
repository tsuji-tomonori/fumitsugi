# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1159 list(transition(old, old)) == [] → [] == []
L1160 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L1161 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L1180 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L1181 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L1184 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L1233 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['d0379eb2a6f...a3f6e9fa3df9'] == ['d0379eb2a6f...a3f6e9fa3df9']
L1234 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L1235 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1236 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1237 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1238 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, 'd0379...b19c06f3a45d'] == [None, 'd0379...b19c06f3a45d']
L1239 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1240 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L1241 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L1288 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L1291 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L1292 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L1293 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L1294 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L1295 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1296 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L1297 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1299 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1299 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1299 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1299 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1301 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '0018d59726ed7c0bb0bf93ed53deedd7b3863284', 'first_parent': 'eaf3406186ac40a39d0bb5d2a24e1e443137006c', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L1301 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '68aeeb500a34d778f7bde911773538d618b598c2', 'first_parent': 'f6d2ad13e050b070bb3cdb59e1c52db9a8c478e3', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L1303 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Change model with unreadable correspondence\n\n受入テスト定義の変更なし\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Cha
L1398 branch not in rows and rows[merged]["first_parent"] == parent → ('0be55388930d58cf5b8e77e27d5713475289a9ca' not in {'d0379eb2a6f956c0d1fe9522fd65cb9beb02d19f': {'sha': 'd0379eb2a6f956c0d1fe9522fd65cb9beb02d19f', 'first_parent': None,...t': '21db27d6828459a2998fe80d3dffa6f3a98d6314', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '11f71fc56e37...d014fd21c351a' == '11f71fc56e37...d014fd21c351a'
L1399 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': 'fb77555110542414f9238d483a6f49ddd762794b', 'first_parent': '11f71fc56e3720d48099fe88184d014fd21c351a', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L1401 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L1402 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L1408 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1409 not rows[merged]["changes"] → not []
L1410 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L1412 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L1413 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L1415 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1422 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1423 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1422 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1423 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1422 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L1423 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1426 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1426 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1426 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1426 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1430 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1433 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L1434 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e versioning assertion\n\n- 変更\u3000OPS-011\u3000`tests/architecture/test_infrastructure.py::test_durable_storage`\n\n'
L1484 side not in rows and rows[merged]["first_parent"] == parent → ('bbb7b174b04bb038ecf6eb78221fdb98df9107f5' not in {'d0379eb2a6f956c0d1fe9522fd65cb9beb02d19f': {'sha': 'd0379eb2a6f956c0d1fe9522fd65cb9beb02d19f', 'first_parent': None,...t': '21db27d6828459a2998fe80d3dffa6f3a98d6314', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '522d3fca5d8d...d2b9deb56e8e0' == '522d3fca5d8d...d2b9deb56e8e0'
L1485 "database_migration" in rows[merged] → 'database_migration' in {'sha': '003c2cc5b7fc420bbade659445ea3a2c54291bdf', 'first_parent': '522d3fca5d8d556948b1bb77728d2b9deb56e8e0', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L1487 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L1488 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L1493 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1494 not rows[merged]["changes"] → not []
L1495 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L1500 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1502 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1502 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1502 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1507 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1508 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': '522d3fca5d8d556948b1bb77728d2b9deb56e8e0', 'first_parent': '792fad32cc1397a485de681c8c89713904cd3b7a', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L1510 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L1641 source.count(old) == 1 → 1 == 1
L1641 source.count(old) == 1 → 1 == 1
L1641 source.count(old) == 1 → 1 == 1
L1641 source.count(old) == 1 → 1 == 1
L1606 branch not in rows and rows[merged]["first_parent"] == check_source → ('b84ab5b90a36774d28bfbba3d8758458df2999e3' not in {'d0379eb2a6f956c0d1fe9522fd65cb9beb02d19f': {'sha': 'd0379eb2a6f956c0d1fe9522fd65cb9beb02d19f', 'first_parent': None,...t': '21db27d6828459a2998fe80d3dffa6f3a98d6314', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'c155634566e6...3eff7fb62cc72' == 'c155634566e6...3eff7fb62cc72'
L1607 "session_route" in rows[merged] → 'session_route' in {'sha': 'ba51e2dcb4d9d3c0cf2244ba0eb8a82179e35bea', 'first_parent': 'c155634566e628023586c7a77c83eff7fb62cc72', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L1609 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L1618 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': 'ba51e2dcb4d9d3c0cf2244ba0eb8a82179e35bea', 'first_parent': 'c155634566e628023586c7a77c83eff7fb62cc72', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L1619 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L1620 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L1621 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L1622 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1623 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L1624 not rows[reroute]["session_route"]["links"] → not {}
L1629 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1630 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1629 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1630 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1629 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1630 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1629 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1630 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1629 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1630 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L1633 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1633 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1633 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1633 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1636 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...d685acb5e60599f76b\nGitの件名：Restore the implementation\n\n受入テスト定義の変更なし\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

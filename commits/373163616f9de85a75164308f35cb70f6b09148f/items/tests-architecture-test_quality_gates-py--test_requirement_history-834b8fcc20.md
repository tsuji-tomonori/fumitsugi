# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L931 list(transition(old, old)) == [] → [] == []
L932 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L933 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L952 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L953 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L956 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L1005 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['bf9983bb1bc...51844b3131f0'] == ['bf9983bb1bc...51844b3131f0']
L1006 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L1007 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1008 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1009 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1010 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, 'bf998...a2395ee18433'] == [None, 'bf998...a2395ee18433']
L1011 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1012 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L1013 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L1060 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L1063 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L1064 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L1065 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L1066 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L1067 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1068 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L1069 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1071 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1071 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1071 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1071 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1073 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '592cef493e92d5f8eb096e3d86b20a758e7e53e4', 'first_parent': '3d2f6182a4cc84b901af3bda460acf9658634245', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L1073 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': 'd852a3098bcdb7597b9f3a5ad212c466852ccd2e', 'first_parent': 'f329e76d4762224ea47105b0754c4e9c31738ae0', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L1075 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Change model with unreadable correspondence\n\n受入テスト定義の変更なし\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Cha
L1170 branch not in rows and rows[merged]["first_parent"] == parent → ('71ccc47176d682cce0f774e83dfd2c423d0932f0' not in {'bf9983bb1bc28a6078f5be3fe25502c7d8941116': {'sha': 'bf9983bb1bc28a6078f5be3fe25502c7d8941116', 'first_parent': None,...t': '23d23f43878654fa7c9f13f3322e141713539c09', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'a8294109a8e5...57f4ccb825497' == 'a8294109a8e5...57f4ccb825497'
L1171 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': '22544c52ba5822d33b8afa52169195512a89bb1a', 'first_parent': 'a8294109a8e56b796dc3e12f10a57f4ccb825497', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L1173 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L1174 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L1180 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1181 not rows[merged]["changes"] → not []
L1182 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L1184 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L1185 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L1187 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1194 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1195 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1194 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1195 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1194 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L1195 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1198 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1198 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1198 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1198 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1202 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1205 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L1206 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e versioning assertion\n\n- 変更\u3000OPS-011\u3000`tests/architecture/test_infrastructure.py::test_durable_storage`\n\n'
L1256 side not in rows and rows[merged]["first_parent"] == parent → ('38af045450ad205bbd144734a7ace86e6e3174c8' not in {'bf9983bb1bc28a6078f5be3fe25502c7d8941116': {'sha': 'bf9983bb1bc28a6078f5be3fe25502c7d8941116', 'first_parent': None,...t': '23d23f43878654fa7c9f13f3322e141713539c09', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'cd2f7aa02d41...56b4a595e51ce' == 'cd2f7aa02d41...56b4a595e51ce'
L1257 "database_migration" in rows[merged] → 'database_migration' in {'sha': '3694fc684405ecd42eeb83a7b77ff02784716efb', 'first_parent': 'cd2f7aa02d41beef0c969507d7d56b4a595e51ce', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L1259 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L1260 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L1265 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1266 not rows[merged]["changes"] → not []
L1267 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L1272 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1274 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1274 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1274 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1279 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1280 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': 'cd2f7aa02d41beef0c969507d7d56b4a595e51ce', 'first_parent': '59626757aa12e9df32b7d0b1796bc06f7402d960', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L1282 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L1413 source.count(old) == 1 → 1 == 1
L1413 source.count(old) == 1 → 1 == 1
L1413 source.count(old) == 1 → 1 == 1
L1413 source.count(old) == 1 → 1 == 1
L1378 branch not in rows and rows[merged]["first_parent"] == check_source → ('d9a388a14f15241eff405acd0f80aa53b13a5550' not in {'bf9983bb1bc28a6078f5be3fe25502c7d8941116': {'sha': 'bf9983bb1bc28a6078f5be3fe25502c7d8941116', 'first_parent': None,...t': '23d23f43878654fa7c9f13f3322e141713539c09', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '427ee11c7ee9...d5167cfbafd43' == '427ee11c7ee9...d5167cfbafd43'
L1379 "session_route" in rows[merged] → 'session_route' in {'sha': '3d3c52180940700aff8438e229635e7b18c44d4d', 'first_parent': '427ee11c7ee9558cf41fe8e38ddd5167cfbafd43', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L1381 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L1390 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '3d3c52180940700aff8438e229635e7b18c44d4d', 'first_parent': '427ee11c7ee9558cf41fe8e38ddd5167cfbafd43', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L1391 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L1392 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L1393 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L1394 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1395 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L1396 not rows[reroute]["session_route"]["links"] → not {}
L1401 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1402 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1401 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1402 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1401 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1402 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1401 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1402 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1401 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1402 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L1405 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1405 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1405 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1405 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1408 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e11a1b268a27c9f773\nGitの件名：Restore the implementation\n\n受入テスト定義の変更なし\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

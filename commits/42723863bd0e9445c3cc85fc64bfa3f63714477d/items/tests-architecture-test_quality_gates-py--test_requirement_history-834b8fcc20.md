# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2992 list(transition(old, old)) == [] → [] == []
L2993 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L2994 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L3013 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L3014 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L3017 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L3066 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['6c2f1a682cc...734e5e86c905'] == ['6c2f1a682cc...734e5e86c905']
L3067 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L3068 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L3069 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L3070 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L3071 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, '6c2f1...7658d8283a7b'] == [None, '6c2f1...7658d8283a7b']
L3072 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L3073 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L3074 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L3078 "対象：全5版" in summary and initial in summary and merged in summary → ('対象：全5版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017238613a60ed7a2c6f734e5... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' and '6c2f1a682cc47648b5bb5d0b816d3fce725dbfac' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017
L3079 "固定IDの導入前 1版" in summary and "旧形式を復元できず 1版" in summary → ('固定IDの導入前 1版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017238613a60ed7a2c6f734e5... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' and '旧形式を復元できず 1版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017238613a60ed7a2c6f734e5.
L3080 "Gitに明記なし（件名のみ） 5版" in summary → 'Gitに明記なし（件名のみ） 5版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017238613a60ed7a2c6f734e5... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n'
L3081 summary in (out / "history.md").read_text() → '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `6c2f1a682cc47648b5bb5d0b816d3fce725dbfac`、検証対象SHA `11d40781017238613a60ed7a2c6f734e5... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...:test_sample`\n\n変更理由：Gitに明記なし（件名のみ
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
L3131 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L3134 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L3135 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L3136 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L3137 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L3138 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3139 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L3140 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3142 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3142 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3142 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3142 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3144 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '770623f2581f6e934c3789cac8722b4578cd8c9d', 'first_parent': 'e0db03a476723af6705c0ccceef101c03f488e05', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L3144 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '504d4f84d23a0a6c078502f33a1f7cbec20935da', 'first_parent': '2ee9617b64599c8116fb7d5e0f390bfa4de27fb6', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L3146 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...n実装・資材影響：影響候補を特定できず\n- 静的変更 2 件、影響候補 0 条件、未追跡 2 件、復元不能 0 ファイル。\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...n実装・資材
L3241 branch not in rows and rows[merged]["first_parent"] == parent → ('7fed0155d1ba92f0a3b41886caaa0f96c3d429f3' not in {'6c2f1a682cc47648b5bb5d0b816d3fce725dbfac': {'sha': '6c2f1a682cc47648b5bb5d0b816d3fce725dbfac', 'first_parent': None,...t': '6519294a4f84a51f0582f3a2e95fec55fbba7af6', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '1640bbe39302...13025f277bcfe' == '1640bbe39302...13025f277bcfe'
L3242 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': '79cf014405322b2beeda213ea072fd02243552c4', 'first_parent': '1640bbe3930204b0fbeef9267d713025f277bcfe', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L3244 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L3245 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L3251 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3252 not rows[merged]["changes"] → not []
L3253 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L3255 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L3256 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L3258 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L3265 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L3266 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3265 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L3266 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3265 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L3266 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3269 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3269 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3269 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3269 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3273 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3276 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L3277 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...ble_storage`\n\n変更理由：Gitに明記なし（件名のみ）\n\n実装・資材影響：静的影響候補あり\n- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。\n- 候補条件：OPS-011\n\n'
L3327 side not in rows and rows[merged]["first_parent"] == parent → ('9a1b88cdeb7dac1bdbd79fc5564dd7043e78a244' not in {'6c2f1a682cc47648b5bb5d0b816d3fce725dbfac': {'sha': '6c2f1a682cc47648b5bb5d0b816d3fce725dbfac', 'first_parent': None,...t': '6519294a4f84a51f0582f3a2e95fec55fbba7af6', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'c8ce368f1018...e1ea44a68865b' == 'c8ce368f1018...e1ea44a68865b'
L3328 "database_migration" in rows[merged] → 'database_migration' in {'sha': 'fdb21147c8eb8854ebf9a4a187353c15b755b5ca', 'first_parent': 'c8ce368f1018be31d92bc9da81fe1ea44a68865b', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L3330 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L3331 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L3336 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L3337 not rows[merged]["changes"] → not []
L3338 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L3343 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3345 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3345 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3345 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3350 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L3351 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': 'c8ce368f1018be31d92bc9da81fe1ea44a68865b', 'first_parent': '07ff52051f54d9b0c86194e7b26e29b2593e5266', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L3353 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L3484 source.count(old) == 1 → 1 == 1
L3484 source.count(old) == 1 → 1 == 1
L3484 source.count(old) == 1 → 1 == 1
L3484 source.count(old) == 1 → 1 == 1
L3484 source.count(old) == 1 → 1 == 1
L3449 branch not in rows and rows[merged]["first_parent"] == check_source → ('3a63f33ca2f95ce973e2d49055dabe19eb5d62a9' not in {'6c2f1a682cc47648b5bb5d0b816d3fce725dbfac': {'sha': '6c2f1a682cc47648b5bb5d0b816d3fce725dbfac', 'first_parent': None,...t': '6519294a4f84a51f0582f3a2e95fec55fbba7af6', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '2fbcdeaa51f2...ab4903fe4cde4' == '2fbcdeaa51f2...ab4903fe4cde4'
L3450 "session_route" in rows[merged] → 'session_route' in {'sha': '0ab7bbdb0a4259f132db15b6badf8271123a32ee', 'first_parent': '2fbcdeaa51f2d2b5f92c311fdb0ab4903fe4cde4', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L3452 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L3461 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '0ab7bbdb0a4259f132db15b6badf8271123a32ee', 'first_parent': '2fbcdeaa51f2d2b5f92c311fdb0ab4903fe4cde4', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L3462 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L3463 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L3464 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L3465 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L3466 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L3467 not rows[reroute]["session_route"]["links"] → not {}
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3472 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3473 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L3476 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3476 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3476 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3476 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3479 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...的影響候補あり\n- 静的変更 4 件、影響候補 1 条件、未追跡 1 件、復元不能 1 ファイル。\n- 候補条件：ACCESS-001\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

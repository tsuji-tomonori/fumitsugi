# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3035 list(transition(old, old)) == [] → [] == []
L3036 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L3037 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L3056 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L3057 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L3060 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L3109 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['4b2eeb96b11...78b842bd3605'] == ['4b2eeb96b11...78b842bd3605']
L3110 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L3111 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L3112 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L3113 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L3114 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, '4b2ee...41d0331121c4'] == [None, '4b2ee...41d0331121c4']
L3115 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L3116 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L3117 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L3121 "対象：全5版" in summary and initial in summary and merged in summary → ('対象：全5版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f84e79a7888a9a8fcc78b84... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' and '4b2eeb96b11200637ad8f1e32fad8f5fd61298e6' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f
L3122 "固定IDの導入前 1版" in summary and "旧形式を復元できず 1版" in summary → ('固定IDの導入前 1版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f84e79a7888a9a8fcc78b84... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' and '旧形式を復元できず 1版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f84e79a7888a9a8fcc78b84.
L3123 "Gitに明記なし（件名のみ） 5版" in summary → 'Gitに明記なし（件名のみ） 5版' in '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f84e79a7888a9a8fcc78b84... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n'
L3124 summary in (out / "history.md").read_text() → '## 全第一親履歴の集計\n\n- 対象：全5版、最初のSHA `4b2eeb96b11200637ad8f1e32fad8f5fd61298e6`、検証対象SHA `3491a8c056f84e79a7888a9a8fcc78b84... 5版。\n- 静的未追跡：延べ2件（異なる識別子2件）。復元不能：延べ0ファイル。\n- 最新統合差分の未追跡：1件、復元不能：0ファイル。\n- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。\n' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...:test_sample`\n\n変更理由：Gitに明記なし（件名のみ
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
期待した例外 ValueError → 第一親の履歴が不足・重複または断絶しています。
L3174 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L3177 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L3178 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L3179 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L3180 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L3181 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3182 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L3183 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3185 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3185 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3185 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3185 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L3187 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '206c17a37d0ad0927b07ab54b83cb2aa0b17d6c8', 'first_parent': 'f055ccbc814042d89f63d14743994615ae9f148b', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L3187 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': 'c647f77a0874604df46a8023430a5ed5da8b073b', 'first_parent': 'da7bcba2a14cd66f1bd81a03ec8333282898c142', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L3189 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...n実装・資材影響：影響候補を特定できず\n- 静的変更 2 件、影響候補 0 条件、未追跡 2 件、復元不能 0 ファイル。\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...n実装・資材
L3284 branch not in rows and rows[merged]["first_parent"] == parent → ('2e77b45d41e192637050bee161696f7afe9620e2' not in {'4b2eeb96b11200637ad8f1e32fad8f5fd61298e6': {'sha': '4b2eeb96b11200637ad8f1e32fad8f5fd61298e6', 'first_parent': None,...t': '93ef3b3c95d3a6871b77a7219a10b53238ef47eb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '504e2e336d23...2ec31394428ea' == '504e2e336d23...2ec31394428ea'
L3285 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': 'efa7a1e073cb6fd33f0b0da25b929e9147676b16', 'first_parent': '504e2e336d23287bf505843ee0e2ec31394428ea', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L3287 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L3288 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L3294 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3295 not rows[merged]["changes"] → not []
L3296 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L3298 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L3299 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L3301 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L3308 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L3309 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3308 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L3309 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3308 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L3309 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L3312 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3312 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3312 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3312 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L3316 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3319 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L3320 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...ble_storage`\n\n変更理由：Gitに明記なし（件名のみ）\n\n実装・資材影響：静的影響候補あり\n- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。\n- 候補条件：OPS-011\n\n'
L3370 side not in rows and rows[merged]["first_parent"] == parent → ('2be2d6fd1f4eb06cff60c36a86b0af2b2a4981ae' not in {'4b2eeb96b11200637ad8f1e32fad8f5fd61298e6': {'sha': '4b2eeb96b11200637ad8f1e32fad8f5fd61298e6', 'first_parent': None,...t': '93ef3b3c95d3a6871b77a7219a10b53238ef47eb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '829764abe9dc...2d85f4f3f4d05' == '829764abe9dc...2d85f4f3f4d05'
L3371 "database_migration" in rows[merged] → 'database_migration' in {'sha': 'ab162c97e8a2f52c916697f7c87e388e8eb1e1d5', 'first_parent': '829764abe9dc69dc7f465172fd42d85f4f3f4d05', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L3373 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L3374 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L3379 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L3380 not rows[merged]["changes"] → not []
L3381 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L3386 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3388 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3388 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3388 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L3393 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L3394 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': '829764abe9dc69dc7f465172fd42d85f4f3f4d05', 'first_parent': '44adff53a3b53e9e18480d324e4b4922c1155d06', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L3396 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L3527 source.count(old) == 1 → 1 == 1
L3527 source.count(old) == 1 → 1 == 1
L3527 source.count(old) == 1 → 1 == 1
L3527 source.count(old) == 1 → 1 == 1
L3527 source.count(old) == 1 → 1 == 1
L3492 branch not in rows and rows[merged]["first_parent"] == check_source → ('cb7737e7df2d9669139ce9e59c30672b3e218c5c' not in {'4b2eeb96b11200637ad8f1e32fad8f5fd61298e6': {'sha': '4b2eeb96b11200637ad8f1e32fad8f5fd61298e6', 'first_parent': None,...t': '93ef3b3c95d3a6871b77a7219a10b53238ef47eb', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '8aba7598e8be...ab1a6f7be6436' == '8aba7598e8be...ab1a6f7be6436'
L3493 "session_route" in rows[merged] → 'session_route' in {'sha': '2cfbe90ba874b3d072365c9e73ca8a05a600bbd6', 'first_parent': '8aba7598e8be6e404f13109f4dcab1a6f7be6436', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L3495 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L3504 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '2cfbe90ba874b3d072365c9e73ca8a05a600bbd6', 'first_parent': '8aba7598e8be6e404f13109f4dcab1a6f7be6436', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L3505 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L3506 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L3507 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L3508 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L3509 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L3510 not rows[reroute]["session_route"]["links"] → not {}
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L3515 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L3516 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L3519 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3519 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3519 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3519 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L3522 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...的影響候補あり\n- 静的変更 4 件、影響候補 1 条件、未追跡 1 件、復元不能 1 ファイル。\n- 候補条件：ACCESS-001\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

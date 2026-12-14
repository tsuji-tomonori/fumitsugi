# 第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1494 list(transition(old, old)) == [] → [] == []
L1495 list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
L1496 list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ] → [('PUB-001', ...::test_save')] == [('PUB-001', ...::test_save')]
期待した例外 ValueError → ID再利用: PUB-001
L1515 changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"} → {'test_save'} == {'test_save'}
L1516 changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    } → {'test_save'} == {'test_save'}
L1519 not changes("tests/helpers.py", "\n" + files["tests/helpers.py"]) → not set()
L1568 [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged → (['d095a245a17...b6b3faeb9094'] == ['d095a245a17...b6b3faeb9094']
L1569 rows[0]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L1570 rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1571 rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == [] → ('\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1572 rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == [] → ('\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1573 [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered] → [None, 'd095a...381fc2d26249'] == [None, 'd095a...381fc2d26249']
L1574 rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]] → [['QA-001', '...test_sample']] == [['QA-001', '...test_sample']]
L1575 rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"] → ['deploy/roll...t_example.py'] == ['deploy/roll...t_example.py']
L1576 rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject" → ('Merge side branch' == 'Merge side branch'
L1623 change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"} → ({'path': 'tests/formal/publication.qnt', 'binding_source': 'packages/tools/ci/formal_scope.py', 'status': '関連する形式検査先が変更', 'links': {'PUB-001': 'tests/test_example.py::test_publication'}} and {'PUB-001': '..._publication'} == {'PUB-001': '..._publication'}
L1626 rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし" → ([] == []
L1627 change["path"] == str(path) and change["binding_source"] == str(scope) → ('tests/formal/publication.qnt' == 'tests/formal/publication.qnt'
L1628 change["status"] == "関連する形式検査先が変更" → '\u95a2\u9023...c\u5909\u66f4' == '\u95a2\u9023...c\u5909\u66f4'
L1629 rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能" → '\u30e2\u30c7...3\u4e0d\u80fd' == '\u30e2\u30c7...3\u4e0d\u80fd'
L1630 rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1631 rows[formatting]["formal_publication"]["status"] == "空行だけの変更" → '\u7a7a\u884c...e\u5909\u66f4' == '\u7a7a\u884c...e\u5909\u66f4'
L1632 rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1634 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1634 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1634 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1634 rows[ref]["formal_publication"]["links"] == {} → {} == {}
L1636 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': 'a87a653fdd0c6fea491df80011c9170a05b115e6', 'first_parent': 'a831bb3f7402b40c2abba8b9ed4bbcc1e95f78fb', 'reason': 'Add declared formal check bindings', 'reason_source': 'git_subject', ...}
L1636 "formal_publication" not in rows[ref] → 'formal_publication' not in {'sha': '3a0df7503ff2d560117142c4906dccdbbe6e4445', 'first_parent': '48cefca8c2d960dea7550010ac012b5a9dda13ff', 'reason': 'Add unrelated formal model', 'reason_source': 'git_subject', ...}
L1638 "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown → ('当時の明示対応' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Change model with unreadable correspondence\n\n受入テスト定義の変更なし\n\n公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず\n\n' and '実行結果ではない' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...件名：Cha
L1733 branch not in rows and rows[merged]["first_parent"] == parent → ('ee9907113546222e7f55d10ddbd4e2b8d0ab1ae5' not in {'d095a245a1723650bcf77af93543233be979b107': {'sha': 'd095a245a1723650bcf77af93543233be979b107', 'first_parent': None,...t': '9c230c57ae783fe39848f4bac12a6a0118230c32', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'f190892618b0...9a1844b93b332' == 'f190892618b0...9a1844b93b332'
L1734 "deployment_storage" in rows[merged] → 'deployment_storage' in {'sha': '17c43ca1e53c0a6e8e9b7744866d557b47a31a29', 'first_parent': 'f190892618b0b550739bbbc12fe9a1844b93b332', 'reason': 'Integrate the storage change', 'reason_source': 'git_subject', ...}
L1736 result["status"] == "永続ストレージ配備定義が変更" → '\u6c38\u7d9a...c\u5909\u66f4' == '\u6c38\u7d9a...c\u5909\u66f4'
L1737 result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ] → ['AWS::DSQL::...:Bucket/Site'] == ['AWS::DSQL::...:Bucket/Site']
L1743 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1744 not rows[merged]["changes"] → not []
L1745 rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能" → '\u914d\u5099...3\u4e0d\u80fd' == '\u914d\u5099...3\u4e0d\u80fd'
L1747 prior["status"] == "当時はOPS-011未登録" and not prior["links"] → ('\u5f53\u6642...a\u767b\u9332' == '\u5f53\u6642...a\u767b\u9332'
L1748 prior["resources"] == ["AWS::S3::Bucket/Evidence"] → ['AWS::S3::Bucket/Evidence'] == ['AWS::S3::Bucket/Evidence']
L1750 (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    ) → ('\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1757 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1758 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1757 result["resources"] == affected → ['AWS::S3::Bu...:Bucket/Site'] == ['AWS::S3::Bu...:Bucket/Site']
L1758 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1757 result["resources"] == affected → ['AWS::DSQL::...ter/Database'] == ['AWS::DSQL::...ter/Database']
L1758 result["links"] == {"OPS-011": f"{test}::test_durable_storage"} → {'OPS-011': '...able_storage'} == {'OPS-011': '...able_storage'}
L1761 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1761 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1761 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1761 unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"] → ('\u6c38\u7d9a...7\u304d\u305a' == '\u6c38\u7d9a...7\u304d\u305a'
L1765 insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"] → ('\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1768 all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered)) → True
L1769 "当時の明示対応　OPS-011" in (out / "history.md").read_text() → '当時の明示対応\u3000OPS-011' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...e versioning assertion\n\n- 変更\u3000OPS-011\u3000`tests/architecture/test_infrastructure.py::test_durable_storage`\n\n'
L1819 side not in rows and rows[merged]["first_parent"] == parent → ('fc2dade24a00efb4064f5a034e4daceaf7697bc4' not in {'d095a245a1723650bcf77af93543233be979b107': {'sha': 'd095a245a1723650bcf77af93543233be979b107', 'first_parent': None,...t': '9c230c57ae783fe39848f4bac12a6a0118230c32', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and '97a9e1f7728b...38d8e4381d882' == '97a9e1f7728b...38d8e4381d882'
L1820 "database_migration" in rows[merged] → 'database_migration' in {'sha': '758477c495ebec450cfaff4409656557604dceed', 'first_parent': '97a9e1f7728b860e2e1a5a0d85838d8e4381d882', 'reason': 'Integrate migration', 'reason_source': 'git_subject', ...}
L1822 migration_evidence["status"] == "移行定義が変更" → '\u79fb\u884c...c\u5909\u66f4' == '\u79fb\u884c...c\u5909\u66f4'
L1823 migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ] → ['packages/ba....py::connect'] == ['packages/ba....py::connect']
L1828 migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1829 not rows[merged]["changes"] → not []
L1830 rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    } → {'status': '当....py::SCHEMA']} == {'status': '当....py::SCHEMA']}
L1835 rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []} → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1837 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1837 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1837 rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        } → {'status': '移...'symbols': []} == {'status': '移...'symbols': []}
L1842 rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"} → {'OPS-006': '...st_migration'} == {'OPS-006': '...st_migration'}
L1843 "database_migration" not in rows[parent] → 'database_migration' not in {'sha': '97a9e1f7728b860e2e1a5a0d85838d8e4381d882', 'first_parent': 'eeb540d37384dabf4771e3b1e4451600e579d59a', 'reason': 'Register the migration and storage checks', 'reason_source': 'git_subject', ...}
L1845 "移行定義が変更" in output and "当時の明示対応　OPS-006" in output → ('移行定義が変更' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...u3000`packages/database/src/store.py::SCHEMA`\n- 当時の明示対応\u3000OPS-006\u3000`tests/test_example.py::test_migration`\n\n' and '当時の明示対応\u3000OPS-006' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定
L1976 source.count(old) == 1 → 1 == 1
L1976 source.count(old) == 1 → 1 == 1
L1976 source.count(old) == 1 → 1 == 1
L1976 source.count(old) == 1 → 1 == 1
L1941 branch not in rows and rows[merged]["first_parent"] == check_source → ('81e2b756d1e36ef3247977f9dbe35f20f59c5c69' not in {'d095a245a1723650bcf77af93543233be979b107': {'sha': 'd095a245a1723650bcf77af93543233be979b107', 'first_parent': None,...t': '9c230c57ae783fe39848f4bac12a6a0118230c32', 'reason': 'Recover catalog', 'reason_source': 'git_subject', ...}, ...} and 'b470a8f98a18...6f4f03feb738b' == 'b470a8f98a18...6f4f03feb738b'
L1942 "session_route" in rows[merged] → 'session_route' in {'sha': '761b30a186c2ead4c04792561c8c5921ee4c0c38', 'first_parent': 'b470a8f98a186caebcf1396bf5e6f4f03feb738b', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...}
L1944 result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    } → {'path': '/lo...on_exchange'}} == {'path': '/lo...on_exchange'}}
L1953 not rows[merged]["changes"] and "database_migration" not in rows[merged] → (not [] and 'database_migration' not in {'sha': '761b30a186c2ead4c04792561c8c5921ee4c0c38', 'first_parent': 'b470a8f98a186caebcf1396bf5e6f4f03feb738b', 'reason': 'Integrate a change for the known session route', 'reason_source': 'git_subject', ...})
L1954 rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前" → '\u65e2\u77e5...e\u5165\u524d' == '\u65e2\u77e5...e\u5165\u524d'
L1955 rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能" → '\u975e\u63b2...3\u4e0d\u80fd' == '\u975e\u63b2...3\u4e0d\u80fd'
L1956 rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"} → {'認証設定': '当時はACCESS-018未登録'} == {'認証設定': '当時はACCESS-018未登録'}
L1957 rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし" → '\u65e2\u77e5...6\u306a\u3057' == '\u65e2\u77e5...6\u306a\u3057'
L1958 rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"} → {'HTTPメソッド': '検査との明示対応なし'} == {'HTTPメソッド': '検査との明示対応なし'}
L1959 not rows[reroute]["session_route"]["links"] → not {}
L1964 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1965 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1964 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1965 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1964 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1965 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1964 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1965 list(item["links"]) == [other] → ['ACCESS-001'] == ['ACCESS-001']
L1964 item["aspects"][aspect] == f"当時の{cid}との対応を確認できず" → '\u5f53\u6642...7\u304d\u305a' == '\u5f53\u6642...7\u304d\u305a'
L1965 list(item["links"]) == [other] → ['ACCESS-018'] == ['ACCESS-018']
L1968 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1968 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1968 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1968 item["status"] == "経路または参照実装を静的に復元できず" and not item["links"] → ('\u7d4c\u8def...7\u304d\u305a' == '\u7d4c\u8def...7\u304d\u305a'
L1971 "当時の明示対応　ACCESS-018" in (out / "history.md").read_text() → '当時の明示対応\u3000ACCESS-018' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...6c58de75420ebadbfb\nGitの件名：Restore the implementation\n\n受入テスト定義の変更なし\n\n非掲載経路 `/login/session`：経路または参照実装を静的に復元できず\n\n'
期待した例外 ValueError → 履歴が不足しています。
```

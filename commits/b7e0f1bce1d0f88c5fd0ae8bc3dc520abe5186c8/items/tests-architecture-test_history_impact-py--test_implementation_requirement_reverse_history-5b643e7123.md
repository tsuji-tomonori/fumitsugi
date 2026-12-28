# 間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。

検査項目 `tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L96 list(rows) == [initial, introduced, merged, unrelated, formatting, asset, latest] → ['ee90ea9c7ac...93a3a92', ...] == ['ee90ea9c7ac...93a3a92', ...]
L97 rows[initial]["status"] == "固定IDの導入前" → '\u56fa\u5b9a...e\u5165\u524d' == '\u56fa\u5b9a...e\u5165\u524d'
L98 rows[introduced]["implementation_impact"]["status"] == "固定ID導入時（第一親に固定IDなし）" → '\u56fa\u5b9a...a\u3057\uff09' == '\u56fa\u5b9a...a\u3057\uff09'
L99 rows[merged]["changes"] == [] → [] == []
L102 binding["symbols"] == ["packages.backend.src.helper.change"] → ['packages.ba...elper.change'] == ['packages.ba...elper.change']
L103 binding["test"] == ["tests/test_example.py::test_save"] → ['tests/test_...y::test_save'] == ['tests/test_...y::test_save']
L104 binding["operations"] == ["POST /api/items"] → ['POST /api/items'] == ['POST /api/items']
L105 set(binding["via"]) == {"当時のテスト静的依存", "当時の公開操作と要件登録"} → {'当時のテスト静的依存', '当時の公開操作と要件登録'} == {'当時のテスト静的依存', '当時の公開操作と要件登録'}
L106 rows[merged]["recorded_reason"]["entries"] == [
        {"sha": changed, "field": "受入変更理由", "text": "判定を見直す"},
        {"sha": changed, "field": "要件への影響", "text": "機能変更"},
        {"sha": changed, "field": "要件対応", "text": "PUB-001 tests/test_example.py::test_save"},
    ] → [{'sha': '1f9...::test_save'}] == [{'sha': '1f9...::test_save'}]
L111 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.backend.src.helper.unrelated"] → ['packages.ba...er.unrelated'] == ['packages.ba...er.unrelated']
L112 rows[unrelated]["recorded_reason"] == {"status": "Gitに明記なし（件名のみ）", "entries": []} → {'status': 'G...'entries': []} == {'status': 'G...'entries': []}
L113 rows[formatting]["implementation_impact"]["status"] == "定義・資材差分なし" → '\u5b9a\u7fa9...6\u306a\u3057' == '\u5b9a\u7fa9...6\u306a\u3057'
L114 rows[asset]["implementation_impact"]["links"]["QA-001"]["symbols"] == ["tests/data.json"] → ['tests/data.json'] == ['tests/data.json']
L115 rows[latest]["implementation_impact"]["links"]["QA-001"]["symbols"] == [
        "tests.fixture_helper.fixture_value"
    ] → ['tests.fixtu...ixture_value'] == ['tests.fixtu...ixture_value']
L119 "歴史的未追跡の現行版との照合" in report → '歴史的未追跡の現行版との照合' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...test_fixture`\n\n変更理由：Gitに明記なし（件名のみ）\n\n実装・資材影響：静的影響候補あり\n- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。\n- 候補条件：QA-001\n\n'
L121 "packages.backend.src.helper.unrelated" in section → 'packages.backend.src.helper.unrelated' in '\n\n`packages.backend.src.helper.unrelated`、`packages/tools/ci/conditions.json`\n\n- 読取可能な全版で既知の固定ID 2 件（現行参照 2 件）。再利用拒否。\n'
L123 inverse["source"] == latest → '89ad56bd08bf...87a4e79f1822c' == '89ad56bd08bf...87a4e79f1822c'
L124 merged in {record["sha"] for record in inverse["conditions"]["PUB-001"]} → 'bfe3637d2b863e76402c972ee38a8a5dc5fd765d' in {'3dc2917497488535925f4b4c9425df1051921b00', 'bfe3637d2b863e76402c972ee38a8a5dc5fd765d'}
L125 {unrelated, formatting}.isdisjoint(record["sha"] for record in inverse["conditions"]["PUB-001"]) → True
L126 latest in {record["sha"] for record in inverse["conditions"]["QA-001"]} → '89ad56bd08bfc2195c5a05de2a587a4e79f1822c' in {'3dc2917497488535925f4b4c9425df1051921b00', '89ad56bd08bfc2195c5a05de2a587a4e79f1822c', 'e6189b9dc88827599b85420f0e899009893a3a92'}
L336 "当時のソース検査の明示比較" in rows[named]["implementation_impact"]["links"]["UI-001"]["via"] → '当時のソース検査の明示比較' in ['当時のソース検査の明示比較', '当時のテスト静的依存']
L337 "UI-002" not in rows[named]["implementation_impact"]["links"] → 'UI-002' not in {'UI-001': {'test': ['tests/test_browser_ref.py::test_source'], 'symbols': ['packages.frontend.src.web_app.page.visible'], 'operations': [], 'via': ['当時のソース検査の明示比較', '当時のテスト静的依存']}}
L338 "当時のCJS固定撮影ID・要素参照" in rows[captured]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID・要素参照' in ['当時のCJS固定撮影ID・要素参照']
L339 "UI-001" not in rows[captured]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['packages.frontend.src.web_app.page.chosen'], 'operations': [], 'via': ['当時のCJS固定撮影ID・要素参照']}}
L340 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.frontend.src.web_app.page.unused"] → ['packages.fr....page.unused'] == ['packages.fr....page.unused']
L341 "UI-001" not in rows[cjs]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['tests/e2e/flows/fixture.cjs'], 'operations': [], 'via': ['当時のCJS固定撮影ID', '当時のテスト静的依存']}}
L342 "当時のCJS固定撮影ID" in rows[cjs]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID' in ['当時のCJS固定撮影ID', '当時のテスト静的依存']
L501 linked["QA-001"] == {"packages.model.src.shared.actual"} → {'packages.mo...hared.actual'} == {'packages.mo...hared.actual'}
L502 linked["QA-002"] == {"packages.tools.first.selected", "packages.tools.first.finish"} → {'packages.to...rst.selected'} == {'packages.to...rst.selected'}
L503 linked["QA-003"] == {"tests.runner.real", "tests.runner.internal"} → {'tests.runne....runner.real'} == {'tests.runne....runner.real'}
L504 "当時のソース原本SHA照合" in result["links"]["QA-003"]["via"] → '当時のソース原本SHA照合' in ['当時のソース原本SHA照合', '当時のテスト静的依存']
L505 linked["QA-004"] == {
        "packages.tools.inline.selected",
        "tests.direct_module.selected",
        "tests.direct_path.selected",
    } → {'packages.to...ath.selected'} == {'packages.to...ath.selected'}
L510 linked["QA-005"] == {
        "packages.frontend.src.web_app.panel.selected",
        "tests.e2e.snapshot.selected",
        "tests.e2e.snapshot_fallback.selected",
    } → {'packages.fr...ack.selected'} == {'packages.fr...ack.selected'}
L515 linked["QA-006"] == {"packages.tools.visitor.Calls.visit_Call"} → {'packages.to...s.visit_Call'} == {'packages.to...s.visit_Call'}
L516 {
        "packages.model.src.shared.unreferenced",
        "packages.tools.first.ambiguous_a",
        "packages.tools.first.ambiguous_b",
        "packages.tools.second.selected",
        "tests.lookalike.unrelated",
        "packages.tools.inline.unused",
        "tests.direct_module.unused",
        "tests.direct_path.unused",
        "tests.other_name.selected",
        "packages.frontend.src.web_app.panel.other",
        "tests.e2e.snapshot.unused",
        "tests.e2e.unrelated.selected",
        "packages.tools.visitor.Calls.unrelated",
        "packages.tools.visitor.Other.visit_Call",
    } <= set(result["untraced"]) → {'packages.frontend.src.web_app.panel.other', 'packages.model.src.shared.unreferenced', 'packages.tools.first.ambiguous_a', 'packages.tools.first.ambiguous_b', 'packages.tools.inline.unused', 'packages.tools.second.selected', ...} <= {'packages.frontend.src.web_app.panel.other', 'packages.model.src.shared.unreferenced', 'packages.tools.first.ambiguous_a', 'packages.tools.first.ambiguous_b', 'packa
L536 result["changes"]["tests.test_registered.test_import"] == "変更" → '\u5909\u66f4' == '\u5909\u66f4'
L537 result["links"]["QA-001"]["symbols"] == ["tests.test_registered.test_import"] → ['tests.test_....test_import'] == ['tests.test_....test_import']
L551 "QA-005" not in result["links"] → 'QA-005' not in {}
L552 set(result["untraced"]) == {
        "packages.frontend.src.web_app.panel.selected",
        "packages.frontend.src.web_app.panel.other",
    } → {'packages.fr...nel.selected'} == {'packages.fr...nel.selected'}
L612 set(result["links"]) == {"QA-007", "QA-008"} → {'QA-007', 'QA-008'} == {'QA-007', 'QA-008'}
L613 all(row["symbols"] == ["packages.model.src.pair.Grid.append"] for row in result["links"].values()) → True
L614 result["untraced"] == ["packages.model.src.pair.Grid.unused"] → ['packages.mo....Grid.unused'] == ['packages.mo....Grid.unused']
L617 integration_reasons(pair_changed, pair_start, {}) == {
        "status": "Gitに明記なし（件名のみ）",
        "entries": [],
    } → {'status': 'G...'entries': []} == {'status': 'G...'entries': []}
L146 old != original[producer] → 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n' != 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name
L178 found["changes"] == {symbol: "変更"} and found["untraced"] == [] and not found["unparsed"] → ({'tests.e2e.s..._actor': '変更'} == {'tests.e2e.s..._actor': '変更'}
L179 found["operations"] == {} → {} == {}
L180 set(found["links"]) == {"QA-176", "QA-232"} → {'QA-176', 'QA-232'} == {'QA-176', 'QA-232'}
L182 found["links"][cid] == {
            "test": ["tests/test_scope.py::" + catalog["QA"]["conditions"][cid]],
            "symbols": [symbol],
            "via": ["当時の合成actor供給・固定再送検査"],
            "operations": [],
        } → {'test': ['te...or供給・固定再送検査']} == {'test': ['te...erations': []}
L182 found["links"][cid] == {
            "test": ["tests/test_scope.py::" + catalog["QA"]["conditions"][cid]],
            "symbols": [symbol],
            "via": ["当時の合成actor供給・固定再送検査"],
            "operations": [],
        } → {'test': ['te...or供給・固定再送検査']} == {'test': ['te...erations': []}
L266 expected in candidate → '"fumitsugi.test.actor"' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L266 expected in candidate → 'request.scope["fumitsugi.test.actor"] = account[0]' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L266 expected in candidate → 'app.dependency_overrides[principal] = browser_actor' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L266 expected in candidate → 'app.dependency_overrides[principal] = browser_actor' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L266 expected in candidate → 'api = TestClient(observe(app))' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'elif action in DRAFT_RETRY_ACTIONS:' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'elif action in WRITER_JOURNEY_ACTIONS:' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'from packages.tools.testing.writer_journey99 import query_shape as writer_journey_query' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'query = writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'scope.get("fumitsugi.test.actor")' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'scope.get("fumitsugi.test.actor")' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L266 expected in candidate → 'app.dependency_overrides[principal] = browser_actor' in 'import base64\nimport hashlib\nimport json\nimport os\nimport secrets\nfrom http.cookies import SimpleCookie\nfrom ht...er", "name": "検証利用者", "display_name": "閲覧担当"})\n    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → '("個人下書き再送（QA-176・QA-232）", DRAFT_RETRY_ACTIONS)' in '"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""\n\nimport json\nimport re\nfrom contextvars import ContextVar\nfrom pathlib i...ONS),\n            ),\n        )\n    )\n    rows.extend(source_rows())\n    save(out / "browser-contract.md", rows)\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L261 expected in original[path] → 'actor != "writer"' in '"""個人下書きの確定済み応答消失と再送の実通信を照合する。"""\n\nimport re\nfrom collections import Counter\n\nfrom packages.tools.testing.browse...を受け取った後にブラウザーへの配送だけを中断する。"\n        "再送の要求・応答ハッシュ、別IDの新入力、SQLite物理版・添付スロット・公開版・監査・原本・別執筆者の不変を照合する。実AWSは対象外。",\n    ]\n'
L271 symbol in changed["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
L272 not any(symbol in row["symbols"] for row in changed["links"].values()) → not False
L280 symbol in impact(baseline, latest)["untraced"] → 'tests.e2e.server.browser_actor' in ['tests.e2e.server.browser_actor']
```

# 間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。

検査項目 `tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L96 list(rows) == [initial, introduced, merged, unrelated, formatting, asset, latest] → ['d68deb4f59b...8f45612', ...] == ['d68deb4f59b...8f45612', ...]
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
    ] → [{'sha': 'd46...::test_save'}] == [{'sha': 'd46...::test_save'}]
L111 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.backend.src.helper.unrelated"] → ['packages.ba...er.unrelated'] == ['packages.ba...er.unrelated']
L112 rows[unrelated]["recorded_reason"] == {"status": "Gitに明記なし（件名のみ）", "entries": []} → {'status': 'G...'entries': []} == {'status': 'G...'entries': []}
L113 rows[formatting]["implementation_impact"]["status"] == "定義・資材差分なし" → '\u5b9a\u7fa9...6\u306a\u3057' == '\u5b9a\u7fa9...6\u306a\u3057'
L114 rows[asset]["implementation_impact"]["links"]["QA-001"]["symbols"] == ["tests/data.json"] → ['tests/data.json'] == ['tests/data.json']
L115 rows[latest]["implementation_impact"]["links"]["QA-001"]["symbols"] == [
        "tests.fixture_helper.fixture_value"
    ] → ['tests.fixtu...ixture_value'] == ['tests.fixtu...ixture_value']
L119 "歴史的未追跡の現行版との照合" in report → '歴史的未追跡の現行版との照合' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、t...test_fixture`\n\n変更理由：Gitに明記なし（件名のみ）\n\n実装・資材影響：静的影響候補あり\n- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。\n- 候補条件：QA-001\n\n'
L121 "packages.backend.src.helper.unrelated" in section → 'packages.backend.src.helper.unrelated' in '\n\n`packages.backend.src.helper.unrelated`、`packages/tools/ci/conditions.json`\n\n- 読取可能な全版で既知の固定ID 2 件（現行参照 2 件）。再利用拒否。\n'
L123 inverse["source"] == latest → 'd8e8ce726d4d...37f842ced3829' == 'd8e8ce726d4d...37f842ced3829'
L124 merged in {record["sha"] for record in inverse["conditions"]["PUB-001"]} → '3107472aca787afbb5ca28bd662f564653540efd' in {'3107472aca787afbb5ca28bd662f564653540efd', 'b91887dc10b5f0b39fe6fcaf0c1f39283912ab1e'}
L125 {unrelated, formatting}.isdisjoint(record["sha"] for record in inverse["conditions"]["PUB-001"]) → True
L126 latest in {record["sha"] for record in inverse["conditions"]["QA-001"]} → 'd8e8ce726d4d4a9a9f87033d44837f842ced3829' in {'b91887dc10b5f0b39fe6fcaf0c1f39283912ab1e', 'bedb4f7379ffe860bd1b41440d8716e8a8f45612', 'd8e8ce726d4d4a9a9f87033d44837f842ced3829'}
L184 "当時のソース検査の明示比較" in rows[named]["implementation_impact"]["links"]["UI-001"]["via"] → '当時のソース検査の明示比較' in ['当時のソース検査の明示比較', '当時のテスト静的依存']
L185 "UI-002" not in rows[named]["implementation_impact"]["links"] → 'UI-002' not in {'UI-001': {'test': ['tests/test_browser_ref.py::test_source'], 'symbols': ['packages.frontend.src.web_app.page.visible'], 'operations': [], 'via': ['当時のソース検査の明示比較', '当時のテスト静的依存']}}
L186 "当時のCJS固定撮影ID・要素参照" in rows[captured]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID・要素参照' in ['当時のCJS固定撮影ID・要素参照']
L187 "UI-001" not in rows[captured]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['packages.frontend.src.web_app.page.chosen'], 'operations': [], 'via': ['当時のCJS固定撮影ID・要素参照']}}
L188 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.frontend.src.web_app.page.unused"] → ['packages.fr....page.unused'] == ['packages.fr....page.unused']
L189 "UI-001" not in rows[cjs]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['tests/e2e/flows/fixture.cjs'], 'operations': [], 'via': ['当時のCJS固定撮影ID', '当時のテスト静的依存']}}
L190 "当時のCJS固定撮影ID" in rows[cjs]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID' in ['当時のCJS固定撮影ID', '当時のテスト静的依存']
L349 linked["QA-001"] == {"packages.model.src.shared.actual"} → {'packages.mo...hared.actual'} == {'packages.mo...hared.actual'}
L350 linked["QA-002"] == {"packages.tools.first.selected", "packages.tools.first.finish"} → {'packages.to...rst.selected'} == {'packages.to...rst.selected'}
L351 linked["QA-003"] == {"tests.runner.real", "tests.runner.internal"} → {'tests.runne....runner.real'} == {'tests.runne....runner.real'}
L352 "当時のソース原本SHA照合" in result["links"]["QA-003"]["via"] → '当時のソース原本SHA照合' in ['当時のソース原本SHA照合', '当時のテスト静的依存']
L353 linked["QA-004"] == {
        "packages.tools.inline.selected",
        "tests.direct_module.selected",
        "tests.direct_path.selected",
    } → {'packages.to...ath.selected'} == {'packages.to...ath.selected'}
L358 linked["QA-005"] == {
        "packages.frontend.src.web_app.panel.selected",
        "tests.e2e.snapshot.selected",
        "tests.e2e.snapshot_fallback.selected",
    } → {'packages.fr...ack.selected'} == {'packages.fr...ack.selected'}
L363 linked["QA-006"] == {"packages.tools.visitor.Calls.visit_Call"} → {'packages.to...s.visit_Call'} == {'packages.to...s.visit_Call'}
L364 {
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
L384 result["changes"]["tests.test_registered.test_import"] == "変更" → '\u5909\u66f4' == '\u5909\u66f4'
L385 result["links"]["QA-001"]["symbols"] == ["tests.test_registered.test_import"] → ['tests.test_....test_import'] == ['tests.test_....test_import']
L399 "QA-005" not in result["links"] → 'QA-005' not in {}
L400 set(result["untraced"]) == {
        "packages.frontend.src.web_app.panel.selected",
        "packages.frontend.src.web_app.panel.other",
    } → {'packages.fr...nel.selected'} == {'packages.fr...nel.selected'}
L460 set(result["links"]) == {"QA-007", "QA-008"} → {'QA-007', 'QA-008'} == {'QA-007', 'QA-008'}
L461 all(row["symbols"] == ["packages.model.src.pair.Grid.append"] for row in result["links"].values()) → True
L462 result["untraced"] == ["packages.model.src.pair.Grid.unused"] → ['packages.mo....Grid.unused'] == ['packages.mo....Grid.unused']
L465 integration_reasons(pair_changed, pair_start, {}) == {
        "status": "Gitに明記なし（件名のみ）",
        "entries": [],
    } → {'status': 'G...'entries': []} == {'status': 'G...'entries': []}
```

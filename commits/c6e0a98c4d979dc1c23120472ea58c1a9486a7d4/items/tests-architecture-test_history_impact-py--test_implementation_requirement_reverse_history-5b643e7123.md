# 間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。

検査項目 `tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L96 list(rows) == [initial, introduced, merged, unrelated, formatting, asset, latest] → ['9cf04a01dd5...23b97ec', ...] == ['9cf04a01dd5...23b97ec', ...]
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
    ] → [{'sha': 'eb7...::test_save'}] == [{'sha': 'eb7...::test_save'}]
L111 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.backend.src.helper.unrelated"] → ['packages.ba...er.unrelated'] == ['packages.ba...er.unrelated']
L112 rows[unrelated]["recorded_reason"] == {"status": "Gitに明記なし（件名のみ）", "entries": []} → {'status': 'G...'entries': []} == {'status': 'G...'entries': []}
L113 rows[formatting]["implementation_impact"]["status"] == "定義・資材差分なし" → '\u5b9a\u7fa9...6\u306a\u3057' == '\u5b9a\u7fa9...6\u306a\u3057'
L114 rows[asset]["implementation_impact"]["links"]["QA-001"]["symbols"] == ["tests/data.json"] → ['tests/data.json'] == ['tests/data.json']
L115 rows[latest]["implementation_impact"]["links"]["QA-001"]["symbols"] == [
        "tests.fixture_helper.fixture_value"
    ] → ['tests.fixtu...ixture_value'] == ['tests.fixtu...ixture_value']
L119 inverse["source"] == latest → '88c8747415c1...8e9d9820f3af1' == '88c8747415c1...8e9d9820f3af1'
L120 merged in {record["sha"] for record in inverse["conditions"]["PUB-001"]} → 'eded38852dd99a2105f95e86b7b231c6762e3bf4' in {'5cb787d776a410a5b42fa9c3d602cd45d050a504', 'eded38852dd99a2105f95e86b7b231c6762e3bf4'}
L121 {unrelated, formatting}.isdisjoint(record["sha"] for record in inverse["conditions"]["PUB-001"]) → True
L122 latest in {record["sha"] for record in inverse["conditions"]["QA-001"]} → '88c8747415c18a5e3f1e01772928e9d9820f3af1' in {'2ac533a9fd748c23d2a1e81b0647d774123b97ec', '5cb787d776a410a5b42fa9c3d602cd45d050a504', '88c8747415c18a5e3f1e01772928e9d9820f3af1'}
L179 "当時のソース検査の明示比較" in rows[named]["implementation_impact"]["links"]["UI-001"]["via"] → '当時のソース検査の明示比較' in ['当時のソース検査の明示比較', '当時のテスト静的依存']
L180 "UI-002" not in rows[named]["implementation_impact"]["links"] → 'UI-002' not in {'UI-001': {'test': ['tests/test_browser_ref.py::test_source'], 'symbols': ['packages.frontend.src.web_app.page.visible'], 'operations': [], 'via': ['当時のソース検査の明示比較', '当時のテスト静的依存']}}
L181 "当時のCJS固定撮影ID・要素参照" in rows[captured]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID・要素参照' in ['当時のCJS固定撮影ID・要素参照']
L182 "UI-001" not in rows[captured]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['packages.frontend.src.web_app.page.chosen'], 'operations': [], 'via': ['当時のCJS固定撮影ID・要素参照']}}
L183 rows[unrelated]["implementation_impact"]["untraced"] == ["packages.frontend.src.web_app.page.unused"] → ['packages.fr....page.unused'] == ['packages.fr....page.unused']
L184 "UI-001" not in rows[cjs]["implementation_impact"]["links"] → 'UI-001' not in {'UI-002': {'test': ['tests/test_browser_ref.py::test_browser'], 'symbols': ['tests/e2e/flows/fixture.cjs'], 'operations': [], 'via': ['当時のCJS固定撮影ID', '当時のテスト静的依存']}}
L185 "当時のCJS固定撮影ID" in rows[cjs]["implementation_impact"]["links"]["UI-002"]["via"] → '当時のCJS固定撮影ID' in ['当時のCJS固定撮影ID', '当時のテスト静的依存']
```

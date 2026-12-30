# 全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5106 set(result) == full → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L5107 sum(report["counts"].values()) == len(full) → 356 == 356
L5108 {key for key, row in result.items() if row["classification"] == "independent"} == independent → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L5109 {
        key for key, row in result.items() if row["classification"] == "package_unit"
    } == selected - independent → {'packages/in...aph_floor.py'} == {'packages/in...aph_floor.py'}
L5112 all(result[key]["source_sha256"] == hashlib.sha256(Path(key).read_bytes()).hexdigest() for key in full) → True
L5113 "合格を意味しない" in report["scope"] → '合格を意味しない' in '測定対象の分類。個別証跡を未照合のため合格を意味しない。'
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('architectu...verage.json')] == [('architectu...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('architectu...verage.json')] == [('architectu...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('architectu...verage.json')] == [('architectu...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L5145 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5146 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L5152 actual_pure == set(PURE) → {'editor.py',...mula.py', ...} == {'editor.py',...mula.py', ...}
L5153 result["packages/model/src/spreadsheet_limits.py"]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5154 {e["producer"] for e in result["packages/model/src/spreadsheet_limits.py"]["evidence"]} == {
        "native-coverage",
        "native-pyodide-unit",
    } → {'native-cove...pyodide-unit'} == {'native-cove...pyodide-unit'}
L5158 result["packages/tools/ci/history.py"]["classification"] == "independent" → 'independent' == 'independent'
L5159 result["packages/tools/ci/history_impact.py"]["classification"] == "independent" → 'independent' == 'independent'
L5160 result["packages/tools/ci/guide_traceability.py"]["classification"] == "independent" → 'independent' == 'independent'
L5161 result["packages/tools/testing/http_trace.py"]["classification"] == "independent" → 'independent' == 'independent'
L5162 result["packages/tools/testing/recovery.py"]["classification"] == "independent" → 'independent' == 'independent'
L5163 result["packages/tools/design_docs.py"]["classification"] == "independent" → 'independent' == 'independent'
L5164 result["packages/tools/verify.py"]["classification"] == "independent" → 'independent' == 'independent'
L5165 result["packages/tools/testing/failure_delivery.py"]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L5166 all(row["evidence"] == [] for path, row in result.items() if row["classification"] == "unregistered") → True
L5168 infra["classification"] == "package_unit" and {entry["producer"] for entry in infra["evidence"]} == {
        "acceptance",
        "architecture",
    } → ('package_unit' == 'package_unit'
L5177 bool(report["counts"]["unregistered"]) == any(
        "未登録・全体観測では完了しない" in line for line in scope_rows(rows)
    ) → False == False
L5187 missing["classification"] == "unregistered" and missing["evidence"] == [] → ('unregistered' == 'unregistered'
L5188 any(omitted in line and "未登録・全体観測では完了しない" in line for line in scope_rows(rows)) → True
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/testing/http_trace.py']
期待した例外 ValueError → 網羅率の対象外ファイル: ['packages/backend/src/absent.py']
```

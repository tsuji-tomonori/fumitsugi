# 全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4219 set(result) == full → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L4220 sum(report["counts"].values()) == len(full) → 206 == 206
L4221 {key for key, row in result.items() if row["classification"] == "independent"} == independent → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L4222 {
        key for key, row in result.items() if row["classification"] == "package_unit"
    } == selected - independent → {'packages/in...aph_floor.py'} == {'packages/in...aph_floor.py'}
L4225 all(result[key]["source_sha256"] == hashlib.sha256(Path(key).read_bytes()).hexdigest() for key in full) → True
L4226 "合格を意味しない" in report["scope"] → '合格を意味しない' in '測定対象の分類。個別証跡を未照合のため合格を意味しない。'
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('distributi...verage.json')] == [('distributi...verage.json')]
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('architectu...verage.json')] == [('architectu...verage.json')]
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L4235 result[name]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4236 [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)] → [('replay', '...verage.json')] == [('replay', '...verage.json')]
L4242 actual_pure == set(PURE) → {'native_batc...grid.py', ...} == {'native_batc...grid.py', ...}
L4243 result["packages/model/src/spreadsheet_limits.py"]["classification"] == "dedicated" → 'dedicated' == 'dedicated'
L4244 {e["producer"] for e in result["packages/model/src/spreadsheet_limits.py"]["evidence"]} == {
        "native-coverage",
        "native-pyodide-unit",
    } → {'native-cove...pyodide-unit'} == {'native-cove...pyodide-unit'}
L4248 result["packages/tools/ci/history.py"]["classification"] == "unregistered" → 'unregistered' == 'unregistered'
L4249 result["packages/tools/ci/history.py"]["evidence"] == [] → [] == []
L4250 all(row["evidence"] == [] for path, row in result.items() if row["classification"] == "unregistered") → True
L4252 infra["classification"] == "package_unit" and {entry["producer"] for entry in infra["evidence"]} == {
        "acceptance",
        "architecture",
    } → ('package_unit' == 'package_unit'
L4256 any("未登録・全体観測では完了しない" in line for line in scope_rows(rows)) → True
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/ci/history.py']
期待した例外 ValueError → 網羅率の対象外ファイル: ['packages/backend/src/absent.py']
```

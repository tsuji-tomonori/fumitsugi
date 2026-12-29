# 正式の全体計測は独立単体・専用の未登録を拒否し、全生産元・成果物を必須検証へ接続する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_registered_coverage_scope_is_required`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L10202 current["counts"]["unregistered"] == 0 → 0 == 0
L10204 "未登録・全体観測では完了しない" not in "\n".join(lines) → '未登録・全体観測では完了しない' not in '\n## 単体と専用計.../ 独立ファイル下限 |'
L10210 any(omitted in row and "未登録・全体観測では完了しない" in row for row in diagnostic) → True
期待した例外 ValueError → 独立単体または専用計測に未登録の正本: ['packages/tools/testing/failure_delivery.py']
L10224 observed == [{"require_registered": True}] → [{'require_registered': True}] == [{'require_registered': True}]
L10225 capsys.readouterr().out == "正式計測\n" → '\u6b63\u5f0f\u8a08\u6e2c\n' == '\u6b63\u5f0f\u8a08\u6e2c\n'
L10242 dedicated → {('acceptance', 'build/unit-coverage.json'), ('architecture', 'build/failure-delivery-coverage.json'), ('architecture'...ture', 'build/synthetic-lifecycle-template.json'), ('distribution', 'build/evidence/encoder-tools-coverage.json'), ...}
L10243 all(producer in required for producer, _ in dedicated) → True
L10253 "build/" + artifact.removeprefix("build/evidence/") in produced → ('build/' + 'compatibility-tools-coverage.json') in {'build/approval-graph-compatibility.json', 'build/compatibility-tools-coverage.json', 'build/finite-models.json', 'build/lean-proofs.json', 'build/native-spreadsheet-compatibility.json', 'build/sql-meaning.json', ...}
L10254 artifact.removeprefix("build/evidence/") in inputs → 'compatibility-tools-coverage.json' in {'test-plan.json': 'file', 'tests.xml': 'file', 'mutations.json': 'file', 'condition-results.json': 'file', ...}
L10249 {"distribution-core", "native-browser"} <= owners → {'distribution-core', 'native-browser'} <= {'distribution-core', 'native-browser'}
L10250 any(artifact in artifact_paths(jobs, owner) for owner in owners) → True
L10251 artifact.removeprefix("build/evidence/") in inputs → 'frontend-build-coverage.json' in {'test-plan.json': 'file', 'tests.xml': 'file', 'mutations.json': 'file', 'condition-results.json': 'file', ...}
L10256 artifact in produced → 'build/unit-coverage.json' in {'build/acceptance.json', 'build/coverage.json', 'build/evidence/condition-results.json', 'build/evidence/mutations.json', 'build/evidence/test-plan.json', 'build/evidence/tests.xml', ...}
L10249 {"distribution-core", "native-browser"} <= owners → {'distribution-core', 'native-browser'} <= {'distribution-core', 'native-browser'}
L10250 any(artifact in artifact_paths(jobs, owner) for owner in owners) → True
L10251 artifact.removeprefix("build/evidence/") in inputs → 'encoder-unit-coverage.json' in {'test-plan.json': 'file', 'tests.xml': 'file', 'mutations.json': 'file', 'condition-results.json': 'file', ...}
L10256 artifact in produced → 'build/evidence/native-pyodide-unit.json' in {'build/evidence/native-pyodide-unit.json'}
L10256 artifact in produced → 'build/failure-delivery-coverage.json' in {'build/failure-delivery-coverage.json', 'build/failure-delivery.json', 'build/provenance-coverage-raw.json', 'build/provenance-coverage.json', 'build/synthetic-lifecycle-coverage.json', 'build/synthetic-lifecycle-template.json', ...}
L10256 artifact in produced → 'build/synthetic-lifecycle-coverage.json' in {'build/failure-delivery-coverage.json', 'build/failure-delivery.json', 'build/provenance-coverage-raw.json', 'build/provenance-coverage.json', 'build/synthetic-lifecycle-coverage.json', 'build/synthetic-lifecycle-template.json', ...}
L10256 artifact in produced → 'build/tools-cli-coverage.json' in {'build/approval-graph-compatibility.json', 'build/compatibility-tools-coverage.json', 'build/finite-models.json', 'build/lean-proofs.json', 'build/native-spreadsheet-compatibility.json', 'build/sql-meaning.json', ...}
L10256 artifact in produced → 'build/synthetic-lifecycle-template.json' in {'build/failure-delivery-coverage.json', 'build/failure-delivery.json', 'build/provenance-coverage-raw.json', 'build/provenance-coverage.json', 'build/synthetic-lifecycle-coverage.json', 'build/synthetic-lifecycle-template.json', ...}
L10249 {"distribution-core", "native-browser"} <= owners → {'distribution-core', 'native-browser'} <= {'distribution-core', 'native-browser'}
L10250 any(artifact in artifact_paths(jobs, owner) for owner in owners) → True
L10251 artifact.removeprefix("build/evidence/") in inputs → 'encoder-tools-coverage.json' in {'test-plan.json': 'file', 'tests.xml': 'file', 'mutations.json': 'file', 'condition-results.json': 'file', ...}
L10256 artifact in produced → 'build/provenance-coverage.json' in {'build/failure-delivery-coverage.json', 'build/failure-delivery.json', 'build/provenance-coverage-raw.json', 'build/provenance-coverage.json', 'build/synthetic-lifecycle-coverage.json', 'build/synthetic-lifecycle-template.json', ...}
L10249 {"distribution-core", "native-browser"} <= owners → {'distribution-core', 'native-browser'} <= {'distribution-core', 'native-browser'}
L10250 any(artifact in artifact_paths(jobs, owner) for owner in owners) → True
L10251 artifact.removeprefix("build/evidence/") in inputs → 'lambda-build-coverage.json' in {'test-plan.json': 'file', 'tests.xml': 'file', 'mutations.json': 'file', 'condition-results.json': 'file', ...}
L10256 artifact in produced → 'build/evidence/native-spreadsheet-coverage.json' in {'build/evidence/native-spreadsheet-coverage.json'}
L10257 {"acceptance", "architecture", "replay", "native-coverage", "native-pyodide-unit", "distribution"} <= {
        producer for producer, _ in dedicated
    } → {'acceptance', 'architecture', 'distribution', 'native-coverage', 'native-pyodide-unit', 'replay'} <= {'acceptance', 'architecture', 'distribution', 'native-coverage', 'native-pyodide-unit', 'replay'}
```

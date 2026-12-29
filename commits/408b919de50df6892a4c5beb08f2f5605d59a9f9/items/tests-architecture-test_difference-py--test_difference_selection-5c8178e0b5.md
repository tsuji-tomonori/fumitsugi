# 実装の依存・共有ソースの実呼出・文書を優先し、不明な差分と定期実行で全件を新規測定する。

検査項目 `tests/architecture/test_difference.py::test_difference_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L116 set(parts) == {"impact", "other"} and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'impact', 'other'} == {'impact', 'other'}
L120 ENTRY in parts["impact"] and observed == [ENTRY] → ('tests/architecture/test_api.py' in ['tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_collection...bility_tools_guard.py', 'tests/architecture/test_dashboard_inputs.py', 'tests/architecture/test_editor_limits.py', ...] and ['tests/archi.../test_api.py'] == ['tests/archi.../test_api.py']
L121 set(diff.selection([module])["impacted_suites"]).intersection(diff.SUITE) <= set(
                parts["impact"]
            ) → {'tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_collection...bility_tools_guard.py', 'tests/architecture/test_dashboard_inputs.py', 'tests/architecture/test_editor_limits.py', ...} <= {'tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_collection...bility_tools_guard.py', 'tests/arch
L116 set(parts) == {"impact", "other"} and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'impact', 'other'} == {'impact', 'other'}
L120 ENTRY in parts["impact"] and observed == [ENTRY] → ('tests/architecture/test_api.py' in ['tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_browser_bo...trace.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_compatibility_tools_guard.py', ...] and ['tests/archi.../test_api.py'] == ['tests/archi.../test_api.py']
L121 set(diff.selection([module])["impacted_suites"]).intersection(diff.SUITE) <= set(
                parts["impact"]
            ) → {'tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_browser_bo...trace.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_compatibility_tools_guard.py', ...} <= {'tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_browser_bo...trace.py', 'tests/architecture/test
L116 set(parts) == {"impact", "other"} and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'impact', 'other'} == {'impact', 'other'}
L116 set(parts) == {"impact", "other"} and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'impact', 'other'} == {'impact', 'other'}
L118 set(parts["impact"]) == diff.DOCS → {'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ity_gates.py'} == {'tests/archi...ity_gates.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L126 set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE → ({'tests/archi...ification.py'} == {'tests/archi...ification.py'}
L135 direct == [ENTRY] → ['tests/archi.../test_api.py'] == ['tests/archi.../test_api.py']
L136 {ENTRY, diff.ARCH + "test_obligations.py", diff.ARCH + "test_development.py"} <= set(parts["impact"]) → {'tests/architecture/test_api.py', 'tests/architecture/test_development.py', 'tests/architecture/test_obligations.py'} <= {'tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_collection...tibility_tools_guard.py', 'tests/architecture/test_dashboard_inputs.py', 'tests/architecture/test_design_docs.py', ...}
L137 sorted(parts["impact"] + parts["other"]) == diff.SUITE → ['tests/archi...puts.py', ...] == ['tests/archi...puts.py', ...]
L139 diff.split(combined + [path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L139 diff.split(combined + [path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L139 diff.split(combined + [path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L139 diff.split(combined + [path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L141 diff.split([path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L141 diff.split([path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L141 diff.split([path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L141 diff.split([path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L141 diff.split([path], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L142 diff.split([], rows)[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L143 diff.split([WIKI], {})[0] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L146 diff.prepare(SOURCE | dict(event="schedule"), BASE)["baseline"] is None → None is None
L149 plan["paths"] == [WIKI] and plan["observed"] == [ENTRY] → (['packages/ba.../src/wiki.py'] == ['packages/ba.../src/wiki.py']
期待した例外 ValueError → 検査計画の版、実行、入力、方針が異なります。
期待した例外 ValueError → 検査計画の版、実行、入力、方針が異なります。
期待した例外 ValueError → 検査計画の版、実行、入力、方針が異なります。
期待した例外 ValueError → 検査計画の版、実行、入力、方針が異なります。
期待した例外 ValueError → 検査計画の版、実行、入力、方針が異なります。
期待した例外 ValueError → 検査計画に不足、重複、未登録があります。
期待した例外 ValueError → 検査計画に不足、重複、未登録があります。
期待した例外 ValueError → 検査計画に不足、重複、未登録があります。
期待した例外 ValueError → 検査計画に不足、重複、未登録があります。
期待した例外 ValueError → 独立全件の計画が必要です。
L166 json.loads(Path("build/difference.json").read_text()) == plan → {'attempt': 2...api.py'], ...} == {'source': {'...cture-2', ...}
L168 json.loads(outputs["matrix"]) == {"part": ["impact", "other"]} and outputs["plan"] == diff.digest(plan) → ({'part': ['impact', 'other']} == {'part': ['impact', 'other']}
L169 outputs["parts_path"] == "architecture-parts" → 'architecture-parts' == 'architecture-parts'
L174 json.loads(outputs["matrix"]) == {"part": ["full"]} → {'part': ['full']} == {'part': ['full']}
L175 outputs["parts_path"] == "architecture-parts/architecture-2-full" → 'architecture...ecture-2-full' == 'architecture...ecture-2-full'
```

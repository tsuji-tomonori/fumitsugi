# 差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_quint_shard_plan`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1247 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...dule.py', ...] == ['tests/archi...dule.py', ...]
L1248 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_compatibil...st_dashboard_inputs.py', 'tests/architecture/test_editor_limits.py', 'tests/architecture/test_expanded_unit88.py', ...]
L1247 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...dule.py', ...] == ['tests/archi...dule.py', ...]
L1248 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_compatibil...st_dashboard_inputs.py', 'tests/architecture/test_editor_limits.py', 'tests/architecture/test_expanded_unit88.py', ...]
L1247 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...dule.py', ...] == ['tests/archi...dule.py', ...]
L1248 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_boot_unit.py', 'tests/architecture/test_browser_py...nputs.py', 'tests/architecture/test_compatibility_tools_guard.py', 'tests/architecture/test_conflict_schedule.py', ...]
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → モデル検査が完走していません。tests/formal/document_authorization.qnt
L1259 passing_tests(
        "  ok interruptionTest passed 1 test(s)\n  failed fakeTest passed 1 test(s)\n  ok zeroTest passed 0 test(s)"
    ) == ["interruptionTest"] → ['interruptionTest'] == ['interruptionTest']
L1268 (
        set(seen["verified"]) == FORMAL.keys() and set(seen["unregistered"]) == INVARIANTS.keys() - FORMAL.keys()
    ) → ({'access', 'a...ulletin', ...} == dict_keys(['d...iew', 'rule'])
期待した例外 ValueError → 保存先と形式検査のSHAが一致しません。
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → 保存先が参照する形式検査の実行が欠落しています。doc: publication.qnt/interruptionTest
L1295 set(implementation_bindings(junit, sha, sha)["tests"]) == set(implementation_nodes()) → {'tests/test_...uptions', ...} == {'tests/test_...uptions', ...}
期待した例外 ValueError → 保存先の実装検査SHAが一致しません。
期待した例外 ValueError → 保存先の実装検査・検査式の実行が欠落しています。
期待した例外 ValueError → 保存先の実装検査・検査式の実行が欠落しています。
期待した例外 ValueError → 保存先の実装検査・検査式の実行が欠落しています。
```

# 差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_quint_shard_plan`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L690 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...docs.py', ...] == ['tests/archi...docs.py', ...]
L691 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_dashboard_...ure/test_editor_limits.py', 'tests/architecture/test_expanded_unit88.py', 'tests/architecture/test_form_retry.py', ...]
L690 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...docs.py', ...] == ['tests/archi...docs.py', ...]
L691 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_dashboard_...ure/test_editor_limits.py', 'tests/architecture/test_expanded_unit88.py', 'tests/architecture/test_form_retry.py', ...]
L690 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...docs.py', ...] == ['tests/archi...docs.py', ...]
L691 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect...re/test_dashboard_inputs.py', 'tests/architecture/test_dependencies.py', 'tests/architecture/test_design_docs.py', ...]
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → モデル検査が完走していません。tests/formal/decision_race.qnt
```

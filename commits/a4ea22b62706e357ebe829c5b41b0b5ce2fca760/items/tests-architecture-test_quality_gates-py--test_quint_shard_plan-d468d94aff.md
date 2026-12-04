# 差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_quint_shard_plan`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L333 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...ture.py', ...] == ['tests/archi...ture.py', ...]
L334 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_http_evidence.py', 'tests/e2e/portal.cjs', 'tests/test_api.py', 'tests/test_controls.py', 'tests/test_governance.py', ...]
L333 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...ture.py', ...] == ['tests/archi...ture.py', ...]
L334 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_http_evidence.py', 'tests/e2e/portal.cjs', 'tests/test_api.py', 'tests/test_controls.py', 'tests/test_governance.py', ...]
L333 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...ture.py', ...] == ['tests/archi...ture.py', ...]
L334 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_dependencies.py', 'tests/architecture/test_design_docs.py'...re/test_distribution.py', 'tests/architecture/test_http_evidence.py', 'tests/architecture/test_infrastructure.py', ...]
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → モデル検査が完走していません。tests/formal/publication.qnt
```

# 差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_quint_shard_plan`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L609 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...tion.py', ...] == ['tests/archi...tion.py', ...]
L610 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_http_evide.../test_markdown_intake.py', 'tests/architecture/test_review_inputs.py', 'tests/architecture/test_search_inputs.py', ...]
L609 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...tion.py', ...] == ['tests/archi...tion.py', ...]
L610 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_collection_inputs.py', 'tests/architecture/test_http_evide.../test_markdown_intake.py', 'tests/architecture/test_review_inputs.py', 'tests/architecture/test_search_inputs.py', ...]
L609 plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES) → (['tests/archi...tion.py', ...] == ['tests/archi...tion.py', ...]
L610 "tests/test_api.py" in plan["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect...ecture/test_dependencies.py', 'tests/architecture/test_design_docs.py', 'tests/architecture/test_distribution.py', ...]
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → 必須のモデル検査に欠落または重複があります。
期待した例外 ValueError → モデル検査が完走していません。tests/formal/decision_race.qnt
```

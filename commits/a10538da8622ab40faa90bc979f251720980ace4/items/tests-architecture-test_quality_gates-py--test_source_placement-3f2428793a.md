# 未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。

検査項目 `tests/architecture/test_quality_gates.py::test_source_placement`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L123 Path(local) in input_files("test_*.py") and Path("conftest.py") in input_files() → (PosixPath('packages/frontend/tests/test_reader_state.py') in [PosixPath('packages/database/tests/test_objects.py'), PosixPath('packages/frontend/tests/test_articles.py'), PosixPat...tate.py'), PosixPath('tests/architecture/layout/test_boundaries.py'), PosixPath('tests/architecture/test_api.py'), ...] and PosixPath('conftest.py') in [PosixPath('conftest.py'), PosixPath('packages/database/tests/tes
L124 in_tests(local) and in_tests("tests/test_storage.py") → (True and True)
L125 not in_tests("packages/frontend/src/tests/test_fake.py") → not False
L126 not in_tests("packages/unregistered/tests/test_misplaced.py") → not False
L127 not in_tests("packages/backend/tests") → not False
L128 local not in coverage_inventory(False) → 'packages/frontend/tests/test_reader_state.py' not in {'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', ...}
L129 not production({local: "pass"}) → not {}
期待した例外 ValueError → 単体試験の配置または担当が異なります。packages/frontend/tests/test_reader_state.py
期待した例外 ValueError → パッケージ配置: packages/frontend/tests/unknown.py
期待した例外 ValueError → パッケージ配置: packages/frontend/tests/marker.json
期待した例外 ValueError → 単体試験の配置または担当が異なります。packages/backend/src/test_misplaced.py
期待した例外 ValueError → 検査担当の未登録パッケージ: ['unknown']
期待した例外 ValueError → パッケージ配置: packages/unknown/src/start.py
期待した例外 ValueError → パッケージ配置: packages/backend/other/api.py
```

# 互換性床は保存段階の型・派生版証跡・新しい表計算正本と内部依存を実配布資材で特定し、欠落や動的依存で登録できない。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_dependency_closure`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L483 required <= source_paths → {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_activation.p...kages/backend/src/native_evidence.py', 'p
L489 original == reader_contract(ROOT) → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L494 reader_contract(tmp_path) != original → '6baf3fcaf5226d4c08e02a6bb80b434fd4ce4afea86a8f007ba9cf2ae1df9d2f' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_evidence.py'
L494 reader_contract(tmp_path) != original → 'd0180b942527e646d8c38425e9fd756a507ea042cb6e24432b21797c80e7b3f2' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/approval_graph.py'
L494 reader_contract(tmp_path) != original → '0e8df764b17e3e05a9597dfc0543734fe03a6526c8717a8e4e0e0a7af4303b2e' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/spreadsheet.py'
L494 reader_contract(tmp_path) != original → 'f1ae1d7b53140cdf7594ba0945aa40fde8af19af98a1c7f2cdbd1fbb1f538892' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/schemas.py'
L494 reader_contract(tmp_path) != original → 'c72e3f426d940a82e49d3e050df1dc1f0ae4ba39c76852c7c43b857bfec8507e' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_review.py'
L494 reader_contract(tmp_path) != original → 'd0050192d8d6ddf37ace864bf6ced1017bf85d57ffafeb03a29c2713fca89889' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.errors
L499 reader_contract(tmp_path) == original → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L510 after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path)) → ('ba203dcabd91ccf65f9c052868c78b3063c5dbe87a3fa945a3b62326976b4dc3' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17' and {'packages/model/src/new_read_layout.py', 'packages/model/src/new_read_types.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_activation.p...kages/backend/src/native_evidence.py', 'packages/bac
L515 reader_contract(tmp_path) != after → 'd5fa3821ca589c59c62728449eab78a100377ed45b75efefa12f6bba85c3c0ab' != 'ba203dcabd91ccf65f9c052868c78b3063c5dbe87a3fa945a3b62326976b4dc3'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.new_read_types
L520 reader_contract(tmp_path) == after → 'ba203dcabd91...62326976b4dc3' == 'ba203dcabd91...62326976b4dc3'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.missing_reader
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
L537 {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path)) → {'packages/model/src/read_schema/__init__.py', 'packages/model/src/read_schema/definition.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_activation.p...kages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', ...}
L543 reader_contract(tmp_path) != old → '1864ba40c538c72a08d16c2eb2cdb891044b0c1985ce77aa64758a97ce7749bb' != '0f9db74e0de6a70ab3a20b8e826d96d738dc60c2fd8cf9aeddabcb8e2f59bae5'
L545 reader_contract(tmp_path) == original → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L548 reader_contract(tmp_path) == original → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
```

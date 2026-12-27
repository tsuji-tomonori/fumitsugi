# 互換性床は保存段階の型・派生版証跡・新しい表計算正本と内部依存を実配布資材で特定し、欠落や動的依存で登録できない。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_dependency_closure`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L329 required <= source_paths → {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', '
L335 original == reader_contract(ROOT) → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
L340 reader_contract(tmp_path) != original → 'bf3c936e17a6c7db05fe0c5368178ceb7d8a1906241e5ac9305bdad74f281e27' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.native_review
L340 reader_contract(tmp_path) != original → 'bc85fe8114988fdc57d7ff9e39321c2576af143537ed0be7397eea9824fd0102' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/approval_graph.py'
L340 reader_contract(tmp_path) != original → '0d12f32e04530f71022c3661c681f6422667329faffcb6244665d58c229d63b8' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.errors
L340 reader_contract(tmp_path) != original → '8d9b51c8f8a0c75ecd8e593085e56960eb978ac524fc6a00d57ed10c11f319e4' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.spreadsheet
L340 reader_contract(tmp_path) != original → 'ec4a7e2a414e904ce36e0cb3dbc8b1ff18159c2700829706751d6e9f7ce96c60' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_evidence.py'
L340 reader_contract(tmp_path) != original → 'e19a67eb8cf02501acc4577b93a51aac45180e60446082203d107f7aa105fa18' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/schemas.py'
L345 reader_contract(tmp_path) == original → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
L356 after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path)) → ('f415d16e0fe4376c83f9ad1bad52cc24f8cbec3379b6f6a7d398492746fb1413' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f' and {'packages/model/src/new_read_layout.py', 'packages/model/src/new_read_types.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/ba
L361 reader_contract(tmp_path) != after → '87f8c7dff678f2d9ad47c711a4e9a96d2637b557657fb9fea25fd3663aeab9be' != 'f415d16e0fe4376c83f9ad1bad52cc24f8cbec3379b6f6a7d398492746fb1413'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.new_read_types
L366 reader_contract(tmp_path) == after → 'f415d16e0fe4...8492746fb1413' == 'f415d16e0fe4...8492746fb1413'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.missing_reader
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
L383 {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path)) → {'packages/model/src/read_schema/__init__.py', 'packages/model/src/read_schema/definition.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py', ...}
L389 reader_contract(tmp_path) != old → 'a71c9250de0747fb8ee8d5a1ec04630ae9bf1ae3688523187e2a1960002095f0' != '25d735a4f522c4f1002ba77b6c9377b0079620b19b5ea7d24d811b856c590754'
L391 reader_contract(tmp_path) == original → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
L394 reader_contract(tmp_path) == original → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
```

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
L335 original == reader_contract(ROOT) → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
L340 reader_contract(tmp_path) != original → '9d51266bdee0442a95fc87138e75f82c0246ee9613b5bfaf59ae72f9bcf4cc25' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.spreadsheet
L340 reader_contract(tmp_path) != original → '06b2755e07ba96827f2d62776433b9035952d2a8c09ef92cdfb6eeee77a5086f' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_evidence.py'
L340 reader_contract(tmp_path) != original → 'a08cff74eb15f7411d903e8c1f099da066a5abc93bb377ebdbaea48383e0000e' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_review.py'
L340 reader_contract(tmp_path) != original → 'f795843b80e6e06f087c2285c6ceaffc1c391ee04579639fdc6c09dd178a3a0d' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.errors
L340 reader_contract(tmp_path) != original → '38bbffb0714d2ec92f4f2ae93c61ec7252da7cf38751858e7e57defeb9b37580' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/approval_graph.py'
L340 reader_contract(tmp_path) != original → '75f8be3cfd3e4ddc6dda5c2d7d73eab77ba1b85cc7359cd5aff8976bfb65bdac' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/schemas.py'
L345 reader_contract(tmp_path) == original → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
L356 after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path)) → ('1428147ed8f485a8465c79c94b6da3f4c3addd58a9ad4938cd62b7fee7031fef' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3' and {'packages/model/src/new_read_layout.py', 'packages/model/src/new_read_types.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/ba
L361 reader_contract(tmp_path) != after → '7e5c3a45c1ec4a0b78aabe5bd38eea824886b27e31e88583f650aa3e04de76a9' != '1428147ed8f485a8465c79c94b6da3f4c3addd58a9ad4938cd62b7fee7031fef'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.new_read_types
L366 reader_contract(tmp_path) == after → '1428147ed8f4...2b7fee7031fef' == '1428147ed8f4...2b7fee7031fef'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.missing_reader
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
L383 {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path)) → {'packages/model/src/read_schema/__init__.py', 'packages/model/src/read_schema/definition.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py', ...}
L389 reader_contract(tmp_path) != old → 'e1ba9ce91e15bd624eeefaa5df5b8d804bcb22f09fae1c17e48760c21409f6b8' != '1d25f1e3af6bf20ae84f1e0d7ae68bbfcb694bcbcb4aaadcc3744b58e493afb0'
L391 reader_contract(tmp_path) == original → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
L394 reader_contract(tmp_path) == original → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
```

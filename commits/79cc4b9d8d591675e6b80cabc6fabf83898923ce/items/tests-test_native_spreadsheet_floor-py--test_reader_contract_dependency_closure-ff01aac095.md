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
L335 original == reader_contract(ROOT) → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
L340 reader_contract(tmp_path) != original → 'c9d544e4f7c3954bb16a4a6d918fd56d10ac4307105194fe1386b53b07809fc9' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_evidence.py'
L340 reader_contract(tmp_path) != original → '1671785dbea1cc3a64a89fe26262dec56154ffb290df27783f5febec2d1f1309' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.schemas
L340 reader_contract(tmp_path) != original → '54c032c1c75153ac9379391148c7df26d90bf23970718a0d36f02dd597eb5acd' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.errors
L340 reader_contract(tmp_path) != original → 'f0cca854e20f68122c2976e442076f6d6a895912ebab4b5dc7f83e2dbb9cdea8' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_review.py'
L340 reader_contract(tmp_path) != original → '5fec99cf86af165a98c2b176882a0ed183feb12fbf383cfed2ae9874fc8db450' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/spreadsheet.py'
L340 reader_contract(tmp_path) != original → '68b82afc849a25204258b6047b7d041a1d488149e9b4a821da67adbd34c0b36d' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/approval_graph.py'
L345 reader_contract(tmp_path) == original → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
L356 after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path)) → ('f9317113bf42536e019c900438a27ab793439ac8d4c288c500ec4d03fe3a1df9' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b' and {'packages/model/src/new_read_layout.py', 'packages/model/src/new_read_types.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/ba
L361 reader_contract(tmp_path) != after → '6d7d22c42db2ab0faf5b53cbc58622e2837cbc7c3a7be22c693dd63c55ae3fdc' != 'f9317113bf42536e019c900438a27ab793439ac8d4c288c500ec4d03fe3a1df9'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.new_read_types
L366 reader_contract(tmp_path) == after → 'f9317113bf42...c4d03fe3a1df9' == 'f9317113bf42...c4d03fe3a1df9'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.missing_reader
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
L383 {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path)) → {'packages/model/src/read_schema/__init__.py', 'packages/model/src/read_schema/definition.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py', ...}
L389 reader_contract(tmp_path) != old → '33d62b7e57fe827a1bfb30494a303f2906f94ced453ebedf2627fb205c74f453' != '10941ee781a6fb3d66861f29f044a6f3cb1b56ba5d24726ce2bab6be64d2cdea'
L391 reader_contract(tmp_path) == original → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
L394 reader_contract(tmp_path) == original → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
```

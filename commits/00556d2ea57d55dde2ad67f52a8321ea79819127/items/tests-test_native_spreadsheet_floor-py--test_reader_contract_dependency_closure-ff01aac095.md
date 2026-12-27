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
L335 original == reader_contract(ROOT) → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
L340 reader_contract(tmp_path) != original → 'cc4ff5dc04c8e1b35499054ae5440bbde7810cb9b66656401b417c4b27be7d9c' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_evidence.py'
L340 reader_contract(tmp_path) != original → '5d3b78084828101af2c7c2af4eb55614936b6739f49dab5f69eea824d090db3d' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/spreadsheet.py'
L340 reader_contract(tmp_path) != original → 'caa23c7ddec052ce0eae8dec9d3e53a69210856d392bfbaed08effc2395b69e4' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/native_review.py'
L340 reader_contract(tmp_path) != original → '744e607f6d6831f95b4c923d35efcbd17788e4890db343aa4bac7acd4a356e6f' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.errors
L340 reader_contract(tmp_path) != original → '173bb171b1568a2d991358d3deba8b9b1dff35b4f995838cd7bd4d92ebbfe1bb' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.backend.src.schemas
L340 reader_contract(tmp_path) != original → 'ed4eb46f5657a5509c75ade4e131a1e8c4462f3a8b729ab159a190d55b924fa0' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_dependenc0/packages/backend/src/approval_graph.py'
L345 reader_contract(tmp_path) == original → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
L356 after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path)) → ('bb55f798f01dc852f0c6308f2ece738f6a518a722f353ee3d8458d1708fd783a' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f' and {'packages/model/src/new_read_layout.py', 'packages/model/src/new_read_types.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/ba
L361 reader_contract(tmp_path) != after → 'c7725454feec158795491f92fd6bb27931ccfab9dd9236900003175dde0354e4' != 'bb55f798f01dc852f0c6308f2ece738f6a518a722f353ee3d8458d1708fd783a'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.new_read_types
L366 reader_contract(tmp_path) == after → 'bb55f798f01d...58d1708fd783a' == 'bb55f798f01d...58d1708fd783a'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.missing_reader
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
期待した例外 ValueError → 互換性床の動的読取り依存は登録できません。
L383 {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path)) → {'packages/model/src/read_schema/__init__.py', 'packages/model/src/read_schema/definition.py'} <= {'packages/backend/src/approval_graph.py', 'packages/backend/src/errors.py', 'packages/backend/src/native_evidence.py', 'packages/backend/src/native_review.py', 'packages/backend/src/schemas.py', 'packages/backend/src/spreadsheet.py', ...}
L389 reader_contract(tmp_path) != old → 'bf9a9ff14a5f981a1b7c09360e03f76764d96e8d9bbd488ddc657169d31a9c79' != '51ce8127736d151b71a838cfbc69630fecf1ac135b77036d8ad9e8a74abeb426'
L391 reader_contract(tmp_path) == original → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
L394 reader_contract(tmp_path) == original → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
```

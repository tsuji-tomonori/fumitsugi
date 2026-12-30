# 並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_cedar_policy_unit_registration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L10197 registered <= selected <= coverage_gate.coverage_inventory(True) → {'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', ...} <= {'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'pack
L10199 "tests/architecture/test_expanded_unit88.py" in settings["tests"] → 'tests/architecture/test_expanded_unit88.py' in ['tests/test_office_evidence.py', 'tests/test_office_capacity.py', 'tests/test_office_merge.py', 'tests/test_office_form.py', 'tests/test_office_editing.py', 'tests/test_office_sources.py', ...]
L10200 not registered & set(coverage_gate.branchless_unit_files()) → not ({'packages/tools/testing/graph_policy96.py', 'packages/tools/testing/native_policy96.py'} & {'packages/agent/src/candidates.py', 'packages/backend/src/apis/announcements.py', 'packages/backend/src/apis/organiza...kend/src/apis/publication.py', 'packages/backend/src/apis/regulations.py', 'packages/backend/src/apis/reports.py', ...})
L10209 row["classification"] == "independent" → 'independent' == 'independent'
L10210 row["source_sha256"] == hashlib.sha256(Path(name).read_bytes()).hexdigest() → '60294c79909c...7f4c77eea6108' == '60294c79909c...7f4c77eea6108'
L10211 row["evidence"] == [
            {"producer": "acceptance", "artifact": "build/unit-coverage.json", "reason": "独立ファイル下限"}
        ] → [{'producer':...: '独立ファイル下限'}] == [{'producer':...: '独立ファイル下限'}]
L10209 row["classification"] == "independent" → 'independent' == 'independent'
L10210 row["source_sha256"] == hashlib.sha256(Path(name).read_bytes()).hexdigest() → '099adf5587f9...9963bbf047ec0' == '099adf5587f9...9963bbf047ec0'
L10211 row["evidence"] == [
            {"producer": "acceptance", "artifact": "build/unit-coverage.json", "reason": "独立ファイル下限"}
        ] → [{'producer':...: '独立ファイル下限'}] == [{'producer':...: '独立ファイル下限'}]
L10222 changed["counts"]["independent"] == report["counts"]["independent"] - 2 → 292 == (294 - 2)
L10223 changed["counts"]["unregistered"] == report["counts"]["unregistered"] + 2 → 2 == (0 + 2)
L10225 changed["files"][name]["classification"] == "unregistered" → 'unregistered' == 'unregistered'
L10226 not changed["files"][name]["evidence"] → not []
L10225 changed["files"][name]["classification"] == "unregistered" → 'unregistered' == 'unregistered'
L10226 not changed["files"][name]["evidence"] → not []
```

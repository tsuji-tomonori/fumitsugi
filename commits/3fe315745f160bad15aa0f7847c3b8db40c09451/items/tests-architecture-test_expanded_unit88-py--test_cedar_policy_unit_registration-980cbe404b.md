# 並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_cedar_policy_unit_registration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L10123 registered <= selected <= coverage_gate.coverage_inventory(True) → {'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', ...} <= {'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'pack
L10125 "tests/architecture/test_expanded_unit88.py" in settings["tests"] → 'tests/architecture/test_expanded_unit88.py' in ['tests/architecture/test_infrastructure.py::test_infra_in_process', 'tests/architecture/test_infrastructure.py::test_...nt_record', 'tests/test_recovery.py::test_recovery_copy_retry', 'tests/test_publication.py::test_grounded_review', ...]
L10126 not registered & set(coverage_gate.branchless_unit_files()) → not ({'packages/tools/testing/graph_policy96.py', 'packages/tools/testing/native_policy96.py'} & {'packages/agent/src/candidates.py', 'packages/backend/src/apis/announcements.py', 'packages/backend/src/apis/organiza...kend/src/apis/publication.py', 'packages/backend/src/apis/regulations.py', 'packages/backend/src/apis/reports.py', ...})
L10135 row["classification"] == "independent" → 'independent' == 'independent'
L10136 row["source_sha256"] == hashlib.sha256(Path(name).read_bytes()).hexdigest() → '099adf5587f9...9963bbf047ec0' == '099adf5587f9...9963bbf047ec0'
L10137 row["evidence"] == [
            {"producer": "acceptance", "artifact": "build/unit-coverage.json", "reason": "独立ファイル下限"}
        ] → [{'producer':...: '独立ファイル下限'}] == [{'producer':...: '独立ファイル下限'}]
L10135 row["classification"] == "independent" → 'independent' == 'independent'
L10136 row["source_sha256"] == hashlib.sha256(Path(name).read_bytes()).hexdigest() → '60294c79909c...7f4c77eea6108' == '60294c79909c...7f4c77eea6108'
L10137 row["evidence"] == [
            {"producer": "acceptance", "artifact": "build/unit-coverage.json", "reason": "独立ファイル下限"}
        ] → [{'producer':...: '独立ファイル下限'}] == [{'producer':...: '独立ファイル下限'}]
L10148 changed["counts"]["independent"] == report["counts"]["independent"] - 2 → 200 == (202 - 2)
L10149 changed["counts"]["unregistered"] == report["counts"]["unregistered"] + 2 → 2 == (0 + 2)
L10151 changed["files"][name]["classification"] == "unregistered" → 'unregistered' == 'unregistered'
L10152 not changed["files"][name]["evidence"] → not []
L10151 changed["files"][name]["classification"] == "unregistered" → 'unregistered' == 'unregistered'
L10152 not changed["files"][name]["evidence"] → not []
```

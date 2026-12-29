# 通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。

検査項目 `tests/architecture/test_quality_gates.py::test_evidence_write_permissions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1245 writers == [("check.yml", "publish"), ("recover-evidence.yml", "recover")] → [('check.yml'...', 'recover')] == [('check.yml'...', 'recover')]
L1247 set(recovery.get("on", recovery.get(True))) == {"workflow_dispatch"} → {'workflow_dispatch'} == {'workflow_dispatch'}
L1248 recovery["jobs"]["recover"]["environment"] == "main" → 'main' == 'main'
L1249 recovery["jobs"]["recover"]["needs"] == "validate" → 'validate' == 'validate'
L1250 "refs/heads/main" in recovery["jobs"]["validate"]["if"] → 'refs/heads/main' in "github.repository == 'tsuji-tomonori/fumitsugi' && github.ref == 'refs/heads/main'"
L1252 check["jobs"]["publish"]["if"] == "github.event_name == 'push' && github.ref == 'refs/heads/main'" → "github.event...s/heads/main'" == "github.event...s/heads/main'"
```

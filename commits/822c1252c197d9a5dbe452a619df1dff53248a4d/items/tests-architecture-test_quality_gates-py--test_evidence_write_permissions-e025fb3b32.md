# 通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。

検査項目 `tests/architecture/test_quality_gates.py::test_evidence_write_permissions`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L312 writers == [("check.yml", "publish"), ("recover-evidence.yml", "recover")] → [('check.yml'...', 'recover')] == [('check.yml'...', 'recover')]
L314 set(recovery.get("on", recovery.get(True))) == {"workflow_dispatch"} → {'workflow_dispatch'} == {'workflow_dispatch'}
L315 recovery["jobs"]["recover"]["environment"] == "main" → 'main' == 'main'
L316 recovery["jobs"]["recover"]["needs"] == "validate" → 'validate' == 'validate'
L317 "refs/heads/main" in recovery["jobs"]["validate"]["if"] → 'refs/heads/main' in "github.repository == 'tsuji-tomonori/fumitsugi' && github.ref == 'refs/heads/main'"
L319 check["jobs"]["publish"]["if"] == "github.event_name == 'push' && github.ref == 'refs/heads/main'" → "github.event...s/heads/main'" == "github.event...s/heads/main'"
```

# 引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡できる。

検査項目 `tests/architecture/test_quality_gates.py::test_policy_provenance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L331 len(TASKS) == 17 and all(Path(path).exists() for _, _, path, _ in TASKS) → (17 == 17 and True)
L333 set(deploy["release"]["needs"]) == {"verify-merge", "verify-main", "deploy"} → {'deploy', 'v...verify-merge'} == {'deploy', 'v...verify-merge'}
L334 "schedule:" in Path(".github/workflows/check.yml").read_text() → 'schedule:' in 'name: Verify\non:\n  schedule:\n    - cron: \'18 17 * * 1\'\n  push:\n    branches: [main]\n  pull_request:\n    type...ER_TEMP/pulls.json" . > "$RUNNER_TEMP/verification/merge.json"\n          bash packages/tools/ci/publish_evidence.sh\n'
L2675 deploy["jobs"]["verify-main"]["timeout-minutes"] == 55 → 55 == 55
L2676 "for attempt in {1..180}; do" in script → 'for attempt in {1..180}; do' in '# Verify includes producer jobs, reports, final verdict and evidence publication.\n# A slow successful main must not ...iting) sleep 15 ;;\n    *) exit 1 ;;\n  esac\ndone\necho "Verify did not succeed within the wait limit." >&2\nexit 1\n'
L2725 (result.returncode == 0) == accepted → (0 == 0) == True
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 3 == 3
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L2725 (result.returncode == 0) == accepted → (0 == 0) == True
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 101 == 101
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L2725 (result.returncode == 0) == accepted → (1 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 180 == 180
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (5 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
L2725 (result.returncode == 0) == accepted → (21 == 0) == False
L2726 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L2727 output.read_text(encoding="utf-8") == ("run_id=42\n" if accepted else "") → '' == ''
```

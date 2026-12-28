# 引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡でき、同じmainの全検査成功を待ち、古い版は配備しない。

検査項目 `tests/architecture/test_quality_gates.py::test_policy_provenance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L331 len(TASKS) == 17 and all(Path(path).exists() for _, _, path, _ in TASKS) → (17 == 17 and True)
L333 set(deploy["release"]["needs"]) == {"verify-merge", "verify-main", "deploy"} → {'deploy', 'v...verify-merge'} == {'deploy', 'v...verify-merge'}
L334 "schedule:" in Path(".github/workflows/check.yml").read_text() → 'schedule:' in 'name: Verify\non:\n  schedule:\n    - cron: \'18 17 * * 1\'\n  push:\n    branches: [main]\n  pull_request:\n    type...ER_TEMP/pulls.json" . > "$RUNNER_TEMP/verification/merge.json"\n          bash packages/tools/ci/publish_evidence.sh\n'
L3544 deploy["jobs"]["verify-main"]["timeout-minutes"] == 150 → 150 == 150
L3545 "for attempt in {1..540}; do" in script → 'for attempt in {1..540}; do' in '# Verify includes producer jobs, reports, final verdict and evidence publication.\n# The 90-minute limit expired afte...iting) sleep 15 ;;\n    *) exit 1 ;;\n  esac\ndone\necho "Verify did not succeed within the wait limit." >&2\nexit 1\n'
L3546 deploy["jobs"]["verify-main"]["permissions"] == {"actions": "read"} → {'actions': 'read'} == {'actions': 'read'}
L3547 set(deploy["jobs"]["deploy"]["needs"]) == {"verify-merge", "verify-main"} → {'verify-main...verify-merge'} == {'verify-main...verify-merge'}
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 3 == 3
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 101 == 101
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 181 == 181
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 361 == 361
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 540 == 540
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=42\n' == 'run_id=42\n'
L3608 (result.returncode == 0) == accepted → (1 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 540 == 540
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3613 "Verify did not succeed within the wait limit." in result.stderr → 'Verify did not succeed within the wait limit.' in 'Verify did not succeed within the wait limit.\n'
L3608 (result.returncode == 0) == accepted → (0 == 0) == True
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 2 == 2
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → 'run_id=43\n' == 'run_id=43\n'
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 2 == 2
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 2 == 2
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (5 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3608 (result.returncode == 0) == accepted → (21 == 0) == False
L3609 int(calls.read_text(encoding="utf-8")) == expected_calls → 1 == 1
L3611 output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "") → '' == ''
L3628 result.returncode == 0 and output.read_text(encoding="utf-8") == expected → (0 == 0 and 'deploy=true\n' == 'deploy=true\n'
L3628 result.returncode == 0 and output.read_text(encoding="utf-8") == expected → (0 == 0 and '' == '')
L3630 "Skipping the older deployment." in result.stdout → 'Skipping the older deployment.' in 'main has advanced to new-main. Skipping the older deployment.\n'
```

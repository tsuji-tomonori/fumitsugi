# マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。

検査項目 `tests/architecture/test_verification.py::test_required_verification_jobs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L29 {"quality", "acceptance", "quint", "lean", "distribution"} <= required → {'acceptance', 'distribution', 'lean', 'quality', 'quint'} <= {'G1', 'G2', 'G3', 'G4', 'G5', 'acceptance', ...}
L31 cache["with"]["path"] == "${{ runner.temp }}/lean.tar.zst" → '${{ runner.t.../lean.tar.zst' == '${{ runner.t.../lean.tar.zst'
L32 "hashFiles('lean-toolchain')" in cache["with"]["key"] → "hashFiles('lean-toolchain')" in "lean-archive-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean-toolchain') }}"
L34 "--retry 3" in setup_lean and "sha256sum --check --strict" in setup_lean → ('--retry 3' in '[[ "$(<lean-toolchain)" == leanprover/lean4:v4.24.0 ]]\narchive="$RUNNER_TEMP/lean.tar.zst"\nif [[ ! -f "$archive" ]]...NER_TEMP"\nexport PATH="$RUNNER_TEMP/lean-4.24.0-linux/bin:$PATH"\ntest -x "$RUNNER_TEMP/lean-4.24.0-linux/bin/lean"\n' and 'sha256sum --check --strict' in '[[ "$(<lean-toolchain)" == leanprover/lean4:v4.24.0 ]]\narchive="$RUNNER_TEMP/lean.tar.zst"\nif [[ ! -f "$
L35 "packages.tools.testing.compare_lean" in verify_lean → 'packages.tools.testing.compare_lean' in ' --python 3.14 python -m packages.tools.testing.compare_lean >> "$GITHUB_STEP_SUMMARY"\nlean -DwarningAsError=true te...ea9873b4db48b815882ae3ebc572ff94d25d92fd28a2335698a84  tests/formal/proofs/Audit.lean\' | sha256sum --check --strict\n'
L36 all(
        f"-DwarningAsError=true tests/formal/proofs/{name}.lean" in verify_lean
        for name in ("Contracts", "SqlSpec")
    ) → True
L57 invalid.returncode != 0 and "extract" not in invalid.stdout → (1 != 0 and 'extract' not in 'download\n/...st: FAILED\n'
L58 ("download" in invalid.stdout) is cold → ('download' in 'download\n/tmp/pytest-of-runner/pytest-0/test_required_verification_job0/lean.tar.zst: FAILED\n') is True
L59 "lean.tar.zst" in invalid.stdout → 'lean.tar.zst' in 'download\n/tmp/pytest-of-runner/pytest-0/test_required_verification_job0/lean.tar.zst: FAILED\n'
L57 invalid.returncode != 0 and "extract" not in invalid.stdout → (1 != 0 and 'extract' not in '/tmp/pytest...st: FAILED\n'
L58 ("download" in invalid.stdout) is cold → ('download' in '/tmp/pytest-of-runner/pytest-0/test_required_verification_job0/lean.tar.zst: FAILED\n') is False
L59 "lean.tar.zst" in invalid.stdout → 'lean.tar.zst' in '/tmp/pytest-of-runner/pytest-0/test_required_verification_job0/lean.tar.zst: FAILED\n'
L62 wrong.returncode != 0 and not wrong.stdout → (1 != 0 and not '')
L64 final["needs"] == ["G1", "G2", "G3", "G4", "G5"] and final["if"] == "always()" → (['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L66 check["run"] == '''jq -e 'length == 5 and all(.[]; .result == "success")' <<< "$RESULTS"''' → 'jq -e \'leng...<< "$RESULTS"' == 'jq -e \'leng...<< "$RESULTS"'
L67 checkout["with"] == {"ref": "${{ env.VERIFIED_COMMIT }}", "persist-credentials": False} → {'ref': '${{ ...tials': False} == {'ref': '${{ ...tials': False}
L68 setup["uses"] == "astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951" → 'astral-sh/se...b7897f3c7e951' == 'astral-sh/se...b7897f3c7e951'
L69 download["with"] == {
        "artifact-ids": "${{ needs.G4.outputs.accepted }}",
        "merge-multiple": True,
        "path": "build",
    } → {'artifact-id...ath': 'build'} == {'artifact-id...ath': 'build'}
L74 verdict["run"].splitlines() == [
        'uv run --locked --group dev python -m packages.tools.ci.acceptance_verdict build > "$RUNNER_TEMP/verdict.json"',
        'cat "$RUNNER_TEMP/verdict.json" >> "$GITHUB_STEP_SUMMARY"',
    ] → ['uv run --lo...TEP_SUMMARY"'] == ['uv run --lo...TEP_SUMMARY"']
L80 "pytest-cov" in project["dependency-groups"]["dev"] → 'pytest-cov' in ['pytest', 'pytest-cov', 'ruff', 'httpx', 'pyyaml', 'mypy', ...]
L83 "coverage" in {dependency["name"] for dependency in pytest_cov["dependencies"]} → 'coverage' in {'coverage', 'pluggy', 'pytest'}
L84 coverage["version"] and coverage["source"]["registry"] → ('7.17.4' and 'https://pypi.org/simple')
```

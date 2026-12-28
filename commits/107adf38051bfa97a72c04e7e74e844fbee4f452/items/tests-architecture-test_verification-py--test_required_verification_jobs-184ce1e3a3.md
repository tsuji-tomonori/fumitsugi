# マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。

検査項目 `tests/architecture/test_verification.py::test_required_verification_jobs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L28 {"quality", "acceptance", "quint", "lean", "distribution"} <= required → {'acceptance', 'distribution', 'lean', 'quality', 'quint'} <= {'G1', 'G2', 'G3', 'G4', 'G5', 'acceptance', ...}
L30 final["needs"] == ["G1", "G2", "G3", "G4", "G5"] and final["if"] == "always()" → (['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L32 check["run"] == '''jq -e 'length == 5 and all(.[]; .result == "success")' <<< "$RESULTS"''' → 'jq -e \'leng...<< "$RESULTS"' == 'jq -e \'leng...<< "$RESULTS"'
L33 checkout["with"] == {"ref": "${{ env.VERIFIED_COMMIT }}", "persist-credentials": False} → {'ref': '${{ ...tials': False} == {'ref': '${{ ...tials': False}
L34 setup["uses"] == "astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951" → 'astral-sh/se...b7897f3c7e951' == 'astral-sh/se...b7897f3c7e951'
L35 download["with"] == {
        "artifact-ids": "${{ needs.G4.outputs.accepted }}",
        "merge-multiple": True,
        "path": "build",
    } → {'artifact-id...ath': 'build'} == {'artifact-id...ath': 'build'}
L40 verdict["run"].splitlines() == [
        'uv run --locked --group dev python -m packages.tools.ci.acceptance_verdict build > "$RUNNER_TEMP/verdict.json"',
        'cat "$RUNNER_TEMP/verdict.json" >> "$GITHUB_STEP_SUMMARY"',
    ] → ['uv run --lo...TEP_SUMMARY"'] == ['uv run --lo...TEP_SUMMARY"']
L46 "pytest-cov" in project["dependency-groups"]["dev"] → 'pytest-cov' in ['pytest', 'pytest-cov', 'ruff', 'httpx', 'pyyaml', 'mypy', ...]
L49 "coverage" in {dependency["name"] for dependency in pytest_cov["dependencies"]} → 'coverage' in {'coverage', 'pluggy', 'pytest'}
L50 coverage["version"] and coverage["source"]["registry"] → ('7.17.4' and 'https://pypi.org/simple')
```

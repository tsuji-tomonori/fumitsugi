# 配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

検査項目 `tests/architecture/test_verification.py::test_evidence_fan_in`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L92 workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}" → '${{ github.e...github.sha }}' == '${{ github.e...github.sha }}'
L96 all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L107 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L108 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L121 all(not jobs[name].get("needs") for name in (*sources[1:-2], "distribution-capture", "native-browser")) → True
L122 jobs["distribution-guides"]["needs"] == ["distribution-capture"] → ['distribution-capture'] == ['distribution-capture']
L123 jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"] → ['distributio...ution-guides'] == ['distributio...ution-guides']
L125 capture_job["timeout-minutes"] == 35 → 35 == 35
L126 jobs["distribution-guides"]["timeout-minutes"] == 25 → 25 == 25
L128 capture_step["timeout-minutes"] == 32 → 32 == 32
L129 capture_job["timeout-minutes"] - capture_step["timeout-minutes"] == 3 → (35 - 32) == 3
L132 (
        capture_job["steps"].index(capture_step)
        < capture_job["steps"].index(seal)
        < capture_job["steps"].index(upload)
    ) → 6 < 8
L138 all("if" not in step and "continue-on-error" not in step for step in (capture_step, seal, upload)) → True
L139 "continue-on-error" not in capture_job → 'continue-on-error' not in {'outputs': {'artifact': '${{ steps.upload.outputs.artifact-id }}', 'digest': '${{ steps.upload.outputs.artifact-diges...ls.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n'}, ...]}
L140 upload["with"]["if-no-files-found"] == "error" → 'error' == 'error'
L141 set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"} → {'distributio...tive-browser'} == {'distributio...tive-browser'}
L142 jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L146 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b..
L147 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdi
L146 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L147 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L146 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L147 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L146 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L147 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L148 jobs["native-pyodide-unit"]["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L149 all(
        jobs[name]["needs"] == ["distribution-capture"] and jobs[name]["timeout-minutes"] == 25 for name in parts
    ) → True
L152 jobs["native-coverage"]["needs"] == ["distribution-core", *parts] → ['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L153 jobs["native-coverage"]["timeout-minutes"] == 10 → 10 == 10
L154 {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"]) → {'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L161 set(jobs["reports"]["needs"]) == set(sources) | set(parts) → {'acceptance'...erage-b', ...} == {'acceptance'...erage-b', ...}
L162 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L163 "G5" in jobs["test"]["needs"] → 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5']
L169 len(downloads) == len(expected_ids) → 11 == 11
L170 {item["artifact-ids"] for item in downloads} == expected_ids → {'${{ needs.a...fact }}', ...} == {'${{ needs.a...fact }}', ...}
L172 impact_download == {
        "artifact-ids": impact_id,
        "path": "${{ runner.temp }}/verified-pr-impact",
        "digest-mismatch": "error",
    } → {'artifact-id...tch': 'error'} == {'artifact-id...tch': 'error'}
L178 references["outputs"]["impact_artifact"] == "${{ steps.impact_upload.outputs.artifact-id }}" → '${{ steps.im...rtifact-id }}' == '${{ steps.im...rtifact-id }}'
L179 references["outputs"]["impact_digest"] == "${{ steps.impact_upload.outputs.artifact-digest }}" → '${{ steps.im...act-digest }}' == '${{ steps.im...act-digest }}'
L180 references["outputs"]["attempt"] == "${{ github.run_attempt }}" → '${{ github.run_attempt }}' == '${{ github.run_attempt }}'
L182 impact_upload["with"] == {
        "name": "pr-impact-${{ github.run_attempt }}",
        "if-no-files-found": "error",
        "path": "build/evidence/pr-impact.json",
    } → {'name': 'pr-...-impact.json'} == {'name': 'pr-...-impact.json'}
L188 impact_readback["env"] == {
        "PR_BASE": "${{ github.event.pull_request.base.sha }}",
        "PRODUCER_ATTEMPT": "${{ needs.references.outputs.attempt }}",
    } → {'PR_BASE': '...s.attempt }}'} == {'PR_BASE': '...s.attempt }}'}
L192 impact_readback["run"].splitlines() == [
        'source="$RUNNER_TEMP/verified-pr-impact/pr-impact.json"',
        'uv run --locked python -m packages.tools.ci.gates impact-readback "$source" --check-attempt "$PRODUCER_ATTEMPT"',
        'cp -- "$source" build/evidence/pr-impact.json',
    ] → ['source="$RU...-impact.json'] == ['source="$RU...-impact.json']
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L207 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L209 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L210 all("run-id" not in item and "repository" not in item for item in downloads) → True
L219 capture_download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L220 "distribution-capture.json" in capture_upload["with"]["path"] → 'distribution-capture.json' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L221 "build/privacy-control.png" in capture_upload["with"]["path"] → 'build/privacy-control.png' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L222 any("core_capture seal ." in step.get("run", "") for step in capture["steps"]) → True
L223 any("core_capture import " in step.get("run", "") for step in core["steps"]) → True
L224 any("core_capture verify " in step.get("run", "") for step in core["steps"]) → True
L234 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L234 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L235 all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    ) → True
L241 "distribution-capture-proof.json" in core_upload["with"]["path"] → 'distribution-capture-proof.json' in 'distribution-core.json\ndistribution-capture-proof.json\nbuild/verified-site\nbuild/frontend.json\ncdk.out/Fumitsugi..../encoder-tools-coverage.json\nbuild/evidence/lambda-build-coverage.json\nbuild/evidence/frontend-build-coverage.json\n'
L242 "build/privacy-control.png" not in core_upload["with"]["path"] → 'build/privacy-control.png' not in 'distributio...erage.json\n'
L247 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L248 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L247 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L248 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L256 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L256 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L256 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L256 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L258 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L258 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L262 any(
        ".venv/bin/python - <<'PY'" in step.get("run", "") and 'manifest("distribution"' in step.get("run", "")
        for step in deploy["jobs"]["deploy"]["steps"]
    ) → True
```

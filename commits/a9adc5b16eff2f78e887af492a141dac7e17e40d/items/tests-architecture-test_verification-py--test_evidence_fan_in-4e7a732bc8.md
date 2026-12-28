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
L120 all(not jobs[name].get("needs") for name in (*sources[1:-2], "distribution-capture", "native-browser")) → True
L121 jobs["distribution-guides"]["needs"] == ["distribution-capture"] → ['distribution-capture'] == ['distribution-capture']
L122 jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"] → ['distributio...ution-guides'] == ['distributio...ution-guides']
L124 capture_job["timeout-minutes"] == 35 → 35 == 35
L125 jobs["distribution-guides"]["timeout-minutes"] == 25 → 25 == 25
L127 capture_step["timeout-minutes"] == 32 → 32 == 32
L128 capture_job["timeout-minutes"] - capture_step["timeout-minutes"] == 3 → (35 - 32) == 3
L131 (
        capture_job["steps"].index(capture_step)
        < capture_job["steps"].index(seal)
        < capture_job["steps"].index(upload)
    ) → 6 < 8
L137 all("if" not in step and "continue-on-error" not in step for step in (capture_step, seal, upload)) → True
L138 "continue-on-error" not in capture_job → 'continue-on-error' not in {'outputs': {'artifact': '${{ steps.upload.outputs.artifact-id }}', 'digest': '${{ steps.upload.outputs.artifact-diges...ls.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n'}, ...]}
L139 upload["with"]["if-no-files-found"] == "error" → 'error' == 'error'
L140 set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"} → {'distributio...tive-browser'} == {'distributio...tive-browser'}
L141 jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L145 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b..
L146 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdi
L145 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L146 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L145 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L146 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L145 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L146 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L147 jobs["native-pyodide-unit"]["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L148 all(
        jobs[name]["needs"] == ["distribution-capture"] and jobs[name]["timeout-minutes"] == 25 for name in parts
    ) → True
L151 jobs["native-coverage"]["needs"] == ["distribution-core", *parts] → ['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L152 jobs["native-coverage"]["timeout-minutes"] == 10 → 10 == 10
L153 {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"]) → {'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L160 set(jobs["reports"]["needs"]) == set(sources) | set(parts) → {'acceptance'...erage-b', ...} == {'acceptance'...erage-b', ...}
L161 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L162 "G5" in jobs["test"]["needs"] → 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5']
L168 len(downloads) == len(expected_ids) → 10 == 10
L169 {item["artifact-ids"] for item in downloads} == expected_ids → {'${{ needs.a...fact }}', ...} == {'${{ needs.a...fact }}', ...}
L171 impact_download == {
        "artifact-ids": impact_id,
        "path": "${{ runner.temp }}/verified-pr-impact",
        "digest-mismatch": "error",
    } → {'artifact-id...tch': 'error'} == {'artifact-id...tch': 'error'}
L177 references["outputs"]["impact_artifact"] == "${{ steps.impact_upload.outputs.artifact-id }}" → '${{ steps.im...rtifact-id }}' == '${{ steps.im...rtifact-id }}'
L178 references["outputs"]["impact_digest"] == "${{ steps.impact_upload.outputs.artifact-digest }}" → '${{ steps.im...act-digest }}' == '${{ steps.im...act-digest }}'
L179 references["outputs"]["attempt"] == "${{ github.run_attempt }}" → '${{ github.run_attempt }}' == '${{ github.run_attempt }}'
L181 impact_upload["with"] == {
        "name": "pr-impact-${{ github.run_attempt }}",
        "if-no-files-found": "error",
        "path": "build/evidence/pr-impact.json",
    } → {'name': 'pr-...-impact.json'} == {'name': 'pr-...-impact.json'}
L187 impact_readback["env"] == {
        "PR_BASE": "${{ github.event.pull_request.base.sha }}",
        "PRODUCER_ATTEMPT": "${{ needs.references.outputs.attempt }}",
    } → {'PR_BASE': '...s.attempt }}'} == {'PR_BASE': '...s.attempt }}'}
L191 impact_readback["run"].splitlines() == [
        'source="$RUNNER_TEMP/verified-pr-impact/pr-impact.json"',
        'uv run --locked python -m packages.tools.ci.gates impact-readback "$source" --check-attempt "$PRODUCER_ATTEMPT"',
        'cp -- "$source" build/evidence/pr-impact.json',
    ] → ['source="$RU...-impact.json'] == ['source="$RU...-impact.json']
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L206 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L208 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L209 all("run-id" not in item and "repository" not in item for item in downloads) → True
L218 capture_download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L219 "distribution-capture.json" in capture_upload["with"]["path"] → 'distribution-capture.json' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L220 "build/privacy-control.png" in capture_upload["with"]["path"] → 'build/privacy-control.png' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L221 any("core_capture seal ." in step.get("run", "") for step in capture["steps"]) → True
L222 any("core_capture import " in step.get("run", "") for step in core["steps"]) → True
L223 any("core_capture verify " in step.get("run", "") for step in core["steps"]) → True
L233 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L233 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L234 all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    ) → True
L240 "distribution-capture-proof.json" in core_upload["with"]["path"] → 'distribution-capture-proof.json' in 'distribution-core.json\ndistribution-capture-proof.json\nbuild/verified-site\nbuild/frontend.json\ncdk.out/Fumitsugi..../encoder-tools-coverage.json\nbuild/evidence/lambda-build-coverage.json\nbuild/evidence/frontend-build-coverage.json\n'
L241 "build/privacy-control.png" not in core_upload["with"]["path"] → 'build/privacy-control.png' not in 'distributio...erage.json\n'
L246 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L247 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L246 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L247 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L255 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L255 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L255 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L255 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L257 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L257 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L261 any(
        ".venv/bin/python - <<'PY'" in step.get("run", "") and 'manifest("distribution"' in step.get("run", "")
        for step in deploy["jobs"]["deploy"]["steps"]
    ) → True
```

# 配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

検査項目 `tests/architecture/test_verification.py::test_evidence_fan_in`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L92 workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}" → '${{ github.e...github.sha }}' == '${{ github.e...github.sha }}'
L96 all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts) → True
L106 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L107 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L106 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L107 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L106 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L107 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L106 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L107 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L106 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L107 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L118 all(not jobs[name].get("needs") for name in (*sources[1:-2], "distribution-capture", "native-browser")) → True
L119 jobs["distribution-guides"]["needs"] == ["distribution-capture"] → ['distribution-capture'] == ['distribution-capture']
L120 jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"] → ['distributio...ution-guides'] == ['distributio...ution-guides']
L122 capture_job["timeout-minutes"] == 35 → 35 == 35
L123 jobs["distribution-guides"]["timeout-minutes"] == 25 → 25 == 25
L125 capture_step["timeout-minutes"] == 32 → 32 == 32
L126 capture_job["timeout-minutes"] - capture_step["timeout-minutes"] == 3 → (35 - 32) == 3
L129 (
        capture_job["steps"].index(capture_step)
        < capture_job["steps"].index(seal)
        < capture_job["steps"].index(upload)
    ) → 6 < 8
L135 all("if" not in step and "continue-on-error" not in step for step in (capture_step, seal, upload)) → True
L136 "continue-on-error" not in capture_job → 'continue-on-error' not in {'outputs': {'artifact': '${{ steps.upload.outputs.artifact-id }}', 'digest': '${{ steps.upload.outputs.artifact-diges...ls.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n'}, ...]}
L137 upload["with"]["if-no-files-found"] == "error" → 'error' == 'error'
L138 set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"} → {'distributio...tive-browser'} == {'distributio...tive-browser'}
L139 jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L143 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b..
L144 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdi
L143 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L144 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L143 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L144 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L143 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L144 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L145 jobs["native-pyodide-unit"]["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L146 all(
        jobs[name]["needs"] == ["distribution-core"] and jobs[name]["timeout-minutes"] == 25 for name in parts
    ) → True
L149 jobs["native-coverage"]["needs"] == ["distribution-core", *parts] → ['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L150 jobs["native-coverage"]["timeout-minutes"] == 10 → 10 == 10
L151 {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"]) → {'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L158 set(jobs["reports"]["needs"]) == set(sources) | set(parts) → {'acceptance'...erage-b', ...} == {'acceptance'...erage-b', ...}
L159 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L160 "G5" in jobs["test"]["needs"] → 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5']
L164 {item["artifact-ids"] for item in downloads} == {
        "${{ needs." + name + ".outputs.artifact }}" for name in sources
    } → {'${{ needs.a...fact }}', ...} == {'${{ needs.a...fact }}', ...}
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L177 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L179 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L180 all("run-id" not in item and "repository" not in item for item in downloads) → True
L189 capture_download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L190 "distribution-capture.json" in capture_upload["with"]["path"] → 'distribution-capture.json' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L191 "build/privacy-control.png" in capture_upload["with"]["path"] → 'build/privacy-control.png' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-....json\nbuild/evidence/guide-node-ranges.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L192 any("core_capture seal ." in step.get("run", "") for step in capture["steps"]) → True
L193 any("core_capture import " in step.get("run", "") for step in core["steps"]) → True
L194 any("core_capture verify " in step.get("run", "") for step in core["steps"]) → True
L204 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L204 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L205 all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    ) → True
L211 "distribution-capture-proof.json" in core_upload["with"]["path"] → 'distribution-capture-proof.json' in 'distribution-core.json\ndistribution-capture-proof.json\nbuild/verified-site\nbuild/frontend.json\ncdk.out/Fumitsugi..../encoder-tools-coverage.json\nbuild/evidence/lambda-build-coverage.json\nbuild/evidence/frontend-build-coverage.json\n'
L212 "build/privacy-control.png" not in core_upload["with"]["path"] → 'build/privacy-control.png' not in 'distributio...erage.json\n'
L217 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L218 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L217 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L218 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L226 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L226 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L226 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L226 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L228 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L228 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L232 any(
        ".venv/bin/python - <<'PY'" in step.get("run", "") and 'manifest("distribution"' in step.get("run", "")
        for step in deploy["jobs"]["deploy"]["steps"]
    ) → True
```

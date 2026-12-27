# 配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

検査項目 `tests/architecture/test_verification.py::test_evidence_fan_in`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L91 workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}" → '${{ github.e...github.sha }}' == '${{ github.e...github.sha }}'
L95 all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts) → True
L105 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L106 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L105 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L106 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L105 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L106 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L105 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L106 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L105 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L106 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L117 all(not jobs[name].get("needs") for name in (*sources[1:-2], "distribution-capture", "native-browser")) → True
L118 jobs["distribution-guides"]["needs"] == ["distribution-capture"] → ['distribution-capture'] == ['distribution-capture']
L119 jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"] → ['distributio...ution-guides'] == ['distributio...ution-guides']
L120 jobs["distribution-capture"]["timeout-minutes"] == jobs["distribution-guides"]["timeout-minutes"] == 25 → 25 == 25
L121 set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"} → {'distributio...tive-browser'} == {'distributio...tive-browser'}
L122 jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L126 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b..
L127 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdir -p b...e/native-guides build/privacy-control.png\n.venv/bin/python -m packages.tools.ci.provenance stamp native-browser .\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\nuv run --locked --all-groups python -m packages.tools.build_frontend\nmkdi
L126 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L127 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part a --output build/evidence/native-spreadsheet-coverage-part-a.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L126 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L127 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part b --output build/evidence/native-spreadsheet-coverage-part-b.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L126 "pdftotext" in commands and "poppler-utils" in commands → ('pdftotext' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'poppler-utils' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag..
L127 "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands → ('fonts-noto-cjk' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m packag...source" --collect-part c --output build/evidence/native-spreadsheet-coverage-part-c.json >> "$GITHUB_STEP_SUMMARY"\n\n' and 'fc-list :lang=ja' in '\n\nuv sync --locked --all-groups\n\n\nsource="$RUNNER_TEMP/native-coverage-distribution"\n.venv/bin/python -m 
L128 jobs["native-pyodide-unit"]["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L129 all(
        jobs[name]["needs"] == ["distribution-core"] and jobs[name]["timeout-minutes"] == 25 for name in parts
    ) → True
L132 jobs["native-coverage"]["needs"] == ["distribution-core", *parts] → ['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L133 jobs["native-coverage"]["timeout-minutes"] == 10 → 10 == 10
L134 {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"]) → {'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L141 set(jobs["reports"]["needs"]) == set(sources) | set(parts) → {'acceptance'...erage-b', ...} == {'acceptance'...erage-b', ...}
L142 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L143 "G5" in jobs["test"]["needs"] → 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5']
L147 {item["artifact-ids"] for item in downloads} == {
        "${{ needs." + name + ".outputs.artifact }}" for name in sources
    } → {'${{ needs.a...fact }}', ...} == {'${{ needs.a...fact }}', ...}
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L160 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L162 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L163 all("run-id" not in item and "repository" not in item for item in downloads) → True
L172 capture_download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L173 "distribution-capture.json" in capture_upload["with"]["path"] → 'distribution-capture.json' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-...on\nbuild/evidence/browser-python-trace.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L174 "build/privacy-control.png" in capture_upload["with"]["path"] → 'build/privacy-control.png' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-...on\nbuild/evidence/browser-python-trace.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L175 any("core_capture seal ." in step.get("run", "") for step in capture["steps"]) → True
L176 any("core_capture import " in step.get("run", "") for step in core["steps"]) → True
L177 any("core_capture verify " in step.get("run", "") for step in core["steps"]) → True
L187 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L187 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L188 all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    ) → True
L194 "distribution-capture-proof.json" in core_upload["with"]["path"] → 'distribution-capture-proof.json' in 'distribution-core.json\ndistribution-capture-proof.json\nbuild/verified-site\nbuild/frontend.json\ncdk.out/Fumitsugi....e/encoder-unit-coverage.json\nbuild/evidence/lambda-build-coverage.json\nbuild/evidence/frontend-build-coverage.json\n'
L195 "build/privacy-control.png" not in core_upload["with"]["path"] → 'build/privacy-control.png' not in 'distributio...erage.json\n'
L200 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L201 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L200 any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"]) → True
L201 any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"]) → True
L209 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L209 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L209 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L209 any(command in step.get("run", "") for step in jobs[name]["steps"]) → True
L211 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L211 any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        ) → True
L215 any(
        ".venv/bin/python - <<'PY'" in step.get("run", "") and 'manifest("distribution"' in step.get("run", "")
        for step in deploy["jobs"]["deploy"]["steps"]
    ) → True
```

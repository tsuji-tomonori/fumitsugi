# 配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

検査項目 `tests/architecture/test_verification.py::test_evidence_fan_in`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L67 workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}" → '${{ github.e...github.sha }}' == '${{ github.e...github.sha }}'
L71 all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts) → True
L78 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L79 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L78 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L79 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L78 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L79 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L78 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L79 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L78 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L79 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L81 all(not jobs[name].get("needs") for name in (*sources[1:], "distribution-capture", "native-browser")) → True
L82 jobs["distribution-guides"]["needs"] == ["distribution-capture"] → ['distribution-capture'] == ['distribution-capture']
L83 jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"] → ['distributio...ution-guides'] == ['distributio...ution-guides']
L84 jobs["distribution-capture"]["timeout-minutes"] == jobs["distribution-guides"]["timeout-minutes"] == 25 → 25 == 25
L85 set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"} → {'distributio...tive-browser'} == {'distributio...tive-browser'}
L86 jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L87 {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"]) → {'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L94 set(jobs["reports"]["needs"]) == set(sources) → {'acceptance'...lay', 'scale'} == {'acceptance'...lay', 'scale'}
L95 "reports" in jobs["G5"]["needs"] and "G5" in jobs["test"]["needs"] → ('reports' in ['reports'] and 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5'])
L99 {item["artifact-ids"] for item in downloads} == {
        "${{ needs." + name + ".outputs.artifact }}" for name in sources
    } → {'${{ needs.a....artifact }}'} == {'${{ needs.a....artifact }}'}
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L111 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L113 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L114 all("run-id" not in item and "repository" not in item for item in downloads) → True
L123 capture_download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L124 "distribution-capture.json" in capture_upload["with"]["path"] → 'distribution-capture.json' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-...on\nbuild/evidence/browser-python-trace.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L125 "build/privacy-control.png" in capture_upload["with"]["path"] → 'build/privacy-control.png' in 'distribution-capture.json\nbuild/verified-site\nbuild/frontend.json\nbuild/evidence/screenshots\nbuild/evidence/demo-...on\nbuild/evidence/browser-python-trace.json\nbuild/evidence/frontend-build-coverage.json\nbuild/privacy-control.png\n'
L126 any("core_capture seal ." in step.get("run", "") for step in capture["steps"]) → True
L127 any("core_capture import " in step.get("run", "") for step in core["steps"]) → True
L128 any("core_capture verify " in step.get("run", "") for step in core["steps"]) → True
L138 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L138 download["with"]["digest-mismatch"] == "error" → 'error' == 'error'
L139 all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    ) → True
L145 "distribution-capture-proof.json" in core_upload["with"]["path"] → 'distribution-capture-proof.json' in 'distribution-core.json\ndistribution-capture-proof.json\nbuild/verified-site\nbuild/frontend.json\ncdk.out/Fumitsugi....e/encoder-unit-coverage.json\nbuild/evidence/lambda-build-coverage.json\nbuild/evidence/frontend-build-coverage.json\n'
L146 "build/privacy-control.png" not in core_upload["with"]["path"] → 'build/privacy-control.png' not in 'distributio...erage.json\n'
```

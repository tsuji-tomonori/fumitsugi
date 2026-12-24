# 配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

検査項目 `tests/architecture/test_verification.py::test_evidence_fan_in`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L62 workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}" → '${{ github.e...github.sha }}' == '${{ github.e...github.sha }}'
L66 all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts) → True
L70 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L71 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L70 job["runs-on"] == "ubuntu-24.04" → 'ubuntu-24.04' == 'ubuntu-24.04'
L71 any("playwright" in step.get("run", "") for step in job["steps"]) → True
L73 all(not jobs[name].get("needs") for name in sources) → True
L74 set(jobs["reports"]["needs"]) == set(sources) → {'acceptance'...lay', 'scale'} == {'acceptance'...lay', 'scale'}
L75 "reports" in jobs["G5"]["needs"] and "G5" in jobs["test"]["needs"] → ('reports' in ['reports'] and 'G5' in ['G1', 'G2', 'G3', 'G4', 'G5'])
L79 {item["artifact-ids"] for item in downloads} == {
        "${{ needs." + name + ".outputs.artifact }}" for name in sources
    } → {'${{ needs.a....artifact }}'} == {'${{ needs.a....artifact }}'}
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L84 jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}" → '${{ steps.up...rtifact-id }}' == '${{ steps.up...rtifact-id }}'
L86 upload["with"]["name"].endswith("-${{ github.run_attempt }}") → True
L87 all("run-id" not in item and "repository" not in item for item in downloads) → True
```

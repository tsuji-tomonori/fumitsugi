# 独立計測の保存前に元データ・変更版・試行を再照合し、違う結果を証跡に入れない。

検査項目 `tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 生成物の差分: ['provenance-coverage-raw.json']
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_provenance_coverage_archi0/actual/provenance-coverage-raw.json'
期待した例外 ValueError → 生成物の差分: ['provenance-coverage.json']
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_provenance_coverage_archi0/actual/provenance-coverage.json'
期待した例外 ValueError → 生成物の差分: ['reachability.json']
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_provenance_coverage_archi0/actual/reachability.json'
期待した例外 ValueError → 生成物の差分: ['pr-impact.json']
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_provenance_coverage_archi0/actual/pr-impact.json'
期待した例外 ValueError → 生成物の差分: ['native-spreadsheet-browser.json']
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_provenance_coverage_archi0/actual/native-spreadsheet-browser.json'
期待した例外 ValueError → 生成物の差分: ['unregistered.json']
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の元データ・検証元・試行が記録と一致しません。
期待した例外 ValueError → 独立計測の試行番号が不正です。
L2347 selected["provenance_coverage"] == producers["architecture"]["outputs"] → {'artifact': ...attempt': '1'} == {'artifact': ...attempt': '1'}
L2348 selected["tools_cli_coverage"] == producers["replay"]["outputs"] → {'artifact': ...attempt': '1'} == {'artifact': ...attempt': '1'}
L2349 selected["reachability"] == producers["references"]["outputs"] → {'artifact': ...attempt': '1'} == {'artifact': ...attempt': '1'}
L2350 "pr_impact" not in selected  # 旧形式の参照互換 → 'pr_impact' not in {'jobs': {'acceptance': {'artifact': '1', 'digest': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'...lity': {'artifact': '6', 'digest': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'attempt': '1'}}
期待した例外 ValueError → PR影響証跡の生成元が不足しています。
L2356 selected_modern["pr_impact"] == {"artifact": "88", "digest": "b" * 64, "attempt": "2"} → {'artifact': ...attempt': '2'} == {'artifact': ...attempt': '2'}
L2357 selected_modern["reachability"] == {"artifact": "6", "digest": "a" * 64, "attempt": "2"} → {'artifact': ...attempt': '2'} == {'artifact': ...attempt': '2'}
期待した例外 ValueError → PR影響証跡の生成元が不足しています。
期待した例外 ValueError → PR影響証跡の生成元が不足しています。
期待した例外 ValueError → PR影響証跡の過去試行を採用できません。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → PR影響証跡と到達性のハッシュが重複しています。
期待した例外 ValueError → 成果物のハッシュ不正: pr-impact
L2373 set(selected["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
期待した例外 ValueError → 独立計測の生成元が不足しています。
期待した例外 ValueError → 独立計測の生成元が不足しています。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 到達性の生成元が不足しています。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 生成元の失敗または別試行: architecture
期待した例外 ValueError → 成果物のハッシュ不正: architecture
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 生成元の失敗または別試行: references
期待した例外 ValueError → 成果物のハッシュ不正: references
L2396 {"architecture", "references"} <= set(reports["needs"]) → {'architecture', 'references'} <= {'acceptance', 'architecture', 'distribution', 'native-coverage', 'native-coverage-a', 'native-coverage-b', ...}
L2397 jobs["references"]["outputs"]["artifact"] == "${{ steps.reachability_upload.outputs.artifact-id }}" → '${{ steps.re...rtifact-id }}' == '${{ steps.re...rtifact-id }}'
L2403 len(reference_download) == 1 and reference_download[0]["digest-mismatch"] == "error" → (1 == 1 and 'error' == 'error'
L2407 reference_check["env"]["PRODUCER_ATTEMPT"] == "${{ needs.references.outputs.attempt }}" → '${{ needs.re...ts.attempt }}' == '${{ needs.re...ts.attempt }}'
L2408 reference_check["run"].index("--check-attempt") < reference_check["run"].index("cp --") → 129 < 165
L2409 jobs["references"]["outputs"]["impact_artifact"] == "${{ steps.impact_upload.outputs.artifact-id }}" → '${{ steps.im...rtifact-id }}' == '${{ steps.im...rtifact-id }}'
L2415 len(impact_download) == 1 and impact_download[0]["digest-mismatch"] == "error" → (1 == 1 and 'error' == 'error'
L2416 impact_download[0]["path"] != reference_download[0]["path"] → '${{ runner.temp }}/verified-pr-impact' != '${{ runner.temp }}/verified-reachability'
L2418 impact_check["env"] == reference_check["env"] → {'PR_BASE': '...s.attempt }}'} == {'PR_BASE': '...s.attempt }}'}
L2419 impact_check["run"].index("--check-attempt") < impact_check["run"].index("cp --") → 132 < 168
L2420 any(step.get("env", {}).get("PR_IMPACT_PRODUCER_REQUIRED") == "1" for step in reports["steps"]) → True
L2421 jobs["architecture"]["outputs"]["artifact"] == "${{ steps.coverage_upload.outputs.artifact-id }}" → '${{ steps.co...rtifact-id }}' == '${{ steps.co...rtifact-id }}'
L2427 len(downloaded) == 1 and downloaded[0]["digest-mismatch"] == "error" → (1 == 1 and 'error' == 'error'
L2429 step["env"]["PRODUCER_ATTEMPT"] == "${{ needs.architecture.outputs.attempt }}" → '${{ needs.ar...ts.attempt }}' == '${{ needs.ar...ts.attempt }}'
L2430 step["run"].index("--check-attempt") < step["run"].index("cp --") → 186 < 246
L2431 step["run"].count("provenance-coverage-raw.json") == 2 → 2 == 2
```

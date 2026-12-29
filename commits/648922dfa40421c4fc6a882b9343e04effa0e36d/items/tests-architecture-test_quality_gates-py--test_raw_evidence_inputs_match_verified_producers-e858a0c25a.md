# artifactのraw入力契約と台帳を独立照合し、正式生成前の欠測・余剰・誤分類を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3982 required <= expected.keys() → {'architecture-matrix.json', 'distribution-producers.json', 'native-browser-inputs.json', 'native-guides', 'native-print', 'native-pyodide-unit.json', ...} <= dict_keys(['test-plan.json', 'tests.xml', 'mutations.json', 'condition-results.json', 'screenshots', 'demo-review', 'd....json', 'tutorial-proof.json', 'static-analysis.json', 'native-spreadsheet-coverage.json', 'native-pyodide-unit.json'])
L3983 expected["native-guides"] == "directory" → 'directory' == 'directory'
L3984 expected["native-print"] == "directory" → 'directory' == 'directory'
L3985 expected["reachability.json"] == expected["pr-impact.json"] == "file" → 'file' == 'file'
L3987 (
        not {
            "native-spreadsheet-coverage-part-a.json",
            "native-spreadsheet-coverage-part-b.json",
            "native-spreadsheet-coverage-part-c.json",
        }
        & expected.keys()
    ) → not ({'native-spreadsheet-coverage-part-a.json', 'native-spreadsheet-coverage-part-b.json', 'native-spreadsheet-coverage-part-c.json'} & dict_keys(['test-plan.json', 'tests.xml', 'mutations.json', 'condition-results.json', 'screenshots', 'demo-review', 'd....json', 'tutorial-proof.json', 'static-analysis.json', 'native-spreadsheet-coverage.json', 'native-pyodide-unit.json']))
期待した例外 ValueError → reportsの生成元が不足: ['native-coverage-a']
期待した例外 ValueError → 表計算分割の生成元が不足しています。
期待した例外 ValueError → 表計算分割の生成元契約が不正です: native-coverage-a
期待した例外 ValueError → 表計算分割の取得契約が不正です: native-coverage-a
期待した例外 ValueError → reportsの生成元が不足: ['native-coverage-b']
期待した例外 ValueError → 表計算分割の生成元が不足しています。
期待した例外 ValueError → 表計算分割の生成元契約が不正です: native-coverage-b
期待した例外 ValueError → 表計算分割の取得契約が不正です: native-coverage-b
期待した例外 ValueError → reportsの生成元が不足: ['native-coverage-c']
期待した例外 ValueError → 表計算分割の生成元が不足しています。
期待した例外 ValueError → 表計算分割の生成元契約が不正です: native-coverage-c
期待した例外 ValueError → 表計算分割の取得契約が不正です: native-coverage-c
期待した例外 ValueError → 表計算分割の結合検査が不足しています。
期待した例外 ValueError → 表計算分割の公開前照合が不足しています。
期待した例外 ValueError → 表計算分割の中間成果物を結合する契約が不正です。
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=[] 余分=['native-spreadsheet-coverage-part-a.json']
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['test-plan.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['tests.xml'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['mutations.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['condition-results.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['screenshots'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['demo-review'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['demo-intake'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['recovery.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['browser.jsonl'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['browser-run.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['browser-python-trace.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['guide-node-ranges.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['browser-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['encoder.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['capacity.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['encoder-unit-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['encoder-tools-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['lambda-build-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['frontend-build-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-browser-inputs.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-spreadsheet-browser.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-guides'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-print'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['distribution-producers.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['audit-scale.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['scale.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['provenance-coverage-raw.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['architecture-matrix.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['provenance-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['synthetic-lifecycle-template.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['synthetic-lifecycle.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['synthetic-lifecycle-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['failure-delivery.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['failure-delivery-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['tools-cli-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['compatibility-tools-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-spreadsheet-compatibility.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['approval-graph-compatibility.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['finite-models.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['lean-proofs.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['sql-meaning.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['reachability.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['pr-impact.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['tutorial-proof.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['static-analysis.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-spreadsheet-coverage.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['native-pyodide-unit.json'] 余分=[]
期待した例外 ValueError → 再生成raw入力台帳が重複しています。
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=[] 余分=['coverage.md']
L4042 names_for(expanded)["formal-scope.json"] == "file" → 'file' == 'file'
期待した例外 ValueError → 再生成raw入力台帳が不一致: 欠落=['formal-scope.json'] 余分=[]
L4045 check_declared((*design_check.INPUTS, "formal-scope.json"), expanded)["formal-scope.json"] == "file" → 'file' == 'file'
期待した例外 ValueError → reportsの生成元が不足: ['references']
期待した例外 ValueError → reportsの生成元が不足または重複
期待した例外 ValueError → 配布証跡の独立生成元が不足または不正
期待した例外 ValueError → 証跡生成元の成果物IDが不足: references
期待した例外 ValueError → 証跡生成元のuploadが不足または重複: references
期待した例外 ValueError → 証跡生成元のjobが不足: missing-job
期待した例外 ValueError → 証跡生成元のpathが空または重複: references
期待した例外 ValueError → 証跡生成元の欠測拒否が不足: references
期待した例外 ValueError → 証跡raw入力の名前が不正または重複: ../unsafe (references)
期待した例外 ValueError → 証跡生成元に未分類のpath: references build/old-report.json
期待した例外 ValueError → 証跡raw入力の名前が不正または重複: native-guides (references)
期待した例外 ValueError → 証跡生成元の成果物IDが不足: references
期待した例外 ValueError → PR影響証跡の生成元ハッシュが不足しています。
期待した例外 ValueError → PR影響証跡の取得契約が不正です。
期待した例外 ValueError → PR影響証跡の公開前照合が不足しています。
期待した例外 ValueError → PR影響証跡の独立生成元契約が不正です。
期待した例外 ValueError → 証跡raw入力の配置先が不正
期待した例外 ValueError → 配布rawのmanifestがありません。
期待した例外 ValueError → 配布rawの実ファイルがmanifestと不一致: ['native-guides/fixture.txt']
期待した例外 ValueError → 配布rawの実ファイルがmanifestと不一致: ['native-guides/fixture.txt']
期待した例外 ValueError → 配布rawの実ファイルがmanifestと不一致: ['native-guides/extra.png']
期待した例外 ValueError → 配布rawのmanifestと生成元契約が不一致です。
期待した例外 ValueError → 配布rawのmanifest名またはハッシュが不正: native-guides/../bad
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-guides'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['distribution-producers.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['reachability.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['architecture-matrix.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['pr-impact.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-spreadsheet-browser.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-browser-inputs.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-spreadsheet-coverage.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-pyodide-unit.json'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=['native-print'] 余分=[]
期待した例外 ValueError → 証跡raw入力の配置が不一致: 欠落=[] 余分=['unclassified-raw.json']
期待した例外 ValueError → 証跡raw入力の型またはリンクが不正: native-guides
期待した例外 ValueError → 証跡raw入力の型またはリンクが不正: native-guides
期待した例外 ValueError → 証跡raw入力の型またはリンクが不正: reachability.json
期待した例外 ValueError → 生成物の差分: ['native-browser-inputs.json']
期待した例外 ValueError → 生成物の差分: ['distribution-producers.json']
期待した例外 ValueError → 生成物の差分: ['native-pyodide-unit.json']
期待した例外 ValueError → 生成物の差分: ['native-guides/fixture.txt']
期待した例外 ValueError → 生成物の差分: ['coverage.md']
L4232 (
        run.index("design_check --inputs")
        < run.index("packages.tools.ci.requirements")
        < run.index("design_check\n")
    ) → 257 < 570
```

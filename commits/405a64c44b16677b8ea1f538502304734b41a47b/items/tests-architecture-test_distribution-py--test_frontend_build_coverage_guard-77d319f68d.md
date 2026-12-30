# 実配布・再生成・不正資材拒否の各局面を同版の生成物と照合し、CLIの欠測や異なる分母を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L633 verify_receipt(accepted, tmp_path, source, frontend)["branch"] == {
        "covered": 85,
        "total": 100,
        "minimum": 85,
    } → {'covered': 8...'minimum': 85} == {'covered': 8...'minimum': 85}
期待した例外 ValueError → 画面配布CLIの生成物が一致しません。
期待した例外 ValueError → 実CLIの局面が不足または余剰です。
期待した例外 ValueError → 画面配布CLIの実行・拒否局面が不足または異なります。
期待した例外 ValueError → 実CLIの実行文脈が一致しません: frontend-reproduce
期待した例外 ValueError → packages/tools/build_frontend.py branch: 84/100 が 85％を下回っています。
期待した例外 ValueError → 画面配布CLIの集計値と明細が一致しません。
期待した例外 ValueError → 画面配布CLIの実行・拒否局面が不足または異なります。
期待した例外 ValueError → 確定コミットと実CLI入力が異なります: packages/tools/build_frontend.py
L674 "frontend_build_coverage finalize" in reproduce and "--offline" in reproduce → ('frontend_build_coverage finalize' in 'mkdir -p build/evidence\nnpm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\npython -m packages....ages.tools.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n' and '--offline' in 'mkdir -p build/evidence\nnpm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\npy
L675 "frontend-build-coverage" in build → 'frontend-build-coverage' in 'uv run --locked --all-groups python -m packages.tools.testing.frontend_build_coverage build "$RUNNER_TEMP/frontend-build-coverage"\nnode packages/tools/testing/frontend_browser_coverage.cjs --check-flow-anchors\n'
L680 REPORT.as_posix() in upload → 'build/evidence/frontend-build-coverage.json' in ['distribution-capture.json', 'build/verified-site', 'build/frontend.json', 'build/evidence/screenshots', 'build/evidence/demo-review', 'build/evidence/demo-intake', ...]
L680 REPORT.as_posix() in upload → 'build/evidence/frontend-build-coverage.json' in ['distribution-core.json', 'distribution-capture-proof.json', 'build/verified-site', 'build/frontend.json', 'cdk.out/Fumitsugi.template.json', 'build/evidence/screenshots', ...]
```

# 配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2309 evaluate(report, limits, tmp_path) == {
        "line": {"covered": 90, "total": 100, "minimum_percent": 90},
        "branch": {"covered": 85, "total": 100, "minimum_percent": 85},
    } → {'line': {'co...percent': 85}} == {'line': {'co...percent': 85}}
期待した例外 ValueError → 配布・公開証跡の行と分岐の測定が必要です。
期待した例外 ValueError → 配布・公開証跡の測定ファイルが一意ではありません。
期待した例外 ValueError → 配布・公開証跡の照合ソースを測定していません。
期待した例外 ValueError → 配布・公開証跡の測定ファイルが一意ではありません。
期待した例外 ValueError → packages/tools/ci/provenance.py line: 89/100 が 90％を下回っています。
期待した例外 ValueError → packages/tools/ci/provenance.py branch: 84/100 が 85％を下回っています。
期待した例外 ValueError → packages/tools/ci/provenance.py branch: 0/0 が 85％を下回っています。
期待した例外 ValueError → 計測明細と件数が不一致: packages/tools/ci/provenance.py covered_lines / num_statements
L2336 "coverage run --rcfile" in check and "pytest -q tests/architecture" in check → ('coverage run --rcfile' in 'mkdir -p build\nexport COVERAGE_FILE="$RUNNER_TEMP/provenance-coverage"\ncoverage_config=packages/tools/ci/provenance..._FILE" --evidence build >> "$GITHUB_STEP_SUMMARY"\nuv run --locked python -m packages.tools.ci.design_check --design\n' and 'pytest -q tests/architecture' in 'mkdir -p build\nexport COVERAGE_FILE="$RUNNER_TEMP/provenance-coverage"\ncoverage_config=pac
L2337 "python -m packages.tools.testing.provenance_coverage" in check → 'python -m packages.tools.testing.provenance_coverage' in 'mkdir -p build\nexport COVERAGE_FILE="$RUNNER_TEMP/provenance-coverage"\ncoverage_config=packages/tools/ci/provenance..._FILE" --evidence build >> "$GITHUB_STEP_SUMMARY"\nuv run --locked python -m packages.tools.ci.design_check --design\n'
L2339 "branch = True" in config and "subprocess" in config → ('branch = True' in '[run]\nbranch = True\ninclude =\n    */packages/tools/ci/provenance.py\n    */packages/tools/testing/synthetic_lifecycle.py\n    */packages/tools/testing/failure_delivery.py\npatch =\n    subprocess\n' and 'subprocess' in '[run]\nbranch = True\ninclude =\n    */packages/tools/ci/provenance.py\n    */packages/tools/testing/synthetic_lifecycle.py\n    */packages/tools/testing/fa
```

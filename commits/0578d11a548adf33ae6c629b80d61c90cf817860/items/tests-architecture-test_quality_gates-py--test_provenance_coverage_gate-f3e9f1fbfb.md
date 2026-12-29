# 配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2312 evaluate(report, limits, tmp_path) == {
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
L2344 "coverage run --rcfile" in check and "pytest -q tests/architecture" in check → ('coverage run --rcfile' in 'mkdir "$RUNNER_TEMP/shard"\nuv run --locked python -m packages.tools.ci.architecture_matrix select "$RUNNER_TEMP"\nma...ile="$coverage_config"\nuv run --locked python -m packages.tools.ci.architecture_matrix measure "$RUNNER_TEMP/shard"\n' and 'pytest -q tests/architecture' in 'mkdir "$RUNNER_TEMP/shard"\nuv run --locked python -m packages.tools.ci.architecture_matrix 
L2345 "architecture_matrix measure" in check and "coverage combine --rcfile" in check → ('architecture_matrix measure' in 'mkdir "$RUNNER_TEMP/shard"\nuv run --locked python -m packages.tools.ci.architecture_matrix select "$RUNNER_TEMP"\nma...ile="$coverage_config"\nuv run --locked python -m packages.tools.ci.architecture_matrix measure "$RUNNER_TEMP/shard"\n' and 'coverage combine --rcfile' in 'mkdir "$RUNNER_TEMP/shard"\nuv run --locked python -m packages.tools.ci.architecture_matr
L2346 "python -m packages.tools.testing.provenance_coverage" in combine → 'python -m packages.tools.testing.provenance_coverage' in 'uv run --locked python -m pytest -q tests/architecture --collect-only --write-test-plan=build/architecture.json\nuv r..._FILE" --evidence build >> "$GITHUB_STEP_SUMMARY"\nuv run --locked python -m packages.tools.ci.design_check --design\n'
L2347 "architecture_matrix combine" in combine and "--collect-only" in combine → ('architecture_matrix combine' in 'uv run --locked python -m pytest -q tests/architecture --collect-only --write-test-plan=build/architecture.json\nuv r..._FILE" --evidence build >> "$GITHUB_STEP_SUMMARY"\nuv run --locked python -m packages.tools.ci.design_check --design\n' and '--collect-only' in 'uv run --locked python -m pytest -q tests/architecture --collect-only --write-test-plan=build/archit
L2349 "branch = True" in config and "subprocess" in config → ('branch = True' in '[run]\nbranch = True\nrelative_files = True\ninclude =\n    */packages/tools/ci/provenance.py\n    */packages/tools/testing/synthetic_lifecycle.py\n    */packages/tools/testing/failure_delivery.py\npatch =\n    subprocess\n' and 'subprocess' in '[run]\nbranch = True\nrelative_files = True\ninclude =\n    */packages/tools/ci/provenance.py\n    */packages/tools/testing/synthetic
L2350 "relative_files = True" in config → 'relative_files = True' in '[run]\nbranch = True\nrelative_files = True\ninclude =\n    */packages/tools/ci/provenance.py\n    */packages/tools/testing/synthetic_lifecycle.py\n    */packages/tools/testing/failure_delivery.py\npatch =\n    subprocess\n'
```

# 実CLIの各局面の文脈・実行位置・同版を独立照合し、別領域での相殺や子プロセスの欠測を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2573 result[TEXT]["line"] == {"covered": 90, "total": 100, "minimum": 90} → {'covered': 9...'minimum': 90} == {'covered': 9...'minimum': 90}
L2574 result[VERSION]["branch"] == {"covered": 85, "total": 100, "minimum": 85} → {'covered': 8...'minimum': 85} == {'covered': 8...'minimum': 85}
期待した例外 ValueError → 実CLIの照合先SHAが異なります。
期待した例外 ValueError → 実CLIの分岐計測がありません: version-01-new-create
期待した例外 ValueError → 実CLIの局面が不足または余剰です。
期待した例外 ValueError → 実CLIの実行文脈が一致しません: version-01-new-create
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/testing/version_compatibility.py']
期待した例外 ValueError → 実CLIの分母・除外が異なります: packages/tools/testing/version_compatibility.py branch
期待した例外 ValueError → packages/tools/testing/version_compatibility.py branch: 84/100 が 85％を下回っています。
期待した例外 ValueError → 版互換CLIの操作結果が一致しません。
期待した例外 ValueError → Git検査CLIの判定記録が一致しません。
期待した例外 ValueError → 実CLIの集計値と明細が一致しません。
期待した例外 ValueError → 実CLIの検査元または試行が異なります。
期待した例外 ValueError → 確定コミットと実CLI入力が異なります: packages/tools/ci/check_text.py
L2636 "--context=text-checkout" in args and kwargs["capture_output"] → ('--context=text-checkout' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--branch', '--rcfile=/tmp/pytest-of-runner/pytest-0/test_tools_cli_coverage_receip0/status/coverage.ini', ...] and True)
期待した例外 ValueError → text-checkout: CLIの判定が一致しません。1 
L2636 "--context=text-checkout" in args and kwargs["capture_output"] → ('--context=text-checkout' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--branch', '--rcfile=/tmp/pytest-of-runner/pytest-0/test_tools_cli_coverage_receip0/stdout/coverage.ini', ...] and True)
期待した例外 ValueError → text-checkout: CLIの判定が一致しません。0 
L2636 "--context=text-checkout" in args and kwargs["capture_output"] → ('--context=text-checkout' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--branch', '--rcfile=/tmp/pytest-of-runner/pytest-0/test_tools_cli_coverage_receip0/diagnostic/coverage.ini', ...] and True)
期待した例外 ValueError → text-checkout: CLIの判定が一致しません。0 予期しない診断
L2646 any("tools_cli_coverage --base" in step.get("run", "") for step in replay["steps"]) → True
L2648 "replay" in reports["needs"] → 'replay' in ['acceptance', 'distribution', 'scale', 'architecture', 'replay', 'references', ...]
L2654 download["digest-mismatch"] == "error" → 'error' == 'error'
L2656 step["env"]["PRODUCER_ATTEMPT"] == "${{ needs.replay.outputs.attempt }}" → '${{ needs.re...ts.attempt }}' == '${{ needs.re...ts.attempt }}'
L2657 step["run"].index("--check-attempt") < step["run"].index("cp --") → 176 < 715
```

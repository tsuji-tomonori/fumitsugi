# 二度実行した行や分岐を一度だけ数え、未計測ファイルと別局面の分母を保つ。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_across_reload`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L95 result["totals"] == {"line": {"covered": 5, "total": 5}, "branch": {"covered": 3, "total": 5}} → {'line': {'co..., 'total': 5}} == {'line': {'co..., 'total': 5}}
L96 result["files"][B]["branch"] == {"covered": 0, "total": 2} → {'covered': 0, 'total': 2} == {'covered': 0, 'total': 2}
L97 result["production_gate"] == "not evaluated" → 'not evaluated' == 'not evaluated'
L101 {phase for scope, phase in life_result["stages"] if scope == "承認"} == set(recorded) → {'approval', ...ation-viewer'} == {'approval', ...ation-viewer'}
L102 life_result["totals"]["branch"]["covered"] == 2 → 2 == 2
L103 {tuple(row) for row in result["stages"]} == {
        ("閲覧", "single"),
        ("編集", "saved"),
        ("編集", "restored"),
    } → {('編集', 'rest...覧', 'single')} == {('編集', 'rest...覧', 'single')}
```

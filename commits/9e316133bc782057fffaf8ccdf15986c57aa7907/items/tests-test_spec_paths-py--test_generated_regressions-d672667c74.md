# 開発者は判定の境界と取消の列を欠測させ、同じ入力から生成した二つの回帰を実際に実行できる。

検査項目 `tests/test_spec_paths.py::test_generated_regressions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L88 first == spec.generate(spec.sample(tables, dict(reversed(points.items())), spec.paths())) → 'import json\...expected\']\n' == 'import json\...expected\']\n'
L89 len(missing) == 2 and missing[0]["input"]["sequence"] == 0 → (2 == 2 and 0 == 0)
L90 missing[1]["actions"] == ["publish", "request", "grant", "revoke"] → ['publish', '...nt', 'revoke'] == ['publish', '...nt', 'revoke']
L111 run.returncode == 0 → 0 == 0
L113 [case.get("name") for case in executed] == [f"test_regression_{i}" for i in range(len(missing))] → ['test_regres...regression_1'] == ['test_regres...regression_1']
L114 all(
        case.find("failure") is None and case.find("error") is None and case.find("skipped") is None
        for case in executed
    ) → True
L118 all(len(case.findall("./properties/property[@name='assertion_line']")) == 1 for case in executed) → True
```

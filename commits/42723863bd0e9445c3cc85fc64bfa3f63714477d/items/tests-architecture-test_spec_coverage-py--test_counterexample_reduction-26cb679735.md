# 検証者は違反の種類を保つ最小入力と最短の操作部分列を求め、再現不能・未決・変異を区別する。

検査項目 `tests/architecture/test_spec_coverage.py::test_counterexample_reduction`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L104 spec.reduce_input("read", point, observe, "revoked") == {
        "status": "再現",
        "input": {"role": "reader", "epoch": 1, "release": "current", "revision": 0, "state": "pending"},
    } → {'status': '再...urrent', ...}} == {'status': '再...ion': 0, ...}}
L108 spec.reduce_input("read", point, observe, "missing") == {"status": "再現不能"} → {'status': '再現不能'} == {'status': '再現不能'}
L109 spec.reduce_input("read", point, observe, None) == {"status": "未決"} → {'status': '未決'} == {'status': '未決'}
L110 spec.reduce_input("read", point, observe, "mutant") == {"status": "意図的変異"} → {'status': '意図的変異'} == {'status': '意図的変異'}
L113 spec.pair_witness(("publish", "revoke")) is None → None is None
L114 spec.shrink(minimal, spec.pair_witness, violation)["sequence"] == list(minimal) → ['publish', '...nt', 'revoke'] == ['publish', '...nt', 'revoke']
L116 spec.shrink(steps, spec.pair_witness, violation)["sequence"] == list(minimal) → ['publish', '...nt', 'revoke'] == ['publish', '...nt', 'revoke']
L117 "def test_regression_" not in spec.generate([]) → 'def test_regression_' not in 'import json...ort walk\n\n'
```

# 同じ障害例で修正前後の検査式と既存の正常例を照合し、誤合格・誤不合格・証跡を別々に集計する。

検査項目 `tests/architecture/test_quality_gates.py::test_regression_control`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1904 results["観測点照合"] == dict(evidence=1, correct=4, false_accept=0, false_reject=0) → {'evidence': ...se_reject': 0} == {'evidence': ...se_reject': 0}
L1905 results["修正後のみ"]["false_accept"] == 2 → 2 == 2
L1911 fixed(85, "a", "公開", before, after)["preserved"] == 1 → 1 == 1
期待した例外 ValueError → 再現項目か既存の正常項目が未達です。
期待した例外 ValueError → 再現項目か既存の正常項目が未達です。
```

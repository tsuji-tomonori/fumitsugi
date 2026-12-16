# 同じパッケージが合格しても、規程判定の単体計測が下限未満・未取得なら拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[branch-84]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1331 totals_backend[metric] == (100 + covered, 200) → (184, 200) == (184, 200)
期待した例外 ValueError → packages/backend/src/reviews.py branch: 84/100 が 85％を下回っています。
L1335 verify_measurements(report, limits, expected, independent={target})["backend"]["branch"] == (185, 200) → (185, 200) == (185, 200)
期待した例外 ValueError → 独立単体計測の対象がありません: packages/backend/src/reviews.py
```

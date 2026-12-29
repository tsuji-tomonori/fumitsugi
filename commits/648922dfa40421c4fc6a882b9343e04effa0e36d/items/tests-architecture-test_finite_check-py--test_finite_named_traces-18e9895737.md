# 利用者は生成途中のITFによる期待値の改変、名前や操作の入替え、状態欠落を検出できる。

検査項目 `tests/architecture/test_finite_check.py::test_finite_named_traces`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L127 {row["model"] for row in entries} == {"access", "publication", "decision_race"} → {'access', 'd...'publication'} == {'access', 'd...'publication'}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'ac...Pending', 3]]} == {'model': 'ac...Pending', 3]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'ac...Pending', 4]]} == {'model': 'ac...Pending', 4]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'de...oved', 1, 1]]} == {'model': 'de...oved', 1, 1]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'de...rned', 1, 1]]} == {'model': 'de...rned', 1, 1]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'pu...], [2, 0, 0]]} == {'model': 'pu...], [2, 0, 0]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'pu...], [1, 3, 0]]} == {'model': 'pu...], [1, 3, 0]]}
L129 named.validate_itf(row, itf(row)) == row → {'model': 'pu...], [0, 2, 0]]} == {'model': 'pu...], [0, 2, 0]]}
期待した例外 ValueError → 名前付き操作の順序または件数が異なります。withdrawTest
期待した例外 ValueError → ITFの生成元が異なります。
期待した例外 ValueError → ITFの操作位置が異なります。
期待した例外 ValueError → ITF整数が不正です。
期待した例外 ValueError → ITFの各段階が独立例と異なります。withdrawTest
```

# 配布対象の欠測と定数・自己比較を検出し、実行時の値と期待例外の検査を維持する。

検査項目 `tests/architecture/test_quality_gates.py::test_coverage_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 定数の検査: 1
期待した例外 ValueError → 自己比較: 1
期待した例外 ValueError → 自己比較: 1
期待した例外 ValueError → 定数の検査: 1
期待した例外 ValueError → 定数の検査: 1
期待した例外 ValueError → 定数の検査: 1
期待した例外 ValueError → 定数の検査: 1
期待した例外 ValueError → 網羅率ファイル欠落: ['b.py']
期待した例外 ValueError → 不正な計測値: a.py covered_branches
L1054 "b.py" not in sources → 'b.py' not in {'a.py': {'summary': {'num_statements': 100, 'num_branches': 100, 'covered_lines': 90, 'covered_branches': 101}}}
```

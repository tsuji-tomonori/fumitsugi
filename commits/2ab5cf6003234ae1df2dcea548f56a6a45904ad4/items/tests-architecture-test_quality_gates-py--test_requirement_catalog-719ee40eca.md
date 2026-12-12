# 型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_catalog`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L604 read_catalog(CATALOG.read_text()) == catalog() → {'PUB': {'goa...', ...}}, ...} == {'PUB': {'goa...', ...}}, ...}
L606 all(row.actor and row.term and row.prerequisite for row in REGISTRY) → True
期待した例外 ValueError → 条件IDの重複または観測点の不足です。
期待した例外 ValueError → 条件IDの重複または観測点の不足です。
期待した例外 ValueError → 廃止理由と代替条件が必要です。
期待した例外 ValueError → 空・重複・複合の受入条件です。
期待した例外 ValueError → 空・重複・複合の受入条件です。
```

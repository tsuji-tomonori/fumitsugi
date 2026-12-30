# モデルの全役割・全段階の正負両方を実在する受入条件に対応付け、欠落・重複を検出する。

検査項目 `tests/test_model_authorization.py::test_model_case_coverage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L260 set(CONDITIONS.values()) <= ids → {'ACCESS-003', 'ACCESS-009', 'ACCESS-014', 'KNOW-003', 'KNOW-004', 'KNOW-006', ...} <= {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L261 {(r["actor"], r["stage"]) for r in CASES_DATA} == set(product(ACTORS, STAGES)) → {('approver',...'draft'), ...} == {('approver',...'draft'), ...}
L262 len(CASES_DATA) == len(ACTORS) * len(STAGES) → 20 == (4 * 5)
L263 all(r["permit"].keys() == CONDITIONS.keys() for r in CASES_DATA) → True
L264 all({r["permit"][op] for r in CASES_DATA} == {True, False} for op in CONDITIONS) → True
L273 {value[2] for value in OPERATIONS.values()} <= ids → {'ACCESS-004', 'ACCESS-006', 'ACCESS-007', 'ACCESS-024', 'ACCESS-027', 'ACCESS-032', ...} <= {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L286 extract_operations96(path)["rows"] == rows → [{'actor': 'a...se, ...}, ...] == [{'actor': 'a...se, ...}, ...]
期待した例外 ValueError → 追加認可のケースが欠落しています。
期待した例外 ValueError → 追加認可のケースが不明または重複しています。
期待した例外 ValueError → 追加認可の対象画面・操作・受入条件が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
期待した例外 ValueError → 追加認可の独立期待値と実測が一致しません。
```

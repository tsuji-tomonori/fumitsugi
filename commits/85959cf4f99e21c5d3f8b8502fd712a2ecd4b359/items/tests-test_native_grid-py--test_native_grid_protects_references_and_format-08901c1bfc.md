# 未対応の数式や結合がある行列を壊さず、旧形式と追加表示属性を厳格に検証する。

検査項目 `tests/test_native_grid.py::test_native_grid_protects_references_and_format`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L245 all("hidden" not in axis for axis in canonical["tables"][0]["sheets"][0]["rows"]) → True
L246 digest(Workbook.model_validate(canonical).model_dump()) == digest(canonical) → 'b7222b189d12...f799939778fc2' == 'b7222b189d12...f799939778fc2'
L265 grid.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
期待した例外 ValidationError → 1 validation error for Workbook
```

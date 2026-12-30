# 集計元の削除後も定義を保持して失敗を示し、異なる型のグループを混同しない。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_preserves_deleted_source_and_typed_group_distinctions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L223 p.observations(g.sheet)[0]["pivot"]["error"] → '明細テーブルの範囲が存在しません。'
L224 g.sheet["pivot_views"][0]["id"] == "pivot" → 'pivot' == 'pivot'
L226 sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key) → [('error', '#...blank', None)] == [('error', '#...blank', None)]
```

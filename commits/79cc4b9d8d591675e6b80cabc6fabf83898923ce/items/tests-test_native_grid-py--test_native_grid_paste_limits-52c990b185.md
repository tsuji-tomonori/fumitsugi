# 入力の矩形数、貼付UTF-8容量、編集容量、正規化した保存容量は別の境界。

検査項目 `tests/test_native_grid.py::test_native_grid_paste_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L560 sum(map(len, data)) == 5000 → 5000 == 5000
L562 len(grid.sheet["cells"]) == 2 → 2 == 2
L563 grid.cell(0, 0)["input"]["value"] == "先頭" → '\u5148\u982d' == '\u5148\u982d'
L564 grid.cell(49, 99)["input"]["value"] == "末尾" → '\u672b\u5c3e' == '\u672b\u5c3e'
L569 sum(map(len, dense)) == 5000 → 5000 == 5000
L572 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L574 len(source.encode()) == 100000 → 100000 == 100000
L576 sum(map(len, limit)) == 13 → 13 == 13
L581 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
```

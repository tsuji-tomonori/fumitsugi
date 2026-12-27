# 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。

検査項目 `tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L266 [(r, c, v["value"]) for r, c, v in grid.merge_preview("rectangle")] == [(1, 2, "001"), (2, 3, "=1+2")] → [(1, 2, '001'...2, 3, '=1+2')] == [(1, 2, '001'...2, 3, '=1+2')]
期待した例外 ValueError → 左上以外にも入力があります。内容を確認してください。
L269 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L271 Merges(grid.sheet).rect(2, 3) == (1, 2, 1, 3) → (1, 2, 1, 3) == (1, 2, 1, 3)
L272 grid.selection == "B2:D3" → 'B2:D3' == 'B2:D3'
L273 grid.cell()["style"]["alignment"] == "center" → 'center' == 'center'
L274 grid.cell()["input"]["value"] == "表題" → '\u8868\u984c' == '\u8868\u984c'
L275 len(Merges(grid.sheet).cells_once((1, 2, 1, 3))) == 1 → 1 == 1
L276 "001" not in markdown(grid.table) and "=1+2" not in markdown(grid.table) → ('001' not in '||||||\n|--...||||\n||||||'
L278 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L280 len(grid.sheet["merges"]) == 1 → 1 == 1
L282 grid.active == (1, 1) → (1, 1) == (1, 1)
L284 grid.active == (1, 4) → (1, 4) == (1, 4)
L287 len(grid.sheet["merges"]) == 2 → 2 == 2
期待した例外 ValueError → 既存の結合範囲と重複しています。先に結合を解除してください。
L293 grid.sheet == overlapped → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L296 Borders(grid.sheet).line(2, 2, "bottom") == red → {'line': 'das...r': '#d03030'} == {'line': 'das...r': '#d03030'}
L297 Borders(grid.sheet).line(1, 2, "bottom") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L300 len(grid.sheet["merges"]) == 1 → 1 == 1
L301 grid.cell()["input"]["value"] == "新表題" → '\u65b0\u8868\u984c' == '\u65b0\u8868\u984c'
L302 Borders(grid.sheet).line(1, 2, "bottom") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L303 Borders(grid.sheet).line(2, 2, "bottom") == red → {'line': 'das...r': '#d03030'} == {'line': 'das...r': '#d03030'}
L304 grid.cell(1, 2)["input"]["kind"] == "blank" → 'blank' == 'blank'
L308 len(grid.sheet["merges"]) == 3 → 3 == 3
L312 len(grid.sheet["merges"]) == 5 → 5 == 5
L315 len(grid.sheet["merges"]) == 4 → 4 == 4
期待した例外 ValueError → 数式・集計・グラフの参照を保護するため結合できません。
L325 grid.sheet == unchanged → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L338 grid.active == (0, 0) → (0, 0) == (0, 0)
期待した例外 ValueError → 結合の起点を表示してから変更してください。
L343 grid.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L345 grid.active == (1, 2) → (1, 2) == (1, 2)
L347 grid.active == (0, 0) → (0, 0) == (0, 0)
L349 grid.active == (2, 1) → (2, 1) == (2, 1)
L353 grid.active == (1, 1) → (1, 1) == (1, 1)
L354 grid.sheet["cells"][0]["input"]["value"] == "旧起点" → '\u65e7\u8d77\u70b9' == '\u65e7\u8d77\u70b9'
```

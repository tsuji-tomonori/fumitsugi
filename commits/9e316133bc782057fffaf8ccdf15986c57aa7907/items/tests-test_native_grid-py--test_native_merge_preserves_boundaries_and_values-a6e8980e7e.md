# 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。

検査項目 `tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L439 [(r, c, v["value"]) for r, c, v in grid.merge_preview("rectangle")] == [(1, 2, "001"), (2, 3, "=1+2")] → [(1, 2, '001'...2, 3, '=1+2')] == [(1, 2, '001'...2, 3, '=1+2')]
期待した例外 ValueError → 左上以外にも入力があります。内容を確認してください。
L442 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L444 Merges(grid.sheet).rect(2, 3) == (1, 2, 1, 3) → (1, 2, 1, 3) == (1, 2, 1, 3)
L445 grid.selection == "B2:D3" → 'B2:D3' == 'B2:D3'
L446 grid.cell()["style"]["alignment"] == "center" → 'center' == 'center'
L447 grid.cell()["input"]["value"] == "表題" → '\u8868\u984c' == '\u8868\u984c'
L448 len(Merges(grid.sheet).cells_once((1, 2, 1, 3))) == 1 → 1 == 1
L449 "001" not in markdown(grid.table) and "=1+2" not in markdown(grid.table) → ('001' not in '||||||\n|--...||||\n||||||'
L451 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L453 len(grid.sheet["merges"]) == 1 → 1 == 1
L455 grid.active == (1, 1) → (1, 1) == (1, 1)
L457 grid.active == (1, 4) → (1, 4) == (1, 4)
L460 len(grid.sheet["merges"]) == 2 → 2 == 2
期待した例外 ValueError → C1:C4 は既存の結合範囲 B2:D3 と重複しています。先に結合を解除してください。
L466 grid.sheet == overlapped → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L469 Borders(grid.sheet).line(2, 2, "bottom") == red → {'line': 'das...r': '#d03030'} == {'line': 'das...r': '#d03030'}
L470 Borders(grid.sheet).line(1, 2, "bottom") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L473 len(grid.sheet["merges"]) == 1 → 1 == 1
L474 grid.cell()["input"]["value"] == "新表題" → '\u65b0\u8868\u984c' == '\u65b0\u8868\u984c'
L475 Borders(grid.sheet).line(1, 2, "bottom") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L476 Borders(grid.sheet).line(2, 2, "bottom") == red → {'line': 'das...r': '#d03030'} == {'line': 'das...r': '#d03030'}
L477 grid.cell(1, 2)["input"]["kind"] == "blank" → 'blank' == 'blank'
L481 len(grid.sheet["merges"]) == 3 → 3 == 3
L485 len(grid.sheet["merges"]) == 5 → 5 == 5
L488 len(grid.sheet["merges"]) == 4 → 4 == 4
期待した例外 ValueError → 数式・集計・グラフの参照を保護するため結合できません。
L498 grid.sheet == unchanged → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L690 grid.active == (0, 0) → (0, 0) == (0, 0)
期待した例外 ValueError → 結合の起点を表示してから変更してください。
L695 grid.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L697 grid.active == (1, 2) → (1, 2) == (1, 2)
L699 grid.active == (0, 0) → (0, 0) == (0, 0)
L701 grid.active == (2, 1) → (2, 1) == (2, 1)
L705 grid.active == (1, 1) → (1, 1) == (1, 1)
L706 grid.sheet["cells"][0]["input"]["value"] == "旧起点" → '\u65e7\u8d77\u70b9' == '\u65e7\u8d77\u70b9'
期待した例外 ValueError → 解除する結合範囲を選択してください。
期待した例外 ValueError → 結合するセルを2つ以上選択してください。
期待した例外 ValueError → 結合方法を確認してください。
L511 empty.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L514 empty.cell()["input"]["kind"] == "blank" → 'blank' == 'blank'
L515 empty.cell()["style"]["alignment"] == "center" → 'center' == 'center'
L517 empty.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
期待した例外 ValueError → 非表示または固定の境界をまたぐ結合は先に解除してください。
L524 empty.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
```

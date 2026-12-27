# 追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L74 g.active == (2, 1) → (2, 1) == (2, 1)
L77 dup not in {source, target} → 's5b25b8efa64a45619b4b9304dbbf2e1b' not in {'s7be3dc9dc56740ad9b24ae893798fe95', 'sheet'}
L78 g.cell(1, 1)["input"]["value"] == 10 → 10 == 10
L80 g.table["sheets"][0]["id"] == dup → 's5b25b8efa64...b9304dbbf2e1b' == 's5b25b8efa64...b9304dbbf2e1b'
L83 dup not in [s["id"] for s in layout.visible(g.table)] → 's5b25b8efa64a45619b4b9304dbbf2e1b' not in ['sheet', 's7be3dc9dc56740ad9b24ae893798fe95']
L84 g.table["initial_sheet"] != dup → 'sheet' != 's5b25b8efa64a45619b4b9304dbbf2e1b'
L90 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L92 dup in g.table["removed_sheets"] → 's5b25b8efa64a45619b4b9304dbbf2e1b' in ['s5b25b8efa64a45619b4b9304dbbf2e1b']
L94 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L96 dup in g.table["removed_sheets"] → 's5b25b8efa64a45619b4b9304dbbf2e1b' in ['s5b25b8efa64a45619b4b9304dbbf2e1b']
L105 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L110 g.table == before and len(g.undo_state) == undo_count → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L113 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L116 g.table == before and len(g.undo_state) == undo_count → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L123 small.cell() == {} and small.undo_state == [] → ({} == {}
L124 small.tab(-1) is False and small.active == (0, 0) → (False is False and (0, 0) == (0, 0)
L126 small.cell() == {} and small.undo_state == [] → ({} == {}
L132 small.cell()["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L133 small.cell(0, 1)["input"]["value"] == "残す" → '\u6b8b\u3059' == '\u6b8b\u3059'
L141 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L141 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L144 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L153 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L155 small.cell().get("style") is None → None is None
```

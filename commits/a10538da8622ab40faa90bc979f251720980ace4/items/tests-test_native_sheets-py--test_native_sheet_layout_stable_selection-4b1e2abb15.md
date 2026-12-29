# 追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L73 g.active == (2, 1) → (2, 1) == (2, 1)
L76 dup not in {source, target} → 's8b5fe2999c3d421ea3a61793a48f4b62' not in {'s7964052a76f64b7fb11912551f1c8ca0', 'sheet'}
L77 g.cell(1, 1)["input"]["value"] == 10 → 10 == 10
L79 g.table["sheets"][0]["id"] == dup → 's8b5fe2999c3...61793a48f4b62' == 's8b5fe2999c3...61793a48f4b62'
L82 dup not in [s["id"] for s in layout.visible(g.table)] → 's8b5fe2999c3d421ea3a61793a48f4b62' not in ['sheet', 's7964052a76f64b7fb11912551f1c8ca0']
L83 g.table["initial_sheet"] != dup → 'sheet' != 's8b5fe2999c3d421ea3a61793a48f4b62'
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
L89 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L91 dup in g.table["removed_sheets"] → 's8b5fe2999c3d421ea3a61793a48f4b62' in ['s8b5fe2999c3d421ea3a61793a48f4b62']
L93 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L95 dup in g.table["removed_sheets"] → 's8b5fe2999c3d421ea3a61793a48f4b62' in ['s8b5fe2999c3d421ea3a61793a48f4b62']
期待した例外 ValueError → 最後の可視シートは非表示にできません。
期待した例外 ValueError → 最後の可視シートは削除できません。
L104 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L109 g.table == before and len(g.undo_state) == undo_count → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
期待した例外 ValueError → シートを選択してください。
L112 g.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
期待した例外 ValueError → 参照元を解除してからシートを削除してください: 別文書
L115 g.table == before and len(g.undo_state) == undo_count → ({'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
期待した例外 InputValueError → 数式は=で始めてください。
L122 small.cell() == {} and small.undo_state == [] → ({} == {}
L123 small.tab(-1) is False and small.active == (0, 0) → (False is False and (0, 0) == (0, 0)
L125 small.cell() == {} and small.undo_state == [] → ({} == {}
L131 small.cell()["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L132 small.cell(0, 1)["input"]["value"] == "残す" → '\u6b8b\u3059' == '\u6b8b\u3059'
期待した例外 ValueError → 結合範囲の固定境界変更は先に結合を解除してください。
L140 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ValueError → 結合範囲の非表示は先に結合を解除してください。
L140 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ValueError → 結合範囲の内部に罫線を追加できません。
L143 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
期待した例外 ValueError → 範囲の端を確認してください。
L152 small.table == before → {'id': 'aaaaa...'c3'}], ...}]} == {'id': 'aaaaa...'c3'}], ...}]}
L154 small.cell().get("style") is None → None is None
期待した例外 ValueError → 同じセル数または一セル分の書式を選択してください。
期待した例外 ValueError → 一括書式を確認してください。
```

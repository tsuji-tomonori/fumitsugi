# 型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。

検査項目 `tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L794 grid.cell(1, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L795 grid.cell(2, 1)["input"] == {"kind": "text", "value": "=1+2"} → {'kind': 'tex...alue': '=1+2'} == {'kind': 'tex...alue': '=1+2'}
L796 "'=1+2" in tsv(literal) → "'=1+2" in "商品\t数量\r\nりんご\t001\r\n\t'=1+2\r\n"
L807 grid.cell(1, 4)["input"]["value"] == "001" → '001' == '001'
L808 grid.cell(1, 4)["style"]["bold"] → True
L809 Borders(grid.sheet).line(1, 4, "bottom") == navy → {'line': 'sol...r': '#223366'} == {'line': 'sol...r': '#223366'}
L814 grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["italic"] → ('001' == '001'
L816 grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["bold"] → ('001' == '001'
L819 grid.cell(1, 1)["input"]["kind"] == "blank" → 'blank' == 'blank'
L820 grid.cell(6, 1)["input"]["value"] == "001" → '001' == '001'
L822 grid.cell(1, 1)["input"]["value"] == "001" → '001' == '001'
L824 grid.cell(1, 1)["input"]["kind"] == "blank" → 'blank' == 'blank'
L832 grid.cell(11, 0)["input"]["value"] == 5 → 5 == 5
L834 not grid.cell(11, 0) → not {}
L839 grid.cell(10, 1)["input"]["value"] == "2024-02-29" → '2024-02-29' == '2024-02-29'
L840 grid.cell(11, 1)["input"]["value"] == "2024-03-01" → '2024-03-01' == '2024-03-01'
期待した例外 ValueError → 行列の範囲外です。
期待した例外 ValueError → コピーした範囲に検証済み数式がありません。
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L850 grid.sheet == stable → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 ValueError → 行列の範囲外です。
L850 grid.sheet == stable → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L850 grid.sheet == stable → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 ValueError → 一セルの入力は8,000文字以内です。
期待した例外 ValueError → タブ区切りの貼り付け形式を確認してください。
期待した例外 ValueError → 切り取り元が変化したか貼付方式が異なります。再度切り取ってください。
期待した例外 ValueError → 貼付方式を確認してください。
期待した例外 ValueError → 消去対象を選択してください。
期待した例外 ValueError → 連続入力する方向とセル数を指定してください。
L873 fresh.table == before → {'id': 'aaaaa...'c6'}], ...}]} == {'id': 'aaaaa...'c6'}], ...}]}
L879 [fresh.cell(0, c)["input"]["value"] for c in range(4)] == [9, 11, 13, 15] → [9, 11, 13, 15] == [9, 11, 13, 15]
L881 not fresh.cell(0, 2) → not {}
期待した例外 ValueError → 連続入力は数値または日付の範囲を選択してください。複製も選べます。
L887 fresh.table == before → {'id': 'aaaaa...'c6'}], ...}]} == {'id': 'aaaaa...'c6'}], ...}]}
期待した例外 ValueError → 数値の保存範囲を超えます。
L893 fresh.table == before → {'id': 'aaaaa...'c6'}], ...}]} == {'id': 'aaaaa...'c6'}], ...}]}
期待した例外 ValueError → 参照を伴う切り取りの転置は未対応です。
L904 fresh.table == before → {'id': 'aaaaa...'c6'}], ...}]} == {'id': 'aaaaa...'c6'}], ...}]}
```

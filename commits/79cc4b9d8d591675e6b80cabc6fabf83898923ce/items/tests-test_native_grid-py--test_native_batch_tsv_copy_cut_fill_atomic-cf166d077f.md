# 型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。

検査項目 `tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L442 grid.cell(1, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L443 grid.cell(2, 1)["input"] == {"kind": "text", "value": "=1+2"} → {'kind': 'tex...alue': '=1+2'} == {'kind': 'tex...alue': '=1+2'}
L444 "'=1+2" in tsv(literal) → "'=1+2" in "商品\t数量\r\nりんご\t001\r\n\t'=1+2\r\n"
L455 grid.cell(1, 4)["input"]["value"] == "001" → '001' == '001'
L456 grid.cell(1, 4)["style"]["bold"] → True
L457 Borders(grid.sheet).line(1, 4, "bottom") == navy → {'line': 'sol...r': '#223366'} == {'line': 'sol...r': '#223366'}
L462 grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["italic"] → ('001' == '001'
L464 grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["bold"] → ('001' == '001'
L467 grid.cell(1, 1)["input"]["kind"] == "blank" → 'blank' == 'blank'
L468 grid.cell(6, 1)["input"]["value"] == "001" → '001' == '001'
L470 grid.cell(1, 1)["input"]["value"] == "001" → '001' == '001'
L472 grid.cell(1, 1)["input"]["kind"] == "blank" → 'blank' == 'blank'
L480 grid.cell(11, 0)["input"]["value"] == 5 → 5 == 5
L482 not grid.cell(11, 0) → not {}
L487 grid.cell(10, 1)["input"]["value"] == "2024-02-29" → '2024-02-29' == '2024-02-29'
L488 grid.cell(11, 1)["input"]["value"] == "2024-03-01" → '2024-03-01' == '2024-03-01'
期待した例外 ValueError → 行列の範囲外です。
期待した例外 ValueError → コピーした範囲に検証済み数式がありません。
期待した例外 ValueError → 行列の範囲外です。
L497 grid.sheet == stable → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 ValueError → 一セルの入力は8,000文字以内です。
期待した例外 ValueError → タブ区切りの貼り付け形式を確認してください。
```

# 密な台帳・疎な台帳・長文の先頭を編集し、表示範囲の移動、再集計と全ページの再組版を、初回表示・保存・再読込と分けて比較できる。

検査項目 `tests/test_office_capacity.py::test_office_458_2_performance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L139 office_capacity.measured(data) == data["summary"] and data["prices"] == office_capacity.PRICES → ({'dense.xlsx'...667e-05, ...}} == {'dense.xlsx'...667e-05, ...}}
L141 browser["warmup"] == engine["warmup"] == 2 and browser["language"] == "ja-JP" → (2 == 2 and 'ja-JP' == 'ja-JP'
L144 data["summary"][name]["status"] == "達成" → '\u9054\u6210' == '\u9054\u6210'
L145 client["input_target_met"] and model["calculation_target_met"] → (True and True)
L146 0 < model["peak_kib_process"] < 1024 * 1024 → 595128 < (1024 * 1024)
L147 model["stored_bytes"] <= opc.LIMITS["bytes"] and model["expanded"] <= opc.LIMITS["expanded"] → (877354 <= 3000000 and 7016522 <= 24000000)
L148 0 < min(client["open_ms"], client["save_ms"], client["reload_ms"]) → 0 < 2415
L150 (
                model["cells"] == cells
                and model["sheets"] == 3
                and model["formulas"] == 10002
                and model["charts"] == 1
            ) → (200004 == 200004 and 3 == 3 and 10002 == 10002 and 1 == 1)
L156 model["total"] == sum(range(2, 10002)) + 32 and (client["shown"], client["lastShown"]) == (
                160,
                40,
            ) → (50015032 == (50015000 + 32) and (160, 40) == (160, 40)
L144 data["summary"][name]["status"] == "達成" → '\u9054\u6210' == '\u9054\u6210'
L145 client["input_target_met"] and model["calculation_target_met"] → (True and True)
L146 0 < model["peak_kib_process"] < 1024 * 1024 → 154700 < (1024 * 1024)
L147 model["stored_bytes"] <= opc.LIMITS["bytes"] and model["expanded"] <= opc.LIMITS["expanded"] → (158049 <= 3000000 and 935699 <= 24000000)
L148 0 < min(client["open_ms"], client["save_ms"], client["reload_ms"]) → 0 < 760
L150 (
                model["cells"] == cells
                and model["sheets"] == 3
                and model["formulas"] == 10002
                and model["charts"] == 1
            ) → (20004 == 20004 and 3 == 3 and 10002 == 10002 and 1 == 1)
L156 model["total"] == sum(range(2, 10002)) + 32 and (client["shown"], client["lastShown"]) == (
                160,
                40,
            ) → (50015032 == (50015000 + 32) and (160, 40) == (160, 40)
L144 data["summary"][name]["status"] == "達成" → '\u9054\u6210' == '\u9054\u6210'
L145 client["input_target_met"] and model["calculation_target_met"] → (True and True)
L146 0 < model["peak_kib_process"] < 1024 * 1024 → 124760 < (1024 * 1024)
L147 model["stored_bytes"] <= opc.LIMITS["bytes"] and model["expanded"] <= opc.LIMITS["expanded"] → (54545 <= 3000000 and 1027534 <= 24000000)
L148 0 < min(client["open_ms"], client["save_ms"], client["reload_ms"]) → 0 < 446
L161 (model["composed_pages"], model["pages"], model["tables"], model["images"]) == (
                100,
                100,
                10,
                20,
            ) → (100, 100, 10, 20) == (100, 100, 10, 20)
L167 (client["shown"], client["lastShown"]) == (60, 10) → (60, 10) == (60, 10)
L176 len(measured["samples"]) == 1 and not measured["calculation_target_met"] → (1 == 1 and not False)
L176 len(measured["samples"]) == 1 and not measured["calculation_target_met"] → (1 == 1 and not False)
L176 len(measured["samples"]) == 1 and not measured["calculation_target_met"] → (1 == 1 and not False)
L179 office_capacity.measured(data)["dense.xlsx"]["status"] == "未達" → '\u672a\u9054' == '\u672a\u9054'
L181 office_capacity.measured(data)["pages.docx"] == {"status": "失敗"} → {'status': '失敗'} == {'status': '失敗'}
期待した例外 ValueError → 計測の対象、回数またはp95が一致しません。
```

# 罫線・色・集計・グラフ・印刷の入力誤りを対象欄に結び付け、訂正前の元値と公開版を変更しない。

検査項目 `tests/architecture/test_input_inventory.py::test_native_style_chart_print_action_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
L1279 border_value("solid", 1, "#223366")["width"] == 1 → 1 == 1
L1280 border_value("solid", 6, "#223366")["width"] == 6 → 6 == 6
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'foreground' == 'foreground'
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'foreground' == 'foreground'
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'foreground' == 'foreground'
L1289 validate_style({field: "#223366"}) == {field: "#223366"} → {'foreground': '#223366'} == {'foreground': '#223366'}
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'background' == 'background'
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'background' == 'background'
期待した例外 ValueError → 書式の値を確認してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
L1288 error.value.field == field → 'background' == 'background'
L1289 validate_style({field: "#223366"}) == {field: "#223366"} → {'background': '#223366'} == {'background': '#223366'}
期待した例外 RuleFormatSelectionError → 条件に適用する書式を指定してください。
期待した例外 ChartInputError → グラフの寸法を確認してください。
L1315 error.value.field == default → 'width' == 'width'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → グラフの寸法を確認してください。
L1315 error.value.field == default → 'height' == 'height'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
L1315 error.value.field == default → 'title' == 'title'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
L1315 error.value.field == default → 'alt' == 'alt'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
L1315 error.value.field == default → 'unit' == 'unit'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
L1315 error.value.field == default → 'x_label' == 'x_label'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
L1315 error.value.field == default → 'y_label' == 'y_label'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 数値X軸の範囲指定は散布図で利用できます。
L1315 error.value.field == default → 'x_min' == 'x_min'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 数値X軸の範囲指定は散布図で利用できます。
L1315 error.value.field == default → 'x_max' == 'x_max'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 軸範囲の下限・上限を確認してください。
L1315 error.value.field == default → 'y_min' == 'y_min'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 軸範囲の下限・上限を確認してください。
L1315 error.value.field == default → 'y_max' == 'y_max'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 軸範囲の下限・上限を確認してください。
L1315 error.value.field == default → 'y_max' == 'y_max'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 項目・系列には別の参照を指定してください。
L1315 error.value.field == default → 'category' == 'category'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 系列の参照が重複しています。
L1315 error.value.field == default → 'series-1' == 'series-1'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 円グラフに数値軸範囲は指定できません。
L1315 error.value.field == default → 'y_max' == 'y_max'
L1316 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ChartInputError → 円グラフは1系列を指定してください。
L1320 error.value.field == "series-1" → 'series-1' == 'series-1'
L1323 book == original → {'format_vers...8ed51c62a8'}]} == {'format_vers...8ed51c62a8'}]}
期待した例外 ExportColumnsError → 出力対象列を範囲内から指定してください。
期待した例外 ExportColumnsError → 出力対象列を範囲内から指定してください。
期待した例外 ExportColumnsError → 出力対象列を範囲内から指定してください。
期待した例外 PrintInputError → 用紙・向き・余白5〜30mm・横幅・見出しを確認してください。
L1343 error.value.field == field and projected == original → ('margin' == 'margin'
期待した例外 PrintInputError → 用紙・向き・余白5〜30mm・横幅・見出しを確認してください。
L1343 error.value.field == field and projected == original → ('margin' == 'margin'
期待した例外 PrintInputError → 用紙・向き・余白5〜30mm・横幅・見出しを確認してください。
L1343 error.value.field == field and projected == original → ('margin' == 'margin'
期待した例外 PrintInputError → 用紙・向き・余白5〜30mm・横幅・見出しを確認してください。
L1343 error.value.field == field and projected == original → ('margin' == 'margin'
期待した例外 PrintInputError → 改ページは出力順の2行目以降を重複なく指定してください。
L1343 error.value.field == field and projected == original → ('breaks' == 'breaks'
期待した例外 PrintInputError → 改ページは出力順の2行目以降を重複なく指定してください。
L1343 error.value.field == field and projected == original → ('breaks' == 'breaks'
期待した例外 PrintInputError → 改ページは出力順の2行目以降を重複なく指定してください。
L1343 error.value.field == field and projected == original → ('breaks' == 'breaks'
期待した例外 PrintInputError → 改ページは出力順の2行目以降を重複なく指定してください。
L1343 error.value.field == field and projected == original → ('breaks' == 'breaks'
期待した例外 PrintInputError → 結合セルを横切る改ページは指定できません。
L1347 error.value.field == "breaks" → 'breaks' == 'breaks'
期待した例外 ValueError → 用紙の横幅を超えます。横向き・大きな用紙または横幅に合わせるを指定してください。
L1350 not isinstance(error.value, export.PrintInputError) → not False
L1351 export.print_pages(projected, "A4", "portrait", 30, True, [3], False)["margin"] == 30 → 30 == 30
L1352 projected == original → {'table': '出力... 'sheet', ...} == {'table': '出力... 'sheet', ...}
L1363 all(script.count(marker) == 1 for marker in markers) → True
L1363 all(script.count(marker) == 1 for marker in markers) → True
L1363 all(script.count(marker) == 1 for marker in markers) → True
L1363 all(script.count(marker) == 1 for marker in markers) → True
L1363 all(script.count(marker) == 1 for marker in markers) → True
L1363 all(script.count(marker) == 1 for marker in markers) → True
```

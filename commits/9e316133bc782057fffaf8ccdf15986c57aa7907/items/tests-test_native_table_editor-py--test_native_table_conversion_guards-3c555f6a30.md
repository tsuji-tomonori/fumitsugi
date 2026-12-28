# コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。

検査項目 `tests/test_native_table_editor.py::test_native_table_conversion_guards`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L82 candidates("```md\n" + TABLE + "\n```") == [] → [] == []
L83 candidates(TABLE + "\n|列|ずれ|") == [] → [] == []
期待した例外 ValueError → 本文が変化しました。表を選び直してください。
期待した例外 ValueError → 表の位置が不足・重複しています。表の移動・削除は専用操作を使ってください。
期待した例外 ValueError → 表の位置が不足・重複しています。表の移動・削除は専用操作を使ってください。
期待した例外 ValueError → 別文書または重複した表です。
期待した例外 ValueError → 表計算の版または文書が異なります。再取得してください。
期待した例外 ValueError → コードブロックの外に表を置いてください。
L102 line_insert("", 0, table["id"]) == "## 概要\n" + marker(table["id"]) → '## \u6982\u8...2886b10b4e-->' == '## \u6982\u8...2886b10b4e-->'
期待した例外 ValueError → 挿入位置を確認してください。
期待した例外 ValueError → 挿入位置を確認してください。
期待した例外 ValueError → Markdown表の途中には別の表を挿入できません。
期待した例外 ValueError → コードブロックの外に表を置いてください。
L111 split_cells("missing pipes") == [] → [] == []
L112 split_cells(r"|A\x|B|") == [r"A\x", "B"] → ['A\\x', 'B'] == ['A\\x', 'B']
L113 split_cells("|dangling\\|") == [] → [] == []
L114 collect("## 通常\n本文", None, DOC) is None → None is None
期待した例外 ValueError → 対応する表がありません。表計算の編集画面で再取得してください。
期待した例外 ValueError → 数値列は表の列範囲内で指定してください。
期待した例外 ValueError → 表名を入力してください。
期待した例外 ValueError → 表名は200文字以内で入力してください。
L123 new_table(DOC, "😀" * 200, 1, 1)["name"] == "😀" * 200 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 行数は1〜1000行です。
期待した例外 ValueError → 行数は1〜1000行です。
期待した例外 ValueError → 列数は1〜100列です。
期待した例外 ValueError → 列数は1〜100列です。
L131 len(maximum["rows"]) == 1000 and len(maximum["columns"]) == 100 → (1000 == 1000 and 100 == 100)
L138 len(candidates(source(1000, 1))[0]["rows"]) == 1000 → 1000 == 1000
L139 not candidates(source(1001, 1)) → not []
L140 len(candidates(source(1, 100))[0]["rows"][0]) == 100 → 100 == 100
L141 not candidates(source(1, 101)) → not []
L143 len(valid["sheets"][0]["cells"]) == 5000 → 5000 == 5000
期待した例外 ValueError → 1シートのセル数は5,000個以内にしてください。
期待した例外 ValueError → セルの文字列は8,000文字以内にしてください。
L150 valid_text["sheets"][0]["cells"][0]["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
````

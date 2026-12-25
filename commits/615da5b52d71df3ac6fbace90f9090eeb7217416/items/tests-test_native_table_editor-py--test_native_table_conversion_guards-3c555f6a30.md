# コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。

検査項目 `tests/test_native_table_editor.py::test_native_table_conversion_guards`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L74 candidates("```md\n" + TABLE + "\n```") == [] → [] == []
L75 candidates(TABLE + "\n|列|ずれ|") == [] → [] == []
L98 new_table(DOC, "😀" * 200, 1, 1)["name"] == "😀" * 200 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L106 len(maximum["rows"]) == 1000 and len(maximum["columns"]) == 100 → (1000 == 1000 and 100 == 100)
L113 len(candidates(source(1000, 1))[0]["rows"]) == 1000 → 1000 == 1000
L114 not candidates(source(1001, 1)) → not []
L115 len(candidates(source(1, 100))[0]["rows"][0]) == 100 → 100 == 100
L116 not candidates(source(1, 101)) → not []
L118 len(valid["sheets"][0]["cells"]) == 5000 → 5000 == 5000
L125 valid_text["sheets"][0]["cells"][0]["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
````

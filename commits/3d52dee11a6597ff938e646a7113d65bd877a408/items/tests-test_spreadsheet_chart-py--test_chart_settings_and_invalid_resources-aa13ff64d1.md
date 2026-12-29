# 色・軸・サイズ・参照・系列数・データなしを検証し、誤った値を図形として表示しない。

検査項目 `tests/test_spreadsheet_chart.py::test_chart_settings_and_invalid_resources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → グラフの種類・読取方向・対象を確認してください。
期待した例外 ValueError → グラフの種類・読取方向・対象を確認してください。
期待した例外 ValueError → グラフの元範囲を一つ指定してください。
期待した例外 ValueError → タイトルと代替説明を入力してください。
期待した例外 ChartInputError → タイトル・代替説明・軸名・単位の文字数を確認してください。
期待した例外 ChartInputError → グラフの寸法を確認してください。
期待した例外 ValueError → 系列は1〜6件です。
期待した例外 ValueError → 系列の名前と参照列を指定してください。
期待した例外 ValueError → 系列の色・線種・マーカーを確認してください。
期待した例外 ChartInputError → 系列の参照が重複しています。
期待した例外 ValueError → 項目またはX軸を指定してください。
期待した例外 ChartInputError → 項目・系列には別の参照を指定してください。
期待した例外 ChartInputError → 数値X軸の範囲指定は散布図で利用できます。
期待した例外 ChartInputError → 円グラフに数値軸範囲は指定できません。
期待した例外 ChartInputError → 軸範囲の下限・上限を確認してください。
期待した例外 ChartInputError → 円グラフは1系列を指定してください。
L205 charts.observation(book, conf | {"table": book["document"] + "/missing"})["error"] → '元の表が削除されています。'
L206 charts.observation(book, conf | {"sheet": "missing"})["error"] → '元シートが削除されています。'
L207 charts.observation(book, conf | {"pivot": "missing"})["error"] → '元のピボットを確認してください。'
L208 charts.observation(book, conf | {"category": "missing"})["error"] → '参照列・行・集計系列が見つかりません。'
L209 charts.observation(book, conf | {"y_max": 1})["error"] → '軸範囲に収まらない値があります。範囲を広げてください。'
L212 charts.observation(book, conf)["error"] → 'グラフの点数が1,000を超えました。範囲を絞ってください。'
```

# 閲覧操作の許可・失効後の拒否を同一版の取得、実SQL、確定行に結び付け、欠測・誤更新・漏えいを拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_reader_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L526 query_shape("workspace=false&revision=" + "a" * 32) == QUERY → 'revision=<re...rkspace=false' == 'revision=<re...rkspace=false'
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
L560 "404|0件・本文漏えいなし" in output and "200|1件・内容一致" in output → ('404|0件・本文漏えいなし' in '\n## 添付取得と閲覧承認取消後の画面・通信・確定状態（QA-111）\n\n同じ画面・同じ文書版の添付取得を、閲覧承認の取消前後で比較する。合成ブラウザーと実HTTP、SQLite確定文書・版・本文の独立読出しを照合。\n\n| ...} revision=<revision>&workspace=false|404|0件・本文漏えいなし|不変|\n明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。' and '200|1件・内容一致' in '\n## 添付取得と閲覧承認取消後の画面・通信・確定状態（QA-111）\n\n同じ画面・同じ文書版の添付取得を、閲覧承認の取消前後で比較する。合成ブラウザーと実HTTP、SQLite確定文書・版・本文の独立読出しを照合。\n\n|
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 閲覧操作のダウンロード結果が異なります。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
```

# 同名添付の公開切替前後・古い画面・再読込・承認取消で、取得版、応答本文、実SQLと確定行を照合する。

検査項目 `tests/architecture/test_screen_routes99.py::test_reader_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L532 query_shape("workspace=false&revision=" + "a" * 32) == QUERY → 'revision=<re...rkspace=false' == 'revision=<re...rkspace=false'
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
期待した例外 ValueError → 添付操作の照会条件が不一致です。
L580 "404|0件・本文漏えいなし" in output and "200|1件・内容一致" in output → ('404|0件・本文漏えいなし' in '\n## 添付取得の公開版切替と閲覧承認取消後の画面・通信・確定状態（QA-111）\n\n同名・異なる内容の添付を持つ2版を用い、承認前の旧版、公開切替直後の旧画面、再読込後の新版、閲覧承認取消後を比較する。合成ブラウザー・実HTT...} revision=<revision>&workspace=false|404|0件・本文漏えいなし|不変|\n明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。' and '200|1件・内容一致' in '\n## 添付取得の公開版切替と閲覧承認取消後の画面・通信・確定状態（QA-111）\n\n同名・異なる内容の添付を持つ2版を用い、承認前の旧版、公開切替直後の旧画面、再読込後の新版、閲覧承認取消後を比較する。合成ブラウザー・実HT
期待した例外 ValueError → 閲覧操作の検査が欠落または重複しています。
期待した例外 ValueError → 添付取得の旧版・新版を区別できません。
期待した例外 ValueError → 添付取得の旧版・新版を区別できません。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 添付取得による確定物理行が不一致です。
期待した例外 ValueError → 閲覧操作のダウンロード結果が異なります。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 閲覧操作に別画面または業務更新が混入しています。
期待した例外 ValueError → 添付取得の通信区間に欠測または余分な通信があります。
期待した例外 ValueError → 閲覧操作のダウンロード結果が異なります。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 添付取得による確定物理行が不一致です。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
期待した例外 ValueError → 閲覧操作の保存先または版の検証が不足しています。
```

# レビュー規程の承認・引用拒否/確定・同版判定再現・資格拒否の区間と確定行を欠測や誤更新から守る。

検査項目 `tests/architecture/test_screen_routes99.py::test_review_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1597 query_shape("") == "" and query_shape("catalog=true") == "catalog=true" → ('' == '' and 'catalog=true' == 'catalog=true'
期待した例外 ValueError → レビュー画面の照会条件が未登録です。
L1617 "QA-318" in report and "誤引用のUPDATE group" in report → ('QA-318' in '\n## レビュー規程・引用・判定再現（QA-318）\n\n合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。\n誤引用のUPDAT...lay318|reviews|GET /api/reviews/{key} 200  ×1|不変|\n|review-replay-denied318|reviews|GET /api/reviews/{key} 403  ×1|不変|' and '誤引用のUPDATE group' in '\n## レビュー規程・引用・判定再現（QA-318）\n\n合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。\n誤引用のUPDAT..
L1618 "review-replay-denied318" in report and "403" in report → ('review-replay-denied318' in '\n## レビュー規程・引用・判定再現（QA-318）\n\n合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。\n誤引用のUPDAT...lay318|reviews|GET /api/reviews/{key} 200  ×1|不変|\n|review-replay-denied318|reviews|GET /api/reviews/{key} 403  ×1|不変|' and '403' in '\n## レビュー規程・引用・判定再現（QA-318）\n\n合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。\n誤引用のUPD
L1619 "review-rejected318" in report and delta_for("review-rejected318") == [] → ('review-rejected318' in '\n## レビュー規程・引用・判定再現（QA-318）\n\n合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。\n誤引用のUPDAT...lay318|reviews|GET /api/reviews/{key} 200  ×1|不変|\n|review-replay-denied318|reviews|GET /api/reviews/{key} 403  ×1|不変|' and [] == []
期待した例外 ValueError → レビュー区間が欠落または重複しています。
期待した例外 ValueError → レビュー区間が欠落または重複しています。
期待した例外 ValueError → レビュー確定行または読戻しが不一致です。
期待した例外 ValueError → レビュー確定行または読戻しが不一致です。
期待した例外 ValueError → レビュー確定行または読戻しが不一致です。
期待した例外 ValueError → レビュー確定行または読戻しが不一致です。
期待した例外 ValueError → レビュー区間の全通信が不一致です。
期待した例外 ValueError → レビュー区間の全通信が不一致です。
期待した例外 ValueError → レビュー区間の全通信が不一致です。
期待した例外 ValueError → レビュー画面起点が不一致です。
期待した例外 ValueError → レビュー読込に更新SQLが混在しています。
期待した例外 ValueError → レビュー実行SQL更新が不一致です。
期待した例外 ValueError → レビュー実SQL読取りが不足しています。
期待した例外 ValueError → レビュー実行SQL更新が不一致です。
```

# 本人履歴から受付・再送・競合拒否・引継・回答・本人確認の区間と確定物理行を欠測や誤更新から守る。

検査項目 `tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1733 all(query_shape(q) == q for q in ("", "catalog=true", "scope=self", "workspace=true")) → True
期待した例外 ValueError → 履歴問い合わせ画面の照会条件が未登録です。
L1753 "QA-332" in report and "再送・旧世代の拒否" in report → ('QA-332' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|' and '再送・旧世代の拒否' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|acti
L1754 "inquiry-stale332" in report and "409" in report → ('inquiry-stale332' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|' and '409' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|
L1755 SCREENS["inquiry-reader-board332"] == "notices" → 'notices' == 'notices'
L1756 "|inquiry-reader-board332|notices|" in report → '|inquiry-reader-board332|notices|' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|'
L1757 "inquiry-stale332" in report and delta_for("inquiry-stale332") == [] → ('inquiry-stale332' in '\n## 本人履歴・問い合わせ受付・回答完了（QA-332）\n\n本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。\n再送・旧世代の拒否は確...2|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|' and [] == []
期待した例外 ValueError → 履歴問い合わせ区間が欠落または重複しています。
期待した例外 ValueError → 履歴問い合わせ区間が欠落または重複しています。
期待した例外 ValueError → 履歴問い合わせ確定行または読戻しが不一致です。
期待した例外 ValueError → 履歴問い合わせ確定行または読戻しが不一致です。
期待した例外 ValueError → 履歴問い合わせ確定行または読戻しが不一致です。
期待した例外 ValueError → 履歴問い合わせ確定行または読戻しが不一致です。
期待した例外 ValueError → 履歴問い合わせ区間の全通信が不一致です。
期待した例外 ValueError → 履歴問い合わせ区間の全通信が不一致です。
期待した例外 ValueError → 履歴問い合わせ区間の全通信が不一致です。
期待した例外 ValueError → 履歴問い合わせ画面起点が不一致です。
期待した例外 ValueError → 履歴問い合わせ画面起点が不一致です。
期待した例外 ValueError → 履歴問い合わせ読込に更新SQLが混在しています。
期待した例外 ValueError → 履歴問い合わせ実行SQL更新が不一致です。
期待した例外 ValueError → 履歴問い合わせ実SQL読取りが不足しています。
期待した例外 ValueError → 履歴問い合わせ実行SQL更新が不一致です。
```

# 作業版・閲覧状況のページ、作成復帰、整形原文の各業務案内と実追試の同時欠落や誤リンクを拒む。

検査項目 `tests/architecture/test_portal.py::test_recent_product_guide_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2261 len(RECENT_PRODUCT_STEPS) == 29 → 29 == 29
L2262 {row[1] for row in RECENT_PRODUCT_STEPS} == {
        "ACCESS-035",
        "QA-133",
        "QA-134",
        "QA-141",
        "UI-053",
        "UI-054",
        "UI-055",
    } → {'ACCESS-035'...'UI-054', ...} == {'ACCESS-035'...'UI-054', ...}
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-publication-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-share-access-task
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-page-return
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-workspace-pending-first
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-metrics-page-bounded
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-uncertain
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-known-retry
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-create-recovery-denied
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-ime-cancel
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-structure-tools
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-table-row
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。100-rich-raw-preserved
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-list-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-table-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-ambiguous-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-code-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-blockquote-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。157-quote-attachment-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。160-external-citation-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
```

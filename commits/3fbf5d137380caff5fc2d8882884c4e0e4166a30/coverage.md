# パッケージ別カバレッジ

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 1914 / 1975 | 96.91％ | 90％ |
| backend | C1（分岐） | 532 / 582 | 91.41％ | 85％ |
| database | C0（行） | 134 / 134 | 100.00％ | 90％ |
| database | C1（分岐） | 37 / 38 | 97.37％ | 85％ |
| agent | C0（行） | 157 / 158 | 99.37％ | 90％ |
| agent | C1（分岐） | 55 / 56 | 98.21％ | 85％ |
| model | C0（行） | 12 / 12 | 100.00％ | 90％ |
| model | C1（分岐） | 4 / 4 | 100.00％ | 85％ |
| infra | C0（行） | 117 / 120 | 97.50％ | 90％ |
| infra | C1（分岐） | 13 / 14 | 92.86％ | 85％ |

## CPython全体の追加観測（全体下限の対象外）

- frontend/ covered_lines 413 / 3782 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- frontend/ covered_branches 179 / 1498 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- tools/ covered_lines 4592 / 6148 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）
- tools/ covered_branches 1980 / 2640 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py` | 5 / 5 | 分岐なし |
| `packages/agent/src/embeddings.py` | 72 / 72 | 24 / 24 |
| `packages/agent/src/retrieval.py` | 64 / 65 | 23 / 24 |
| `packages/agent/src/semantic.py` | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py` | 105 / 105 | 40 / 42 |
| `packages/backend/src/api.py` | 271 / 282 | 28 / 30 |
| `packages/backend/src/browser_session.py` | 44 / 44 | 12 / 12 |
| `packages/backend/src/cover_image.py` | 68 / 77 | 27 / 36 |
| `packages/backend/src/directory.py` | 73 / 74 | 21 / 22 |
| `packages/backend/src/errors.py` | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py` | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py` | 218 / 218 | 73 / 74 |
| `packages/backend/src/insights.py` | 50 / 52 | 19 / 20 |
| `packages/backend/src/messages.py` | 54 / 54 | 32 / 32 |
| `packages/backend/src/operations.py` | 67 / 67 | 20 / 20 |
| `packages/backend/src/organization_changes.py` | 87 / 87 | 21 / 22 |
| `packages/backend/src/outbox.py` | 34 / 36 | 12 / 12 |
| `packages/backend/src/publication_review_data.py` | 25 / 25 | 12 / 12 |
| `packages/backend/src/responses/common.py` | 5 / 5 | 分岐なし |
| `packages/backend/src/responses/documents.py` | 30 / 30 | 分岐なし |
| `packages/backend/src/responses/governance.py` | 19 / 19 | 分岐なし |
| `packages/backend/src/responses/knowledge.py` | 7 / 7 | 分岐なし |
| `packages/backend/src/responses/permissions.py` | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py` | 22 / 22 | 12 / 12 |
| `packages/backend/src/reviews.py` | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py` | 104 / 104 | 16 / 16 |
| `packages/backend/src/verification_cleanup.py` | 34 / 64 | 18 / 40 |
| `packages/backend/src/wiki.py` | 402 / 408 | 134 / 144 |
| `packages/backend/src/worker.py` | 44 / 44 | 11 / 12 |
| `packages/database/src/store.py` | 134 / 134 | 37 / 38 |
| `packages/frontend/src/web_app/app.py` | 0 / 556 | 0 / 250 |
| `packages/frontend/src/web_app/attachment_download.py` | 17 / 17 | 1 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py` | 126 / 127 | 71 / 76 |
| `packages/frontend/src/web_app/governance_ui.py` | 0 / 124 | 0 / 32 |
| `packages/frontend/src/web_app/guide.py` | 1 / 1 | 分岐なし |
| `packages/frontend/src/web_app/intake_ui.py` | 0 / 182 | 0 / 48 |
| `packages/frontend/src/web_app/markdown_import.py` | 130 / 131 | 73 / 74 |
| `packages/frontend/src/web_app/navigation.py` | 70 / 73 | 19 / 22 |
| `packages/frontend/src/web_app/organization_inputs.py` | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/publication_review.py` | 0 / 49 | 0 / 24 |
| `packages/frontend/src/web_app/reader.py` | 0 / 177 | 0 / 52 |
| `packages/frontend/src/web_app/reader_ai.py` | 0 / 121 | 0 / 44 |
| `packages/frontend/src/web_app/reader_state.py` | 0 / 11 | 0 / 6 |
| `packages/frontend/src/web_app/review_ui.py` | 0 / 109 | 0 / 40 |
| `packages/frontend/src/web_app/rich_editor.py` | 0 / 394 | 0 / 166 |
| `packages/frontend/src/web_app/session.py` | 42 / 106 | 5 / 34 |
| `packages/frontend/src/web_app/shell.py` | 0 / 212 | 0 / 62 |
| `packages/frontend/src/web_app/ui.py` | 0 / 584 | 0 / 286 |
| `packages/frontend/src/web_app/workspace.py` | 0 / 781 | 0 / 270 |
| `packages/infra/app.py` | 117 / 120 | 13 / 14 |
| `packages/model/encoder/handler.py` | 0 / 29 | 0 / 4 |
| `packages/model/src/decision.py` | 12 / 12 | 4 / 4 |
| `packages/tools/build_encoder.py` | 9 / 22 | 1 / 8 |
| `packages/tools/build_frontend.py` | 83 / 151 | 20 / 52 |
| `packages/tools/build_lambda.py` | 55 / 55 | 22 / 22 |
| `packages/tools/ci/acceptance_verdict.py` | 33 / 43 | 9 / 12 |
| `packages/tools/ci/alias_history.py` | 36 / 72 | 17 / 28 |
| `packages/tools/ci/artifact_source.py` | 50 / 79 | 21 / 32 |
| `packages/tools/ci/assurance.py` | 30 / 51 | 12 / 20 |
| `packages/tools/ci/auth_smoke.py` | 24 / 26 | 2 / 4 |
| `packages/tools/ci/browser_coverage.py` | 80 / 151 | 25 / 52 |
| `packages/tools/ci/browser_download.py` | 84 / 85 | 42 / 44 |
| `packages/tools/ci/browser_runs.py` | 41 / 65 | 10 / 18 |
| `packages/tools/ci/browser_trace.py` | 73 / 76 | 27 / 30 |
| `packages/tools/ci/capacity.py` | 68 / 71 | 41 / 44 |
| `packages/tools/ci/check_text.py` | 0 / 48 | 0 / 24 |
| `packages/tools/ci/cognito/index.py` | 21 / 22 | 7 / 8 |
| `packages/tools/ci/dependencies.py` | 173 / 185 | 63 / 74 |
| `packages/tools/ci/design_check.py` | 26 / 43 | 6 / 12 |
| `packages/tools/ci/formal_scope.py` | 17 / 19 | 7 / 12 |
| `packages/tools/ci/gates.py` | 77 / 114 | 48 / 66 |
| `packages/tools/ci/guide_images.py` | 24 / 44 | 9 / 14 |
| `packages/tools/ci/history.py` | 439 / 482 | 185 / 228 |
| `packages/tools/ci/incident.py` | 14 / 23 | 5 / 6 |
| `packages/tools/ci/lifecycle.py` | 19 / 57 | 3 / 6 |
| `packages/tools/ci/monthly.py` | 38 / 44 | 13 / 18 |
| `packages/tools/ci/objectives.py` | 36 / 40 | 18 / 22 |
| `packages/tools/ci/production_receipt.py` | 18 / 22 | 4 / 6 |
| `packages/tools/ci/provenance.py` | 132 / 178 | 54 / 76 |
| `packages/tools/ci/quint_checks.py` | 18 / 47 | 7 / 16 |
| `packages/tools/ci/reachability.py` | 62 / 76 | 28 / 38 |
| `packages/tools/ci/recover_evidence.py` | 43 / 55 | 19 / 28 |
| `packages/tools/ci/registry.py` | 32 / 34 | 14 / 16 |
| `packages/tools/ci/release.py` | 14 / 30 | 4 / 12 |
| `packages/tools/ci/requirements.py` | 23 / 33 | 9 / 18 |
| `packages/tools/ci/rollout.py` | 11 / 27 | 1 / 6 |
| `packages/tools/ci/sanitize_evidence.py` | 23 / 26 | 13 / 16 |
| `packages/tools/ci/screen_privacy.py` | 19 / 19 | 9 / 10 |
| `packages/tools/ci/source_policy.py` | 77 / 79 | 48 / 52 |
| `packages/tools/ci/suite_layout.py` | 14 / 14 | 8 / 8 |
| `packages/tools/design_docs.py` | 119 / 124 | 54 / 58 |
| `packages/tools/log_inventory.py` | 80 / 85 | 34 / 40 |
| `packages/tools/testing/audit_scale.py` | 28 / 37 | 4 / 8 |
| `packages/tools/testing/authorization_cases.py` | 24 / 39 | 10 / 16 |
| `packages/tools/testing/browser_actions.py` | 39 / 57 | 19 / 26 |
| `packages/tools/testing/browser_contract.py` | 42 / 112 | 17 / 44 |
| `packages/tools/testing/cedar_observations.py` | 0 / 19 | 0 / 8 |
| `packages/tools/testing/compare_lean.py` | 0 / 14 | 0 / 4 |
| `packages/tools/testing/condition_results.py` | 73 / 94 | 43 / 64 |
| `packages/tools/testing/coverage_gate.py` | 224 / 235 | 135 / 144 |
| `packages/tools/testing/crypto_inventory.py` | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py` | 0 / 13 | 0 / 4 |
| `packages/tools/testing/encoder_probe.py` | 0 / 44 | 0 / 10 |
| `packages/tools/testing/encoder_unit.py` | 60 / 147 | 20 / 38 |
| `packages/tools/testing/evidence.py` | 107 / 115 | 43 / 54 |
| `packages/tools/testing/failure_delivery.py` | 0 / 73 | 0 / 12 |
| `packages/tools/testing/frontend_coverage_boot.py` | 0 / 50 | 0 / 10 |
| `packages/tools/testing/frontend_coverage_report.py` | 121 / 121 | 62 / 62 |
| `packages/tools/testing/http_contracts.py` | 82 / 89 | 56 / 60 |
| `packages/tools/testing/http_trace.py` | 551 / 584 | 298 / 328 |
| `packages/tools/testing/interruptions.py` | 4 / 9 | 0 / 2 |
| `packages/tools/testing/lambda_build_coverage.py` | 93 / 171 | 34 / 62 |
| `packages/tools/testing/mutation.py` | 25 / 68 | 11 / 18 |
| `packages/tools/testing/operations_policy96.py` | 45 / 46 | 29 / 30 |
| `packages/tools/testing/permission_inventory.py` | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py` | 39 / 59 | 15 / 22 |
| `packages/tools/testing/publication_replay.py` | 13 / 40 | 3 / 14 |
| `packages/tools/testing/recovery.py` | 93 / 98 | 14 / 18 |
| `packages/tools/testing/regression.py` | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py` | 0 / 24 | 0 / 4 |
| `packages/tools/testing/screen_source.py` | 90 / 94 | 26 / 30 |
| `packages/tools/testing/storage_evidence.py` | 40 / 43 | 15 / 18 |
| `packages/tools/testing/storage_inventory.py` | 131 / 140 | 55 / 64 |
| `packages/tools/testing/storage_trace.py` | 99 / 108 | 33 / 44 |
| `packages/tools/testing/type_detection.py` | 37 / 55 | 15 / 26 |
| `packages/tools/testing/version_compatibility.py` | 0 / 83 | 0 / 16 |
| `packages/tools/testing/wiki_scale.py` | 78 / 87 | 21 / 26 |
| `packages/tools/verify.py` | 68 / 107 | 23 / 32 |

## 単体と専用計測の対象照合

全体報告の正本ごとに、単体の判定対象・専用計測・未登録を明示します。
専用計測の結果は別の同版証跡で判定します。未登録を合格と扱いません。

| ファイル | 計測の区分 |
| --- | --- |
| `packages/agent/src/candidates.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/agent/src/embeddings.py` | 単体下限の対象 |
| `packages/agent/src/retrieval.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/agent/src/semantic.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/activity.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/api.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/browser_session.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/cover_image.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/directory.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/errors.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/event_log.py` | 単体下限の対象 |
| `packages/backend/src/governance.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/insights.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/messages.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/operations.py` | 単体下限の対象 |
| `packages/backend/src/organization_changes.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/outbox.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/publication_review_data.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/common.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/documents.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/governance.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/knowledge.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/permissions.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/responses/security.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/reviews.py` | 単体下限の対象 |
| `packages/backend/src/schemas.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/verification_cleanup.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/wiki.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/worker.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/database/src/store.py` | 単体下限の対象 |
| `packages/frontend/src/web_app/app.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/attachment_download.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/editor.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/governance_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/guide.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/intake_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/markdown_import.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/navigation.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/organization_inputs.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/publication_review.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader_ai.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader_state.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/review_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/rich_editor.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/session.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/shell.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/workspace.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/infra/app.py` | 単体下限の対象 |
| `packages/model/encoder/handler.py` | 専用ロックでビルドするエンコーダーの単体計測 |
| `packages/model/src/decision.py` | 単体下限の対象 |
| `packages/tools/build_encoder.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/build_frontend.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/build_lambda.py` | Lambda・DSQL Layerビルドの専用単体・実ビルド計測 |
| `packages/tools/ci/acceptance_verdict.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/alias_history.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/artifact_source.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/assurance.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/auth_smoke.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_download.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_runs.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/capacity.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/check_text.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/cognito/index.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/dependencies.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/design_check.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/formal_scope.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/gates.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/guide_images.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/history.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/incident.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/lifecycle.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/monthly.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/objectives.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/production_receipt.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/provenance.py` | 配布・公開証跡の専用計測（別プロセス含む） |
| `packages/tools/ci/quint_checks.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/reachability.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/recover_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/registry.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/release.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/requirements.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/rollout.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/sanitize_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/screen_privacy.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/source_policy.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/suite_layout.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/design_docs.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/log_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/audit_scale.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/authorization_cases.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/browser_actions.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/browser_contract.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/cedar_observations.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/compare_lean.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/condition_results.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/coverage_gate.py` | 単体下限の対象 |
| `packages/tools/testing/crypto_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/decision_orders.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_probe.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/failure_delivery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_boot.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_report.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/http_contracts.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/http_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/interruptions.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/lambda_build_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/mutation.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/operations_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/permission_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/provenance_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/publication_replay.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/recovery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/regression.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/release_drill.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/screen_source.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/type_detection.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/version_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/wiki_scale.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/verify.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |

## 単体測定の対象モジュール

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 200 / 200 | 100.00％ | 90％ |
| backend | C1（分岐） | 36 / 36 | 100.00％ | 85％ |
| database | C0（行） | 132 / 134 | 98.51％ | 90％ |
| database | C1（分岐） | 37 / 38 | 97.37％ | 85％ |
| agent | C0（行） | 70 / 72 | 97.22％ | 90％ |
| agent | C1（分岐） | 22 / 24 | 91.67％ | 85％ |
| model | C0（行） | 12 / 12 | 100.00％ | 90％ |
| model | C1（分岐） | 4 / 4 | 100.00％ | 85％ |
| infra | C0（行） | 117 / 120 | 97.50％ | 90％ |
| infra | C1（分岐） | 13 / 14 | 92.86％ | 85％ |
| frontend | C0（行） | 130 / 131 | 99.24％ | 90％ |
| frontend | C1（分岐） | 73 / 74 | 98.65％ | 85％ |
| tools | C0（行） | 224 / 235 | 95.32％ | 90％ |
| tools | C1（分岐） | 135 / 144 | 93.75％ | 85％ |

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。
「独立」は単体でC0 90％、C1 85％を満たした対象。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/embeddings.py`（独立） | 70 / 72 | 22 / 24 |
| `packages/backend/src/event_log.py`（独立） | 81 / 81 | 10 / 10 |
| `packages/backend/src/operations.py`（独立） | 67 / 67 | 20 / 20 |
| `packages/backend/src/reviews.py`（独立） | 52 / 52 | 6 / 6 |
| `packages/database/src/store.py`（独立） | 132 / 134 | 37 / 38 |
| `packages/frontend/src/web_app/markdown_import.py`（独立） | 130 / 131 | 73 / 74 |
| `packages/infra/app.py` | 117 / 120 | 13 / 14 |
| `packages/model/src/decision.py`（独立） | 12 / 12 | 4 / 4 |
| `packages/tools/testing/coverage_gate.py`（独立） | 224 / 235 | 135 / 144 |

## 配布したエンコーダーの専用単体計測

[単体の実測値](encoder-unit-coverage.json)・[実モデルの順位](encoder.json)

専用ロックでビルドした配布物のPythonソースが対象です。ネイティブライブラリ内部やAWS上の実行は網羅率に含みません。

| 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | ---: | ---: | ---: |
| C0（行） | 29 / 29 | 100.00％ | 90％ |
| C1（分岐） | 4 / 4 | 100.00％ | 85％ |

## Lambda・DSQL Layer生成の専用計測

[同じ版の実行明細](lambda-build-coverage.json)

配布物を作るPythonだけを対象にし、単体テストと固定ロックからの実ビルドを別に判定します。
他のパッケージやAWS上の実行とは合算しません。

| 領域 | 指標 | 実行数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| 単体 | C0（行） | 55 / 55 | 100.00％ | 90％ |
| 単体 | C1（分岐） | 22 / 22 | 100.00％ | 85％ |
| 実ビルド | C0（行） | 53 / 55 | 96.36％ | 90％ |
| 実ビルド | C1（分岐） | 19 / 22 | 86.36％ | 85％ |

## ブラウザー専用の行・分岐計測

[ブラウザー実測の入力と集計](browser-coverage.json)

合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。

| 指標 | 実行数 / 対象数 | 実測 |
| --- | ---: | ---: |
| C0（行） | 2501 / 3784 | 66.09％ |
| C1（分岐） | 1173 / 1963 | 59.76％ |

# パッケージ別カバレッジ

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 2762 / 2815 | 98.12％ | 90％ |
| backend | C1（分岐） | 867 / 918 | 94.44％ | 85％ |
| database | C0（行） | 172 / 172 | 100.00％ | 90％ |
| database | C1（分岐） | 55 / 58 | 94.83％ | 85％ |
| agent | C0（行） | 167 / 168 | 99.40％ | 90％ |
| agent | C1（分岐） | 61 / 62 | 98.39％ | 85％ |
| model | C0（行） | 12 / 12 | 100.00％ | 90％ |
| model | C1（分岐） | 4 / 4 | 100.00％ | 85％ |
| infra | C0（行） | 181 / 185 | 97.84％ | 90％ |
| infra | C1（分岐） | 52 / 54 | 96.30％ | 85％ |

## CPython全体の追加観測（全体下限の対象外）

- frontend/ covered_lines 991 / 5722 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- frontend/ covered_branches 445 / 2256 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- tools/ covered_lines 8969 / 11669 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）
- tools/ covered_branches 4112 / 5092 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py` | 5 / 5 | 分岐なし |
| `packages/agent/src/embeddings.py` | 82 / 82 | 30 / 30 |
| `packages/agent/src/retrieval.py` | 64 / 65 | 23 / 24 |
| `packages/agent/src/semantic.py` | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py` | 108 / 108 | 36 / 38 |
| `packages/backend/src/api.py` | 294 / 298 | 33 / 34 |
| `packages/backend/src/approval_graph.py` | 115 / 115 | 40 / 40 |
| `packages/backend/src/browser_session.py` | 44 / 44 | 12 / 12 |
| `packages/backend/src/catalog.py` | 64 / 64 | 29 / 30 |
| `packages/backend/src/cover_image.py` | 77 / 77 | 35 / 36 |
| `packages/backend/src/directory.py` | 113 / 114 | 29 / 30 |
| `packages/backend/src/errors.py` | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py` | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py` | 347 / 355 | 136 / 140 |
| `packages/backend/src/insights.py` | 103 / 105 | 38 / 40 |
| `packages/backend/src/messages.py` | 54 / 54 | 32 / 32 |
| `packages/backend/src/operations.py` | 124 / 124 | 45 / 46 |
| `packages/backend/src/organization_changes.py` | 131 / 132 | 51 / 54 |
| `packages/backend/src/outbox.py` | 27 / 29 | 8 / 8 |
| `packages/backend/src/publication_review_data.py` | 25 / 25 | 12 / 12 |
| `packages/backend/src/responses/common.py` | 6 / 6 | 分岐なし |
| `packages/backend/src/responses/documents.py` | 40 / 40 | 分岐なし |
| `packages/backend/src/responses/governance.py` | 41 / 41 | 分岐なし |
| `packages/backend/src/responses/knowledge.py` | 7 / 7 | 分岐なし |
| `packages/backend/src/responses/permissions.py` | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py` | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py` | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py` | 119 / 119 | 16 / 16 |
| `packages/backend/src/spreadsheet.py` | 186 / 192 | 67 / 74 |
| `packages/backend/src/verification_cleanup.py` | 35 / 64 | 19 / 40 |
| `packages/backend/src/wiki.py` | 481 / 481 | 180 / 184 |
| `packages/backend/src/worker.py` | 44 / 44 | 11 / 12 |
| `packages/database/src/store.py` | 172 / 172 | 55 / 58 |
| `packages/frontend/src/web_app/app.py` | 0 / 652 | 0 / 288 |
| `packages/frontend/src/web_app/approval_ui.py` | 0 / 271 | 0 / 112 |
| `packages/frontend/src/web_app/attachment_download.py` | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py` | 203 / 203 | 112 / 114 |
| `packages/frontend/src/web_app/governance_ui.py` | 0 / 126 | 0 / 32 |
| `packages/frontend/src/web_app/guide.py` | 2 / 2 | 分岐なし |
| `packages/frontend/src/web_app/intake_ui.py` | 0 / 181 | 0 / 48 |
| `packages/frontend/src/web_app/markdown_import.py` | 144 / 145 | 80 / 82 |
| `packages/frontend/src/web_app/native_grid.py` | 198 / 201 | 71 / 74 |
| `packages/frontend/src/web_app/native_grid_ui.py` | 0 / 361 | 0 / 114 |
| `packages/frontend/src/web_app/native_inline_ui.py` | 0 / 161 | 0 / 60 |
| `packages/frontend/src/web_app/native_state.py` | 0 / 16 | 0 / 2 |
| `packages/frontend/src/web_app/native_table_ui.py` | 0 / 194 | 0 / 44 |
| `packages/frontend/src/web_app/native_tables.py` | 199 / 202 | 113 / 118 |
| `packages/frontend/src/web_app/navigation.py` | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py` | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/publication_review.py` | 0 / 49 | 0 / 24 |
| `packages/frontend/src/web_app/reader.py` | 0 / 186 | 0 / 56 |
| `packages/frontend/src/web_app/reader_ai.py` | 23 / 120 | 12 / 42 |
| `packages/frontend/src/web_app/reader_state.py` | 11 / 11 | 6 / 6 |
| `packages/frontend/src/web_app/review_ui.py` | 0 / 139 | 0 / 46 |
| `packages/frontend/src/web_app/rich_editor.py` | 0 / 451 | 0 / 198 |
| `packages/frontend/src/web_app/session.py` | 42 / 109 | 5 / 36 |
| `packages/frontend/src/web_app/shell.py` | 0 / 212 | 0 / 62 |
| `packages/frontend/src/web_app/ui.py` | 5 / 688 | 1 / 350 |
| `packages/frontend/src/web_app/workspace.py` | 31 / 909 | 7 / 310 |
| `packages/infra/app.py` | 130 / 134 | 18 / 20 |
| `packages/infra/approval_graph_floor.py` | 51 / 51 | 34 / 34 |
| `packages/model/encoder/handler.py` | 0 / 29 | 0 / 4 |
| `packages/model/src/decision.py` | 12 / 12 | 4 / 4 |
| `packages/tools/build_encoder.py` | 9 / 22 | 1 / 8 |
| `packages/tools/build_frontend.py` | 95 / 154 | 28 / 54 |
| `packages/tools/build_lambda.py` | 55 / 55 | 22 / 22 |
| `packages/tools/ci/acceptance_verdict.py` | 43 / 43 | 12 / 12 |
| `packages/tools/ci/alias_history.py` | 44 / 92 | 24 / 40 |
| `packages/tools/ci/approval_graph_rollout.py` | 115 / 128 | 53 / 62 |
| `packages/tools/ci/artifact_source.py` | 84 / 84 | 34 / 34 |
| `packages/tools/ci/assurance.py` | 30 / 51 | 12 / 20 |
| `packages/tools/ci/auth_smoke.py` | 24 / 26 | 2 / 4 |
| `packages/tools/ci/browser_coverage.py` | 123 / 202 | 42 / 66 |
| `packages/tools/ci/browser_download.py` | 114 / 115 | 46 / 48 |
| `packages/tools/ci/browser_runs.py` | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py` | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py` | 235 / 265 | 126 / 148 |
| `packages/tools/ci/check_text.py` | 0 / 48 | 0 / 24 |
| `packages/tools/ci/cognito/index.py` | 21 / 22 | 7 / 8 |
| `packages/tools/ci/core_capture.py` | 240 / 242 | 88 / 90 |
| `packages/tools/ci/dependencies.py` | 173 / 186 | 63 / 74 |
| `packages/tools/ci/design_check.py` | 46 / 46 | 12 / 12 |
| `packages/tools/ci/formal_scope.py` | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py` | 188 / 188 | 116 / 116 |
| `packages/tools/ci/guide_images.py` | 38 / 59 | 18 / 24 |
| `packages/tools/ci/guide_range_probe.py` | 97 / 100 | 45 / 48 |
| `packages/tools/ci/guide_stage_ranges.py` | 141 / 141 | 66 / 66 |
| `packages/tools/ci/guide_traceability.py` | 259 / 268 | 143 / 152 |
| `packages/tools/ci/history.py` | 499 / 542 | 215 / 258 |
| `packages/tools/ci/history_impact.py` | 635 / 658 | 437 / 478 |
| `packages/tools/ci/incident.py` | 14 / 23 | 5 / 6 |
| `packages/tools/ci/lifecycle.py` | 19 / 57 | 3 / 6 |
| `packages/tools/ci/monthly.py` | 38 / 44 | 13 / 18 |
| `packages/tools/ci/native_distribution.py` | 33 / 129 | 5 / 54 |
| `packages/tools/ci/native_guide_index.py` | 67 / 77 | 32 / 42 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 24 / 75 | 1 / 18 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 67 / 75 | 36 / 44 |
| `packages/tools/ci/objectives.py` | 36 / 40 | 18 / 22 |
| `packages/tools/ci/production_receipt.py` | 18 / 22 | 4 / 6 |
| `packages/tools/ci/provenance.py` | 147 / 218 | 65 / 98 |
| `packages/tools/ci/quint_checks.py` | 52 / 111 | 17 / 40 |
| `packages/tools/ci/reachability.py` | 347 / 378 | 201 / 226 |
| `packages/tools/ci/recover_evidence.py` | 55 / 55 | 28 / 28 |
| `packages/tools/ci/registry.py` | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py` | 14 / 30 | 4 / 12 |
| `packages/tools/ci/requirements.py` | 33 / 33 | 18 / 18 |
| `packages/tools/ci/rollout.py` | 11 / 27 | 1 / 6 |
| `packages/tools/ci/sanitize_evidence.py` | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py` | 77 / 79 | 48 / 52 |
| `packages/tools/ci/suite_layout.py` | 14 / 14 | 8 / 8 |
| `packages/tools/design_docs.py` | 122 / 131 | 57 / 64 |
| `packages/tools/log_inventory.py` | 152 / 163 | 60 / 70 |
| `packages/tools/testing/access_actions99.py` | 56 / 57 | 29 / 30 |
| `packages/tools/testing/admin_actions99.py` | 74 / 78 | 35 / 38 |
| `packages/tools/testing/approval_graph_compatibility.py` | 0 / 181 | 0 / 20 |
| `packages/tools/testing/audit_scale.py` | 28 / 37 | 4 / 8 |
| `packages/tools/testing/authorization_cases.py` | 24 / 39 | 10 / 16 |
| `packages/tools/testing/body_contract.py` | 74 / 74 | 26 / 26 |
| `packages/tools/testing/browser_actions.py` | 40 / 58 | 19 / 26 |
| `packages/tools/testing/browser_contract.py` | 62 / 162 | 17 / 60 |
| `packages/tools/testing/cedar_observations.py` | 0 / 23 | 0 / 8 |
| `packages/tools/testing/compare_lean.py` | 0 / 14 | 0 / 4 |
| `packages/tools/testing/condition_results.py` | 94 / 94 | 64 / 64 |
| `packages/tools/testing/coverage_gate.py` | 228 / 239 | 139 / 148 |
| `packages/tools/testing/crypto_inventory.py` | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py` | 0 / 13 | 0 / 4 |
| `packages/tools/testing/encoder_journey.py` | 46 / 175 | 7 / 24 |
| `packages/tools/testing/encoder_probe.py` | 0 / 56 | 0 / 14 |
| `packages/tools/testing/encoder_unit.py` | 62 / 150 | 20 / 38 |
| `packages/tools/testing/evidence.py` | 114 / 128 | 43 / 56 |
| `packages/tools/testing/failure_delivery.py` | 0 / 74 | 0 / 12 |
| `packages/tools/testing/frontend_build_coverage.py` | 38 / 116 | 9 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py` | 0 / 50 | 0 / 10 |
| `packages/tools/testing/frontend_coverage_report.py` | 156 / 161 | 85 / 90 |
| `packages/tools/testing/http_contracts.py` | 163 / 166 | 118 / 120 |
| `packages/tools/testing/http_trace.py` | 571 / 602 | 298 / 328 |
| `packages/tools/testing/interruptions.py` | 4 / 9 | 0 / 2 |
| `packages/tools/testing/lambda_build_coverage.py` | 93 / 171 | 34 / 62 |
| `packages/tools/testing/lifecycle_policy96.py` | 54 / 61 | 23 / 30 |
| `packages/tools/testing/mutation.py` | 27 / 64 | 11 / 18 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 0 / 178 | 0 / 26 |
| `packages/tools/testing/operations_policy96.py` | 45 / 46 | 29 / 30 |
| `packages/tools/testing/paging_evidence.py` | 10 / 33 | 2 / 18 |
| `packages/tools/testing/parameter_contract.py` | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py` | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py` | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py` | 13 / 40 | 3 / 14 |
| `packages/tools/testing/reader_actions99.py` | 32 / 35 | 17 / 18 |
| `packages/tools/testing/reader_journey99.py` | 72 / 75 | 35 / 38 |
| `packages/tools/testing/recovery.py` | 208 / 234 | 30 / 36 |
| `packages/tools/testing/recovery_evidence.py` | 26 / 28 | 8 / 10 |
| `packages/tools/testing/regression.py` | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py` | 0 / 24 | 0 / 4 |
| `packages/tools/testing/remaining_policy96.py` | 66 / 71 | 35 / 40 |
| `packages/tools/testing/request_contract.py` | 67 / 68 | 31 / 32 |
| `packages/tools/testing/screen_routes.py` | 103 / 105 | 54 / 56 |
| `packages/tools/testing/screen_source.py` | 109 / 113 | 32 / 36 |
| `packages/tools/testing/settings_actions99.py` | 65 / 66 | 27 / 28 |
| `packages/tools/testing/storage_evidence.py` | 57 / 60 | 23 / 26 |
| `packages/tools/testing/storage_inventory.py` | 186 / 187 | 101 / 102 |
| `packages/tools/testing/storage_routes.py` | 91 / 94 | 44 / 48 |
| `packages/tools/testing/storage_trace.py` | 139 / 148 | 59 / 70 |
| `packages/tools/testing/synthetic_lifecycle.py` | 118 / 310 | 13 / 34 |
| `packages/tools/testing/tools_cli_coverage.py` | 83 / 190 | 31 / 60 |
| `packages/tools/testing/type_detection.py` | 37 / 55 | 15 / 26 |
| `packages/tools/testing/version_compatibility.py` | 16 / 92 | 1 / 18 |
| `packages/tools/testing/wiki_scale.py` | 78 / 87 | 21 / 26 |
| `packages/tools/testing/writer_journey99.py` | 60 / 61 | 29 / 30 |
| `packages/tools/verify.py` | 71 / 133 | 23 / 34 |

## 単体と専用計測の対象照合

全体報告の正本ごとに、単体の判定対象・専用計測・未登録を明示します。
専用計測の結果は別の同版証跡で判定します。未登録を合格と扱いません。

| ファイル | 計測の区分 |
| --- | --- |
| `packages/agent/src/candidates.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/agent/src/embeddings.py` | 単体下限の対象 |
| `packages/agent/src/retrieval.py` | 単体下限の対象 |
| `packages/agent/src/semantic.py` | 単体下限の対象 |
| `packages/backend/src/activity.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/api.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/approval_graph.py` | 単体下限の対象 |
| `packages/backend/src/browser_session.py` | 単体下限の対象 |
| `packages/backend/src/catalog.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/cover_image.py` | 単体下限の対象 |
| `packages/backend/src/directory.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/errors.py` | 単体下限の対象 |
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
| `packages/backend/src/responses/permissions.py` | 単体下限の対象 |
| `packages/backend/src/responses/security.py` | 単体下限の対象 |
| `packages/backend/src/reviews.py` | 単体下限の対象 |
| `packages/backend/src/schemas.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/spreadsheet.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/verification_cleanup.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/wiki.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/backend/src/worker.py` | 製品パッケージの全体下限の対象・独立単体未登録 |
| `packages/database/src/store.py` | 単体下限の対象 |
| `packages/frontend/src/web_app/app.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/approval_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/attachment_download.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/editor.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/governance_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/guide.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/intake_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/markdown_import.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/native_grid.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/native_grid_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_inline_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_state.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_table_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_tables.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/navigation.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/organization_inputs.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/publication_review.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader_ai.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/reader_state.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/review_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/rich_editor.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/session.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/shell.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/workspace.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/infra/app.py` | 単体下限の対象 |
| `packages/infra/approval_graph_floor.py` | 単体下限の対象 |
| `packages/model/encoder/handler.py` | 専用ロックでビルドするエンコーダーの単体計測 |
| `packages/model/src/decision.py` | 単体下限の対象 |
| `packages/tools/build_encoder.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/build_frontend.py` | 画面配布・オフライン再生成CLIの専用計測 |
| `packages/tools/build_lambda.py` | Lambda・DSQL Layerビルドの専用単体・実ビルド計測 |
| `packages/tools/ci/acceptance_verdict.py` | 単体下限の対象 |
| `packages/tools/ci/alias_history.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/approval_graph_rollout.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/artifact_source.py` | 単体下限の対象 |
| `packages/tools/ci/assurance.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/auth_smoke.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_download.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_runs.py` | 単体下限の対象 |
| `packages/tools/ci/browser_trace.py` | 単体下限の対象 |
| `packages/tools/ci/capacity.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/check_text.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/ci/cognito/index.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/core_capture.py` | 単体下限の対象 |
| `packages/tools/ci/dependencies.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/design_check.py` | 単体下限の対象 |
| `packages/tools/ci/formal_scope.py` | 単体下限の対象 |
| `packages/tools/ci/gates.py` | 単体下限の対象 |
| `packages/tools/ci/guide_images.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/guide_range_probe.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/guide_stage_ranges.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/guide_traceability.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/history.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/history_impact.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/incident.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/lifecycle.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/monthly.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_distribution.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_guide_index.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/objectives.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/production_receipt.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/provenance.py` | 配布・公開証跡の専用計測（別プロセス含む） |
| `packages/tools/ci/quint_checks.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/reachability.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/recover_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/registry.py` | 単体下限の対象 |
| `packages/tools/ci/release.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/requirements.py` | 単体下限の対象 |
| `packages/tools/ci/rollout.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/sanitize_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/screen_privacy.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/source_policy.py` | 単体下限の対象 |
| `packages/tools/ci/suite_layout.py` | 単体下限の対象 |
| `packages/tools/design_docs.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/log_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/access_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/admin_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/approval_graph_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/audit_scale.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/authorization_cases.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/body_contract.py` | 単体下限の対象 |
| `packages/tools/testing/browser_actions.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/browser_contract.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/cedar_observations.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/compare_lean.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/condition_results.py` | 単体下限の対象 |
| `packages/tools/testing/coverage_gate.py` | 単体下限の対象 |
| `packages/tools/testing/crypto_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/decision_orders.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_journey.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_probe.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/failure_delivery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_build_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_boot.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_report.py` | 単体下限の対象 |
| `packages/tools/testing/http_contracts.py` | 単体下限の対象 |
| `packages/tools/testing/http_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/interruptions.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/lambda_build_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/lifecycle_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/mutation.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/operations_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/paging_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/parameter_contract.py` | 単体下限の対象 |
| `packages/tools/testing/permission_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/provenance_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/publication_replay.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/reader_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/reader_journey99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/recovery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/recovery_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/regression.py` | 単体下限の対象 |
| `packages/tools/testing/release_drill.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/remaining_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/request_contract.py` | 単体下限の対象 |
| `packages/tools/testing/screen_routes.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/screen_source.py` | 単体下限の対象 |
| `packages/tools/testing/settings_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/storage_routes.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/storage_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/synthetic_lifecycle.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/tools_cli_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/type_detection.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/version_compatibility.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/testing/wiki_scale.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/writer_journey99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/verify.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |

## 単体測定の対象モジュール

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 536 / 537 | 99.81％ | 90％ |
| backend | C1（分岐） | 168 / 174 | 96.55％ | 85％ |
| database | C0（行） | 171 / 172 | 99.42％ | 90％ |
| database | C1（分岐） | 54 / 58 | 93.10％ | 85％ |
| agent | C0（行） | 161 / 163 | 98.77％ | 90％ |
| agent | C1（分岐） | 60 / 62 | 96.77％ | 85％ |
| model | C0（行） | 12 / 12 | 100.00％ | 90％ |
| model | C1（分岐） | 4 / 4 | 100.00％ | 85％ |
| infra | C0（行） | 181 / 185 | 97.84％ | 90％ |
| infra | C1（分岐） | 52 / 54 | 96.30％ | 85％ |
| frontend | C0（行） | 888 / 895 | 99.22％ | 90％ |
| frontend | C1（分岐） | 420 / 432 | 97.22％ | 85％ |
| tools | C0（行） | 2349 / 2401 | 97.83％ | 90％ |
| tools | C1（分岐） | 1149 / 1196 | 96.07％ | 85％ |

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。
「独立」は単体でC0 90％、C1 85％を満たした対象。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/embeddings.py`（独立） | 81 / 82 | 29 / 30 |
| `packages/agent/src/retrieval.py`（独立） | 64 / 65 | 23 / 24 |
| `packages/agent/src/semantic.py`（独立） | 16 / 16 | 8 / 8 |
| `packages/backend/src/approval_graph.py`（独立） | 115 / 115 | 39 / 40 |
| `packages/backend/src/browser_session.py`（独立） | 44 / 44 | 12 / 12 |
| `packages/backend/src/cover_image.py`（独立） | 76 / 77 | 34 / 36 |
| `packages/backend/src/errors.py`（独立） | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py`（独立） | 81 / 81 | 10 / 10 |
| `packages/backend/src/operations.py`（独立） | 124 / 124 | 45 / 46 |
| `packages/backend/src/responses/permissions.py`（独立） | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py`（独立） | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py`（独立） | 52 / 52 | 6 / 6 |
| `packages/database/src/store.py`（独立） | 171 / 172 | 54 / 58 |
| `packages/frontend/src/web_app/attachment_download.py`（独立） | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py`（独立） | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py`（独立） | 203 / 203 | 112 / 114 |
| `packages/frontend/src/web_app/markdown_import.py`（独立） | 144 / 145 | 80 / 82 |
| `packages/frontend/src/web_app/native_grid.py`（独立） | 198 / 201 | 71 / 74 |
| `packages/frontend/src/web_app/native_tables.py`（独立） | 199 / 202 | 113 / 118 |
| `packages/frontend/src/web_app/navigation.py`（独立） | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py`（独立） | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/reader_state.py`（独立） | 11 / 11 | 6 / 6 |
| `packages/infra/app.py` | 130 / 134 | 18 / 20 |
| `packages/infra/approval_graph_floor.py` | 51 / 51 | 34 / 34 |
| `packages/model/src/decision.py`（独立） | 12 / 12 | 4 / 4 |
| `packages/tools/ci/acceptance_verdict.py`（独立） | 43 / 43 | 12 / 12 |
| `packages/tools/ci/artifact_source.py`（独立） | 84 / 84 | 34 / 34 |
| `packages/tools/ci/browser_runs.py`（独立） | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py`（独立） | 76 / 76 | 30 / 30 |
| `packages/tools/ci/core_capture.py`（独立） | 240 / 242 | 88 / 90 |
| `packages/tools/ci/design_check.py`（独立） | 46 / 46 | 12 / 12 |
| `packages/tools/ci/formal_scope.py`（独立） | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py`（独立） | 188 / 188 | 116 / 116 |
| `packages/tools/ci/recover_evidence.py`（独立） | 55 / 55 | 28 / 28 |
| `packages/tools/ci/registry.py`（独立） | 34 / 34 | 16 / 16 |
| `packages/tools/ci/requirements.py`（独立） | 33 / 33 | 18 / 18 |
| `packages/tools/ci/sanitize_evidence.py`（独立） | 26 / 26 | 16 / 16 |
| `packages/tools/ci/source_policy.py`（独立） | 77 / 79 | 48 / 52 |
| `packages/tools/ci/suite_layout.py`（独立） | 14 / 14 | 8 / 8 |
| `packages/tools/testing/body_contract.py`（独立） | 74 / 74 | 26 / 26 |
| `packages/tools/testing/condition_results.py`（独立） | 94 / 94 | 63 / 64 |
| `packages/tools/testing/coverage_gate.py`（独立） | 228 / 239 | 139 / 148 |
| `packages/tools/testing/crypto_inventory.py`（独立） | 97 / 100 | 36 / 40 |
| `packages/tools/testing/frontend_coverage_report.py`（独立） | 147 / 161 | 82 / 90 |
| `packages/tools/testing/http_contracts.py`（独立） | 160 / 166 | 115 / 120 |
| `packages/tools/testing/parameter_contract.py`（独立） | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py`（独立） | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py`（独立） | 59 / 59 | 22 / 22 |
| `packages/tools/testing/regression.py`（独立） | 45 / 47 | 18 / 20 |
| `packages/tools/testing/request_contract.py`（独立） | 64 / 68 | 28 / 32 |
| `packages/tools/testing/screen_source.py`（独立） | 109 / 113 | 32 / 36 |
| `packages/tools/testing/storage_inventory.py`（独立） | 183 / 187 | 98 / 102 |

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

## Git検査・版互換CLIの専用計測

[同じ版のCLI・子プロセス実測明細](tools-cli-coverage.json)

Gitの正本と隔離Git、旧版・新版の同じ隔離DBを用いた実CLIを測定します。
旧版の業務コードや他領域の単体・全体計測とは合算しません。

| ファイル | 指標 | 実行数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| `packages/tools/ci/check_text.py` | C0（行） | 48 / 48 | 100.00％ | 90％ |
| `packages/tools/ci/check_text.py` | C1（分岐） | 23 / 24 | 95.83％ | 85％ |
| `packages/tools/testing/version_compatibility.py` | C0（行） | 92 / 92 | 100.00％ | 90％ |
| `packages/tools/testing/version_compatibility.py` | C1（分岐） | 16 / 18 | 88.89％ | 85％ |

## 画面配布・オフライン再生成CLIの専用計測

[同じ版の実CLI・拒否局面の明細](frontend-build-coverage.json)

固定資材からの実配布ビルドとオフライン再生成、隔離された不正入力の拒否を観測します。
画面の操作E2Eや各パッケージの単体・全体計測とは合算しません。

| 指標 | 実行数 / 総数 | 実測 | 合格条件 |
| --- | ---: | ---: | ---: |
| C0（行） | 151 / 154 | 98.05％ | 90％ |
| C1（分岐） | 50 / 54 | 92.59％ | 85％ |

## ブラウザー専用の行・分岐計測

[ブラウザー実測の入力と集計](browser-coverage.json)

合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。

| 指標 | 実行数 / 対象数 | 実測 |
| --- | ---: | ---: |
| C0（行） | 3581 / 5724 | 62.56％ |
| C1（分岐） | 1668 / 2937 | 56.79％ |

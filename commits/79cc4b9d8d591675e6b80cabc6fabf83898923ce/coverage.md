# パッケージ別カバレッジ

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3404 / 3410 | 99.82％ | 90％ |
| backend | C1（分岐） | 1121 / 1138 | 98.51％ | 85％ |
| database | C0（行） | 172 / 172 | 100.00％ | 90％ |
| database | C1（分岐） | 55 / 58 | 94.83％ | 85％ |
| agent | C0（行） | 183 / 183 | 100.00％ | 90％ |
| agent | C1（分岐） | 70 / 70 | 100.00％ | 85％ |
| model | C0（行） | 3137 / 3260 | 96.23％ | 90％ |
| model | C1（分岐） | 1576 / 1664 | 94.71％ | 85％ |
| infra | C0（行） | 247 / 255 | 96.86％ | 90％ |
| infra | C1（分岐） | 93 / 100 | 93.00％ | 85％ |

## CPython全体の追加観測（全体下限の対象外）

- frontend/ covered_lines 2070 / 9739 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- frontend/ covered_branches 926 / 3758 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- tools/ covered_lines 11039 / 13710 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）
- tools/ covered_branches 5055 / 6024 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py` | 6 / 6 | 分岐なし |
| `packages/agent/src/embeddings.py` | 82 / 82 | 30 / 30 |
| `packages/agent/src/retrieval.py` | 79 / 79 | 32 / 32 |
| `packages/agent/src/semantic.py` | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py` | 108 / 108 | 38 / 38 |
| `packages/backend/src/api.py` | 313 / 313 | 42 / 42 |
| `packages/backend/src/approval_graph.py` | 115 / 115 | 40 / 40 |
| `packages/backend/src/browser_session.py` | 44 / 44 | 12 / 12 |
| `packages/backend/src/catalog.py` | 64 / 64 | 30 / 30 |
| `packages/backend/src/cover_image.py` | 77 / 77 | 35 / 36 |
| `packages/backend/src/directory.py` | 114 / 114 | 30 / 30 |
| `packages/backend/src/errors.py` | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py` | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py` | 354 / 355 | 139 / 140 |
| `packages/backend/src/insights.py` | 105 / 105 | 40 / 40 |
| `packages/backend/src/messages.py` | 54 / 54 | 32 / 32 |
| `packages/backend/src/native_evidence.py` | 126 / 127 | 48 / 50 |
| `packages/backend/src/native_review.py` | 127 / 127 | 58 / 58 |
| `packages/backend/src/operations.py` | 124 / 124 | 45 / 46 |
| `packages/backend/src/organization_changes.py` | 131 / 132 | 51 / 54 |
| `packages/backend/src/outbox.py` | 29 / 29 | 8 / 8 |
| `packages/backend/src/publication_review_data.py` | 33 / 33 | 12 / 12 |
| `packages/backend/src/responses/common.py` | 6 / 6 | 分岐なし |
| `packages/backend/src/responses/documents.py` | 46 / 46 | 分岐なし |
| `packages/backend/src/responses/governance.py` | 41 / 41 | 分岐なし |
| `packages/backend/src/responses/knowledge.py` | 14 / 14 | 分岐なし |
| `packages/backend/src/responses/permissions.py` | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py` | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py` | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py` | 120 / 120 | 16 / 16 |
| `packages/backend/src/spreadsheet.py` | 427 / 429 | 151 / 154 |
| `packages/backend/src/verification_cleanup.py` | 64 / 64 | 40 / 40 |
| `packages/backend/src/wiki.py` | 540 / 541 | 202 / 206 |
| `packages/backend/src/worker.py` | 51 / 51 | 14 / 14 |
| `packages/database/src/store.py` | 172 / 172 | 55 / 58 |
| `packages/frontend/src/web_app/app.py` | 0 / 655 | 0 / 292 |
| `packages/frontend/src/web_app/approval_ui.py` | 0 / 271 | 0 / 112 |
| `packages/frontend/src/web_app/attachment_download.py` | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py` | 203 / 203 | 112 / 114 |
| `packages/frontend/src/web_app/governance_ui.py` | 0 / 126 | 0 / 32 |
| `packages/frontend/src/web_app/guide.py` | 2 / 2 | 分岐なし |
| `packages/frontend/src/web_app/intake_ui.py` | 0 / 190 | 0 / 50 |
| `packages/frontend/src/web_app/markdown_import.py` | 144 / 145 | 80 / 82 |
| `packages/frontend/src/web_app/native_batch.py` | 212 / 242 | 107 / 132 |
| `packages/frontend/src/web_app/native_borders.py` | 115 / 117 | 60 / 62 |
| `packages/frontend/src/web_app/native_chart_ui.py` | 0 / 316 | 0 / 108 |
| `packages/frontend/src/web_app/native_data_model.py` | 9 / 16 | 1 / 2 |
| `packages/frontend/src/web_app/native_data_ui.py` | 0 / 237 | 0 / 60 |
| `packages/frontend/src/web_app/native_export_ui.py` | 0 / 259 | 0 / 94 |
| `packages/frontend/src/web_app/native_format.py` | 52 / 72 | 30 / 52 |
| `packages/frontend/src/web_app/native_formula.py` | 19 / 32 | 7 / 14 |
| `packages/frontend/src/web_app/native_grid.py` | 603 / 651 | 232 / 272 |
| `packages/frontend/src/web_app/native_grid_ui.py` | 0 / 1236 | 0 / 358 |
| `packages/frontend/src/web_app/native_import_ui.py` | 0 / 204 | 0 / 42 |
| `packages/frontend/src/web_app/native_inline_ui.py` | 0 / 247 | 0 / 110 |
| `packages/frontend/src/web_app/native_merges.py` | 106 / 164 | 46 / 80 |
| `packages/frontend/src/web_app/native_pivot_ui.py` | 0 / 293 | 0 / 104 |
| `packages/frontend/src/web_app/native_rule_ui.py` | 0 / 242 | 0 / 72 |
| `packages/frontend/src/web_app/native_state.py` | 0 / 21 | 0 / 4 |
| `packages/frontend/src/web_app/native_table_ui.py` | 0 / 311 | 0 / 92 |
| `packages/frontend/src/web_app/native_tables.py` | 237 / 246 | 128 / 138 |
| `packages/frontend/src/web_app/navigation.py` | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py` | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/publication_review.py` | 0 / 69 | 0 / 34 |
| `packages/frontend/src/web_app/reader.py` | 6 / 195 | 2 / 60 |
| `packages/frontend/src/web_app/reader_ai.py` | 103 / 189 | 47 / 86 |
| `packages/frontend/src/web_app/reader_state.py` | 43 / 43 | 22 / 22 |
| `packages/frontend/src/web_app/review_ui.py` | 0 / 139 | 0 / 46 |
| `packages/frontend/src/web_app/rich_editor.py` | 0 / 455 | 0 / 200 |
| `packages/frontend/src/web_app/session.py` | 47 / 118 | 6 / 38 |
| `packages/frontend/src/web_app/shell.py` | 0 / 212 | 0 / 62 |
| `packages/frontend/src/web_app/ui.py` | 5 / 693 | 1 / 356 |
| `packages/frontend/src/web_app/workspace.py` | 31 / 995 | 7 / 338 |
| `packages/infra/app.py` | 132 / 137 | 19 / 22 |
| `packages/infra/approval_graph_floor.py` | 115 / 118 | 74 / 78 |
| `packages/model/encoder/handler.py` | 0 / 29 | 0 / 4 |
| `packages/model/src/decision.py` | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py` | 245 / 250 | 130 / 132 |
| `packages/model/src/spreadsheet_data_table.py` | 222 / 222 | 99 / 100 |
| `packages/model/src/spreadsheet_display.py` | 42 / 42 | 18 / 20 |
| `packages/model/src/spreadsheet_export.py` | 453 / 470 | 228 / 238 |
| `packages/model/src/spreadsheet_formula.py` | 477 / 507 | 213 / 234 |
| `packages/model/src/spreadsheet_functions.py` | 340 / 349 | 194 / 202 |
| `packages/model/src/spreadsheet_import.py` | 577 / 600 | 314 / 336 |
| `packages/model/src/spreadsheet_layout.py` | 111 / 112 | 39 / 40 |
| `packages/model/src/spreadsheet_limits.py` | 28 / 28 | 分岐なし |
| `packages/model/src/spreadsheet_pivot.py` | 241 / 262 | 122 / 132 |
| `packages/model/src/spreadsheet_rules.py` | 231 / 240 | 134 / 140 |
| `packages/model/src/spreadsheet_workbook.py` | 158 / 166 | 81 / 86 |
| `packages/tools/build_encoder.py` | 9 / 22 | 1 / 8 |
| `packages/tools/build_frontend.py` | 114 / 173 | 34 / 60 |
| `packages/tools/build_lambda.py` | 55 / 55 | 22 / 22 |
| `packages/tools/ci/acceptance_verdict.py` | 47 / 47 | 14 / 14 |
| `packages/tools/ci/alias_history.py` | 110 / 110 | 54 / 54 |
| `packages/tools/ci/approval_graph_rollout.py` | 119 / 128 | 57 / 62 |
| `packages/tools/ci/archive_storage.py` | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py` | 112 / 112 | 56 / 56 |
| `packages/tools/ci/assurance.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py` | 26 / 26 | 4 / 4 |
| `packages/tools/ci/browser_coverage.py` | 123 / 202 | 42 / 66 |
| `packages/tools/ci/browser_download.py` | 115 / 115 | 47 / 48 |
| `packages/tools/ci/browser_runs.py` | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py` | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py` | 235 / 265 | 126 / 148 |
| `packages/tools/ci/check_text.py` | 0 / 48 | 0 / 24 |
| `packages/tools/ci/cognito/index.py` | 22 / 22 | 8 / 8 |
| `packages/tools/ci/core_capture.py` | 240 / 242 | 88 / 90 |
| `packages/tools/ci/dependencies.py` | 173 / 186 | 63 / 74 |
| `packages/tools/ci/design_check.py` | 56 / 56 | 14 / 14 |
| `packages/tools/ci/evidence_inputs.py` | 134 / 134 | 78 / 80 |
| `packages/tools/ci/formal_scope.py` | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py` | 188 / 188 | 116 / 116 |
| `packages/tools/ci/guide_images.py` | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_range_probe.py` | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py` | 141 / 141 | 66 / 66 |
| `packages/tools/ci/guide_traceability.py` | 259 / 268 | 143 / 152 |
| `packages/tools/ci/history.py` | 499 / 542 | 215 / 258 |
| `packages/tools/ci/history_impact.py` | 635 / 658 | 437 / 478 |
| `packages/tools/ci/incident.py` | 23 / 23 | 6 / 6 |
| `packages/tools/ci/lifecycle.py` | 19 / 57 | 3 / 6 |
| `packages/tools/ci/monthly.py` | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_distribution.py` | 125 / 130 | 49 / 54 |
| `packages/tools/ci/native_guide_index.py` | 71 / 82 | 32 / 44 |
| `packages/tools/ci/native_perf_receipt.py` | 72 / 73 | 29 / 30 |
| `packages/tools/ci/native_print_evidence.py` | 27 / 27 | 18 / 18 |
| `packages/tools/ci/native_pyodide_unit.py` | 120 / 121 | 46 / 48 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 113 / 249 | 5 / 58 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | 507 / 565 | 283 / 324 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 85 / 86 | 51 / 52 |
| `packages/tools/ci/native_travel_receipt.py` | 89 / 89 | 16 / 16 |
| `packages/tools/ci/objectives.py` | 40 / 40 | 22 / 22 |
| `packages/tools/ci/production_receipt.py` | 22 / 22 | 6 / 6 |
| `packages/tools/ci/provenance.py` | 188 / 223 | 75 / 100 |
| `packages/tools/ci/quint_checks.py` | 52 / 111 | 17 / 40 |
| `packages/tools/ci/reachability.py` | 398 / 436 | 232 / 264 |
| `packages/tools/ci/recover_evidence.py` | 46 / 46 | 24 / 24 |
| `packages/tools/ci/registry.py` | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py` | 30 / 30 | 11 / 12 |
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
| `packages/tools/testing/archive_policy96.py` | 39 / 44 | 20 / 22 |
| `packages/tools/testing/audit_scale.py` | 28 / 37 | 4 / 8 |
| `packages/tools/testing/authorization_cases.py` | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py` | 84 / 84 | 26 / 26 |
| `packages/tools/testing/browser_actions.py` | 40 / 58 | 19 / 26 |
| `packages/tools/testing/browser_contract.py` | 62 / 162 | 17 / 60 |
| `packages/tools/testing/cedar_observations.py` | 0 / 25 | 0 / 8 |
| `packages/tools/testing/compare_lean.py` | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py` | 94 / 94 | 64 / 64 |
| `packages/tools/testing/coverage_gate.py` | 327 / 343 | 182 / 196 |
| `packages/tools/testing/crypto_inventory.py` | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py` | 13 / 13 | 4 / 4 |
| `packages/tools/testing/encoder_journey.py` | 46 / 175 | 7 / 24 |
| `packages/tools/testing/encoder_probe.py` | 0 / 56 | 0 / 14 |
| `packages/tools/testing/encoder_unit.py` | 62 / 150 | 20 / 38 |
| `packages/tools/testing/evidence.py` | 114 / 128 | 43 / 56 |
| `packages/tools/testing/failure_delivery.py` | 0 / 74 | 0 / 12 |
| `packages/tools/testing/frontend_build_coverage.py` | 38 / 116 | 9 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py` | 0 / 50 | 0 / 10 |
| `packages/tools/testing/frontend_coverage_report.py` | 158 / 163 | 87 / 92 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 81 / 172 | 34 / 68 |
| `packages/tools/testing/http_contracts.py` | 201 / 208 | 146 / 152 |
| `packages/tools/testing/http_trace.py` | 579 / 610 | 298 / 328 |
| `packages/tools/testing/interruptions.py` | 9 / 9 | 2 / 2 |
| `packages/tools/testing/lambda_build_coverage.py` | 97 / 171 | 35 / 62 |
| `packages/tools/testing/lifecycle_policy96.py` | 54 / 61 | 23 / 30 |
| `packages/tools/testing/mutation.py` | 30 / 66 | 13 / 18 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 0 / 241 | 0 / 32 |
| `packages/tools/testing/operations_policy96.py` | 45 / 46 | 29 / 30 |
| `packages/tools/testing/paging_evidence.py` | 10 / 33 | 2 / 18 |
| `packages/tools/testing/parameter_contract.py` | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py` | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py` | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py` | 40 / 40 | 14 / 14 |
| `packages/tools/testing/reader_actions99.py` | 32 / 35 | 17 / 18 |
| `packages/tools/testing/reader_journey99.py` | 72 / 75 | 35 / 38 |
| `packages/tools/testing/recovery.py` | 208 / 234 | 30 / 36 |
| `packages/tools/testing/recovery_evidence.py` | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py` | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py` | 0 / 24 | 0 / 4 |
| `packages/tools/testing/remaining_policy96.py` | 67 / 72 | 35 / 40 |
| `packages/tools/testing/request_contract.py` | 97 / 97 | 44 / 44 |
| `packages/tools/testing/screen_routes.py` | 103 / 105 | 54 / 56 |
| `packages/tools/testing/screen_source.py` | 109 / 113 | 32 / 36 |
| `packages/tools/testing/settings_actions99.py` | 65 / 66 | 27 / 28 |
| `packages/tools/testing/storage_evidence.py` | 59 / 62 | 25 / 28 |
| `packages/tools/testing/storage_inventory.py` | 186 / 187 | 101 / 102 |
| `packages/tools/testing/storage_routes.py` | 91 / 94 | 44 / 48 |
| `packages/tools/testing/storage_trace.py` | 141 / 150 | 60 / 70 |
| `packages/tools/testing/synthetic_lifecycle.py` | 118 / 310 | 13 / 34 |
| `packages/tools/testing/tools_cli_coverage.py` | 83 / 190 | 31 / 60 |
| `packages/tools/testing/type_detection.py` | 37 / 55 | 15 / 26 |
| `packages/tools/testing/version_compatibility.py` | 16 / 92 | 1 / 18 |
| `packages/tools/testing/wiki_scale.py` | 78 / 87 | 21 / 26 |
| `packages/tools/testing/writer_journey99.py` | 60 / 61 | 29 / 30 |
| `packages/tools/verify.py` | 71 / 137 | 23 / 34 |

## 単体と専用計測の対象照合

全体報告の正本ごとに、単体の判定対象・専用計測・未登録を明示します。
専用計測の結果は別の同版証跡で判定します。未登録を合格と扱いません。

| ファイル | 計測の区分 |
| --- | --- |
| `packages/agent/src/candidates.py` | 単体下限の対象 |
| `packages/agent/src/embeddings.py` | 単体下限の対象 |
| `packages/agent/src/retrieval.py` | 単体下限の対象 |
| `packages/agent/src/semantic.py` | 単体下限の対象 |
| `packages/backend/src/activity.py` | 単体下限の対象 |
| `packages/backend/src/api.py` | 単体下限の対象 |
| `packages/backend/src/approval_graph.py` | 単体下限の対象 |
| `packages/backend/src/browser_session.py` | 単体下限の対象 |
| `packages/backend/src/catalog.py` | 単体下限の対象 |
| `packages/backend/src/cover_image.py` | 単体下限の対象 |
| `packages/backend/src/directory.py` | 単体下限の対象 |
| `packages/backend/src/errors.py` | 単体下限の対象 |
| `packages/backend/src/event_log.py` | 単体下限の対象 |
| `packages/backend/src/governance.py` | 単体下限の対象 |
| `packages/backend/src/insights.py` | 単体下限の対象 |
| `packages/backend/src/messages.py` | 単体下限の対象 |
| `packages/backend/src/native_evidence.py` | 単体下限の対象 |
| `packages/backend/src/native_review.py` | 単体下限の対象 |
| `packages/backend/src/operations.py` | 単体下限の対象 |
| `packages/backend/src/organization_changes.py` | 単体下限の対象 |
| `packages/backend/src/outbox.py` | 単体下限の対象 |
| `packages/backend/src/publication_review_data.py` | 単体下限の対象 |
| `packages/backend/src/responses/common.py` | 単体下限の対象 |
| `packages/backend/src/responses/documents.py` | 単体下限の対象 |
| `packages/backend/src/responses/governance.py` | 単体下限の対象 |
| `packages/backend/src/responses/knowledge.py` | 単体下限の対象 |
| `packages/backend/src/responses/permissions.py` | 単体下限の対象 |
| `packages/backend/src/responses/security.py` | 単体下限の対象 |
| `packages/backend/src/reviews.py` | 単体下限の対象 |
| `packages/backend/src/schemas.py` | 単体下限の対象 |
| `packages/backend/src/spreadsheet.py` | 単体下限の対象 |
| `packages/backend/src/verification_cleanup.py` | 単体下限の対象 |
| `packages/backend/src/wiki.py` | 単体下限の対象 |
| `packages/backend/src/worker.py` | 単体下限の対象 |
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
| `packages/frontend/src/web_app/native_batch.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_borders.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_chart_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_data_model.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_data_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_export_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_format.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_formula.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_grid.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/native_grid_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_import_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_inline_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_merges.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_pivot_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/native_rule_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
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
| `packages/model/src/spreadsheet_chart.py` | 単体下限の対象・表計算の専用配布計測 |
| `packages/model/src/spreadsheet_data_table.py` | 単体下限の対象・表計算の専用配布計測 |
| `packages/model/src/spreadsheet_display.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_export.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_formula.py` | 単体下限の対象・表計算の専用配布計測 |
| `packages/model/src/spreadsheet_functions.py` | 単体下限の対象・表計算の専用配布計測 |
| `packages/model/src/spreadsheet_import.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_layout.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_limits.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_pivot.py` | 単体下限の対象・表計算の専用配布計測 |
| `packages/model/src/spreadsheet_rules.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/model/src/spreadsheet_workbook.py` | 表計算の専用配布計測・CPython単体未登録 |
| `packages/tools/build_encoder.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/build_frontend.py` | 画面配布・オフライン再生成CLIの専用計測 |
| `packages/tools/build_lambda.py` | Lambda・DSQL Layerビルドの専用単体・実ビルド計測 |
| `packages/tools/ci/acceptance_verdict.py` | 単体下限の対象 |
| `packages/tools/ci/alias_history.py` | 単体下限の対象 |
| `packages/tools/ci/approval_graph_rollout.py` | 単体下限の対象 |
| `packages/tools/ci/archive_storage.py` | 単体下限の対象 |
| `packages/tools/ci/artifact_source.py` | 単体下限の対象 |
| `packages/tools/ci/assurance.py` | 単体下限の対象 |
| `packages/tools/ci/auth_smoke.py` | 単体下限の対象 |
| `packages/tools/ci/browser_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/browser_download.py` | 単体下限の対象 |
| `packages/tools/ci/browser_runs.py` | 単体下限の対象 |
| `packages/tools/ci/browser_trace.py` | 単体下限の対象 |
| `packages/tools/ci/capacity.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/check_text.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/ci/cognito/index.py` | 単体下限の対象 |
| `packages/tools/ci/core_capture.py` | 単体下限の対象 |
| `packages/tools/ci/dependencies.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/design_check.py` | 単体下限の対象 |
| `packages/tools/ci/evidence_inputs.py` | 単体下限の対象 |
| `packages/tools/ci/formal_scope.py` | 単体下限の対象 |
| `packages/tools/ci/gates.py` | 単体下限の対象 |
| `packages/tools/ci/guide_images.py` | 単体下限の対象 |
| `packages/tools/ci/guide_range_probe.py` | 単体下限の対象 |
| `packages/tools/ci/guide_stage_ranges.py` | 単体下限の対象 |
| `packages/tools/ci/guide_traceability.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/history.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/history_impact.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/incident.py` | 単体下限の対象 |
| `packages/tools/ci/lifecycle.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/monthly.py` | 単体下限の対象 |
| `packages/tools/ci/native_distribution.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_guide_index.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_perf_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/native_print_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/native_pyodide_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 単体下限の対象 |
| `packages/tools/ci/native_travel_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/objectives.py` | 単体下限の対象 |
| `packages/tools/ci/production_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/provenance.py` | 配布・公開証跡の専用計測（別プロセス含む） |
| `packages/tools/ci/quint_checks.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/reachability.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/recover_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/registry.py` | 単体下限の対象 |
| `packages/tools/ci/release.py` | 単体下限の対象 |
| `packages/tools/ci/requirements.py` | 単体下限の対象 |
| `packages/tools/ci/rollout.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/ci/sanitize_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/screen_privacy.py` | 単体下限の対象 |
| `packages/tools/ci/source_policy.py` | 単体下限の対象 |
| `packages/tools/ci/suite_layout.py` | 単体下限の対象 |
| `packages/tools/design_docs.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/log_inventory.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/access_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/admin_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/approval_graph_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/archive_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/audit_scale.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/authorization_cases.py` | 単体下限の対象 |
| `packages/tools/testing/body_contract.py` | 単体下限の対象 |
| `packages/tools/testing/browser_actions.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/browser_contract.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/cedar_observations.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/compare_lean.py` | 単体下限の対象 |
| `packages/tools/testing/condition_results.py` | 単体下限の対象 |
| `packages/tools/testing/coverage_gate.py` | 単体下限の対象 |
| `packages/tools/testing/crypto_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/decision_orders.py` | 単体下限の対象 |
| `packages/tools/testing/encoder_journey.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_probe.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/failure_delivery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_build_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_boot.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_coverage_report.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/http_contracts.py` | 単体下限の対象 |
| `packages/tools/testing/http_trace.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/interruptions.py` | 単体下限の対象 |
| `packages/tools/testing/lambda_build_coverage.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/lifecycle_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/mutation.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/operations_policy96.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/paging_evidence.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/parameter_contract.py` | 単体下限の対象 |
| `packages/tools/testing/permission_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/provenance_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/publication_replay.py` | 単体下限の対象 |
| `packages/tools/testing/reader_actions99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/reader_journey99.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/recovery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/recovery_evidence.py` | 単体下限の対象 |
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

### 独立単体・専用計測・未登録の母集団

測定対象の分類。個別証跡を未照合のため合格を意味しない。
- independent: 104ファイル
- package_unit: 2ファイル
- dedicated: 43ファイル
- unregistered: 57ファイル

| 正本 | 区分 | SHA256 | 必要な証跡（producer / artifact / 判定範囲） |
| --- | --- | --- | --- |
| `packages/agent/src/candidates.py` | independent | `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/embeddings.py` | independent | `b26accbf12dc850551ada8fe9f481cc1decbcf88fb26aa2119475131676db32f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/retrieval.py` | independent | `619ef7c1df67f2c6f33943415d8d2d6f5b5677579e2ab79b5672e0384aba4b0f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/semantic.py` | independent | `730bc571c9530ff5773422eb9f67dd2044013870e9205a3c1d02bb13033c7ad4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/activity.py` | independent | `2d8291fa357a6da84f33b52a76dca797ff8f1dcb49e9dc890ab7adad1d2db622` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/api.py` | independent | `43af0ee5b09bf32a5d13009cb4c6d6fc7a3afd56d541bd8083cef80ebc57230e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/approval_graph.py` | independent | `a032c6ef548b0ddb7ee936f5077a584faf1b722c539016c36140c2ed01a01e13` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/browser_session.py` | independent | `e0b8f1a001b7ed1d6d95c2bc152972eb7c399d2c7b088c5f91eed8f68950d7df` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/catalog.py` | independent | `5716d135a4e8425dff6b7f0eba8266a05fa7bdbde62de0f3afd8ae8a03d0eaf7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/cover_image.py` | independent | `d731e944e94f1912ffb4d93d5a1a39e2bc89301f08b59f2510774f94bb817722` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/directory.py` | independent | `5bd10766b13a4d881629ecccfecd235147b559c2682076be49edc955b4362b56` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/errors.py` | independent | `922df6ef9050cf94488dfe3f9dc5d9150342014926894636d49375df7de33ddc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/event_log.py` | independent | `2e25c23cb26cf9d1607fa00ee3412e8e7b90d99a7cc102d34563578003fb5c88` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/governance.py` | independent | `a4f4ce553dd9f916383b470783614176aadcb7928e0ffe2a779af5af354de8b1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/insights.py` | independent | `62f25f4ae900cab7b1b5ca793ad092beef8625bf751a44969b95785f91dfa6c2` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/messages.py` | independent | `a308d7e99ec56d403fb5c7395d9beb1c712704b4aacd616034ec18bf8cfd4231` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_evidence.py` | independent | `e693572c97c09ec923b9440529571103f99d0a269a7f4c6782d52a8440c8760e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_review.py` | independent | `cee8a015bf0724a36723ec90943c3bb1794b8556f9132726488caef8141fdaaa` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/operations.py` | independent | `8d514df5d6bde6543e406339c20cd8f8e45dfd3472c888c7cd77a9c22bb805cf` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/organization_changes.py` | independent | `f810610c7b00e5596b5c158be1f40e08230fbd3e6cb9121303f1d282dc9f4a9f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/outbox.py` | independent | `62c1463becbb7aff848658e8862f99fcede50e3b28f9c13e39f2a239e33ece22` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/publication_review_data.py` | independent | `23aa1b3bf4986455b1376cd50d46e60a4cd432c8a7acff70ac5ad5f1e69862d7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/common.py` | independent | `8a2d86a0c218fecdce339f5e4f136e7fa3af243635dda460e236fa29f0461cef` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/documents.py` | independent | `f8f6293abd0fbee969000f892b94f5d49743af5d054acaa47d26737a23cf3826` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/governance.py` | independent | `8f7f075fcc28f7c65e23a9fed616ea134fb34ffbbdbc588ca29e6ba813142a10` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/knowledge.py` | independent | `3936b073ff2b78c5018c72dd7d9a605e2c2d7eed3049f07916894968aa9f9e46` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/permissions.py` | independent | `0c41206fe156455f627cbedb01b1773ec87e7cf7baa699224d1c4fb20e64f430` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/security.py` | independent | `3d6b1cbca77ee05c87ec9502636b41e55487cdf5244e8612c6cbe0aea4bb3428` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/reviews.py` | independent | `e086c8ded86df8e004e9b05b7bc923796c977e4f9e7fc8f5c6b876fa3f81d69b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/schemas.py` | independent | `11650701b6a2aea2828222e340027cf0c86406e92ac8951319fa3d6b1a73f30e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/spreadsheet.py` | independent | `fbfca3bf09f485dd0cc0cd2e6f28919bfbcce5eb68e82860fd78013b14644e53` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/verification_cleanup.py` | independent | `89195093657fc3b59485e5e1d8c874241b74ae6ebb3a2c041ef9b5161cfeee4f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/wiki.py` | independent | `e97dbe384ffd23a56aefa1a0cf3d08deb891786510919fa2da39328b9df7b993` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/worker.py` | independent | `b109cdd4330658e847de9c5760cb6617671b4b4c8d4521fbe52a3868c64a0226` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/database/src/store.py` | independent | `165843615adcb55f95e3e7de89b12b7923e4bc89c7ce6203b6547d7d113f4641` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/frontend/src/web_app/app.py` | dedicated | `4fb57ee66c04f3107d3788aacc0df0ef0e3089dd6fcdaf0972f05464311da28b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/approval_ui.py` | dedicated | `4bc50b42213e1194ecfb900c2f2dce4e4f3636138991b7f4417b00f1ddb92f27` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/attachment_download.py` | independent | `a5eb31a6714ec780d19657ee22b96ec02207175baa84b1b139658a36c98ec26f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/dashboard_inputs.py` | independent | `35c9ae96a0dd3919d92906318ffe66f47c61134a7747dcb64c9e42fda3347e6f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/editor.py` | independent | `dbfeca2ebd6deb7a2ec63e5d1876333e69e3e6026c7d6181f91e7e536377b935` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/governance_ui.py` | dedicated | `4ee43915a31985f43406ce621d8cdd08505344a70d292a7e81a4f45bf5b647a3` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/guide.py` | dedicated | `a2f3b8229c2c480063cf25297a132f22b4b55acaa0d2ddbb009c95b1c8bd4697` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/intake_ui.py` | dedicated | `11a6a373d043636fb2fd9e975a2a2bb974d9014a5a80caaed588332fa9b50415` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/markdown_import.py` | independent | `4943ddf8072d0623875c864bdaf203531b64b90d4d7824b130396103a4c76206` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_batch.py` | dedicated | `a36975736f576c19864f3f14b021089ace8031a9d31908821015eae340b44e67` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_borders.py` | dedicated | `45040a6bd1456184178fb35de7d2050ed2fdef0632ae9214da0746ac6b43bc5c` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_chart_ui.py` | dedicated | `701192d970c0f944a1adb3a54ce862b31e7a2e463683e6c673d9934f2795f149` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_data_model.py` | dedicated | `bb3f30726ba99752b3606519edba2ed937b71b06e67fc5451da37aedc9bcbf8f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_data_ui.py` | dedicated | `4af7dcffcd0ee2fe11d6a89be9722d337d6cc55b526b6fb8b4d09755d699f9dd` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_export_ui.py` | dedicated | `aca00c57ccd5ded86baaa9c8be335600e0b28d8626807bd30bbd6d0b2c134d4f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_format.py` | dedicated | `acd2a51a6b46b7c889a779d8b3f0470359a9dc7fb92e469b6ee895f2e765dbba` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_formula.py` | dedicated | `1bc07b36fcbfddfb602056b36f4753e076563e3a9e9511aad2b8021600462b5e` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid.py` | independent | `fec11a4ccb945832da9421edd80222ee2956b98925e72c10b82e40e29ed5ba0e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid_ui.py` | dedicated | `4d25bbae73c4b914930534d97211c5daa448a72b53106bcae44c489c20cf924f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_import_ui.py` | dedicated | `af0a92e590cc9a0e3b56a5259ceddff1b49014a08fdb8ffe76d80718c5c07be1` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_inline_ui.py` | dedicated | `4b070653204c48b831f595defc6e4d7b2153f3713dbe4c6ad759f30a4a7101dd` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_merges.py` | dedicated | `db2122ef2c5ddc035df21af1f74f193d3b1fadcc27832ad1bbd7882cbdcba42b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_pivot_ui.py` | dedicated | `b787f37db41c8760ff1d20cbc6d0cae10dcab750b20a04899b6cef04d25aba6e` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_rule_ui.py` | dedicated | `532f0facf797655f1d9c0733a9cb5be02290a693ba3137a9af1bf1f73c24a7e9` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_state.py` | dedicated | `7f8d09947b29b72d8bf0970da6e36947da8ad068d06ce471a5e9ecf9e05ef844` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_table_ui.py` | dedicated | `4265456fa8ef4793943fb6692bfe9f39d546afcff6b6155d0f3056ab364fb6fa` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_tables.py` | independent | `16cafe6f7ff9f170bf74ad51f9ebf9c9560c7929d9b604c864bfacf884657b23` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/navigation.py` | independent | `6f3be0ac2259bc52791fb4a0dda6f3229ed9906144cdaa39e89aff680f3d7cff` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/organization_inputs.py` | independent | `85cd4f2ea5e014b82fb89f2d6c728fc6b0db195d596fd97c125d43ab3d5497f3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/publication_review.py` | dedicated | `134373136739d0606e0b7c98e0cd1632d6165525b26402cfc0c8d16929ba2861` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader.py` | dedicated | `41f9cae5daf0318b797388cf5f115d769a10315752aef84274cc5427b951579a` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader_ai.py` | dedicated | `f82bd1fce0c994a912e9a4a687928f01261174c761906c3950a31d346ac8339b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader_state.py` | independent | `7cb83fe4cf284e078b787e737ed7c3887b0690a3a8904869e96b4c01a49be1ea` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/review_ui.py` | dedicated | `f2a16e57571e31b406a0ca830a18a8dff830669f4d04ab7d67ff477fdb0b7d00` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/rich_editor.py` | dedicated | `daf10b5046531e55a112cf99d73670a12b72268744e9f172e7478a844f4c3208` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/session.py` | dedicated | `8303bcaed294d63fa3ff2e3bb2fa942c6b70d729b3496fd41d37ae4dd23e3e7d` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/shell.py` | dedicated | `3118c272ed163f82145d92769f5c0aa3cfe60a99f3ec0771826bf302bd078ce0` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/ui.py` | dedicated | `d621d0d413e40a8f934fc12a364d3fca86cd8b29b03b9e79c115b9cd6b3b969f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/workspace.py` | dedicated | `24e36497f297abef4ef3e38d8a360dbf20200ae5f65834688d55fd680a9b96f3` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/infra/app.py` | package_unit | `51d59bb47b2c2ac4add1b7b7d98f8604dd58733a8595efce8b54e6eade9f519c` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/infra/approval_graph_floor.py` | package_unit | `889ed27fa38cf93eae02eaf60b4fe0f1e7b71a52b3b2d691c6ae8a54b0bb813c` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/model/encoder/handler.py` | dedicated | `6d87ac8a0254006bf9ecbddc0678628a5604e84b79a4f01897e762828a6409f1` | `distribution` / `build/evidence/encoder-unit-coverage.json` / 固定encoderロック・モデル資材と各処理を単体で照合 |
| `packages/model/src/decision.py` | independent | `2f00b52435a0c127d722fc8de41fc97e8aadc1669abcb481e29437131c381143` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/model/src/spreadsheet_chart.py` | independent | `787d0de5ca051fb638096af9229ec2a766c453a435d0255e48d9d72e1f901ce4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_data_table.py` | independent | `47b2a060f583037bb5dddfab376a2a1fcb04629e26888f61b6e76046ec22d104` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_display.py` | dedicated | `e1c9c9e19b8274b3ef556468ef41002e33a9f8cc603cc09b7d97f4af3f1cfdc8` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_export.py` | dedicated | `474b50e0fbaaaaf0ba5a6640b3ca70b8cc99d2e1973c094593b615dad6a5c6fd` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_formula.py` | independent | `2bb04b7ade083bfd74257648247c9dbc50b1bab71c74c2bc8fc1291305411474` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_functions.py` | independent | `9b27d6d935f7d451598082bfcd338b6e93426f9790c4d5f13514a2eccfaa1380` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_import.py` | dedicated | `70eb8a8ee14fb12fd148f2f5e621c99a9084c2cbb6ea1f3652e6f479bdcf561f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_layout.py` | dedicated | `2f5ec3b1079a72981faeaea20953610f2d000ea650f54d161091435991aa13d7` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_limits.py` | dedicated | `02537052daed6f55e291c97a9bfc9ae2586c0eb474e898e51b1a26f1557c73c6` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_pivot.py` | independent | `7c2cf6591129228e13646c3a72d6518c88d6f664a6caa0a865f86ae281dfb935` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_rules.py` | dedicated | `67949eda7849913449383e6ea398041cdcdb184262aece458b42723d5d255fd4` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_workbook.py` | dedicated | `c85480586cb7f8e1f665e9713a8c221899b7950e394634ba8f8952da1dee7769` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/tools/build_encoder.py` | unregistered | `8fdba2f87a3ec85c42e634dbbb8115ca5c0566804cb45ac1096c9bc329c34f0a` | 未登録・全体観測では完了しない |
| `packages/tools/build_frontend.py` | dedicated | `5db35100126f3d45a1c24cd1fdb90305a61c55f6dbcb14c63c4415057ead1b77` | `distribution` / `build/evidence/frontend-build-coverage.json` / 実CLIの再生成・拒否を子プロセスで測定 |
| `packages/tools/build_lambda.py` | dedicated | `ef5db0cd67810407bc02c682f4c458d071257ad2a7d7d812689bc9d8443bbdbb` | `distribution` / `build/evidence/lambda-build-coverage.json` / 独立単体と実Layer再生成を別測定 |
| `packages/tools/ci/acceptance_verdict.py` | independent | `5c395bcaf8c540513092b6519240b833db78afecc3d337caa1d57711fc02b53d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/alias_history.py` | independent | `a28d128834453981d9234586b7b4ccfff4ff9b5a70ac8de9ecf95c39a4515d8c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/approval_graph_rollout.py` | independent | `ecda2b5a40e3139b9195a9c84c2070b62ef324d5aa551db4dffc82d3a4ee3cd5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/archive_storage.py` | independent | `f2f37f0c88b96ad365aed61b0a3c63d75fe68d9eb5ad3890dced8a67461f01b6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/artifact_source.py` | independent | `53140ac237849d2ad48b36589c272015241b7a9f03ca82338aed9b1209b0ca18` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/assurance.py` | independent | `ac9832624053bbc637ecb2cddfaeac2ab9d3bcd17ffa232640db5fbae7267e0d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/auth_smoke.py` | independent | `fab9706e43bb0e856c0540f037d64722feffe49dfb22432a3626f686b172b2fe` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_coverage.py` | unregistered | `8a15b99947a4dc7aa837230b0ff76f81a41d0b37ed4d0cd0144e2b58a91ba899` | 未登録・全体観測では完了しない |
| `packages/tools/ci/browser_download.py` | independent | `5e3720eeee47905e2f6676e56cdbd9293b88016f2eb3458d175c87f56cfd5c49` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_runs.py` | independent | `1b25d11d3a3565a773be1ac0af756681fa6de1eae02ce56a2b2fae68dd3eb710` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_trace.py` | independent | `4c2008ecdf22a032b2a444a369c3142d455abe2576cee42d3d40e626a030cfde` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/capacity.py` | unregistered | `5f20884f01ac8d6a473599a9589487c0bfefbed56ae89246d5b57449f9412e1e` | 未登録・全体観測では完了しない |
| `packages/tools/ci/check_text.py` | dedicated | `c3933cf34e314aaeb1fa395028adf3e4df277dc62c50b95eea332792e68c098a` | `replay` / `build/tools-cli-coverage.json` / 実Git CLIの正常・拒否位置を測定 |
| `packages/tools/ci/cognito/index.py` | independent | `d90c7f027e66fd96930c06b2043fb5179812630c4557dece1039c45788f450ed` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/core_capture.py` | independent | `734ce26780188c23e99ea3e6b4f68ea8a0b67d4bdb521b4a6f544f25f81d7458` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/dependencies.py` | unregistered | `032e09c727f850082e43582beb5eba946185e5f57fb502ca440090ac9b673961` | 未登録・全体観測では完了しない |
| `packages/tools/ci/design_check.py` | independent | `1bf146358ad5f4e89f6ade45cc902e4cf31e34be692b6ad076028d19a6676885` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/evidence_inputs.py` | independent | `5c8e408f2e39eb8cd81d05041951bc0c972750601f7007cfd7bf51887fd5e863` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/formal_scope.py` | independent | `fa79ba47baeeb8dfe8421dd9c3e352edb8696282c1938f3a59dd3677b435ad60` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/gates.py` | independent | `2cea738b6acfe50e49cb943b06010a1d1531b8671aed6daafd784e91654993a8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_images.py` | independent | `238c395f57a129422450220e75ff105984c6989164fb79894353a22c39cf633c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_range_probe.py` | independent | `94f1367e878469c1e3729bc46ac0c26414ab8e4af096cba3859989be3201abf8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_stage_ranges.py` | independent | `435ae9464bfe8bbc4c9410915f055915eae8bf63d77c77bc20552b0701ff4ce1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_traceability.py` | unregistered | `aaab8ad3221f8e211ab2b9ca54b151353104ccc3a566d8f0bb698756506609db` | 未登録・全体観測では完了しない |
| `packages/tools/ci/history.py` | unregistered | `398fd2b73ccc5d7bcfa542b7debe90ff06004d3092b5a49f06b7e2a258a2a604` | 未登録・全体観測では完了しない |
| `packages/tools/ci/history_impact.py` | unregistered | `80136dbfa35ed09b5269f0eeab2dcdc3e091871c55ebbbb7c494ac6834c24b1e` | 未登録・全体観測では完了しない |
| `packages/tools/ci/incident.py` | independent | `25bbc1ecf4c4e96d8ea335d7219ae1e9bab4f92a950c40f586a63f19a4a24329` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/lifecycle.py` | unregistered | `0756b4cf143b0bfb2c30c020979d09b807427ccf2b9008050a8dbf86bef66e45` | 未登録・全体観測では完了しない |
| `packages/tools/ci/monthly.py` | independent | `79b2db87b06620248c7440f4416febd961516182cffa68bf6220759043c37009` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_distribution.py` | unregistered | `71d51573bba310832538c630d946fd4543b9eac2a91ef6a3bc7cec04f6155a30` | 未登録・全体観測では完了しない |
| `packages/tools/ci/native_guide_index.py` | unregistered | `1bfe616cea1211750dcc0424bdabc233dde14ebf8382f87453747ed8df0d218d` | 未登録・全体観測では完了しない |
| `packages/tools/ci/native_perf_receipt.py` | independent | `010659dfb82710b2cd6ba58085b7fcee82ea87feac3dc83fe760e60756666655` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_print_evidence.py` | independent | `780bbcc77a40220ea266f0ef645ebd0ccda2ed71f3e837806035c8b81d0dd6e7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_pyodide_unit.py` | unregistered | `50cb5a416776cd65276d77f35334f3666a8ce9b4665d2f988279ecab5160f83c` | 未登録・全体観測では完了しない |
| `packages/tools/ci/native_spreadsheet_browser.py` | unregistered | `d3587ae6029d2541fc0d3c35c47736882c28535ceea79ac0dc2424666f9027e1` | 未登録・全体観測では完了しない |
| `packages/tools/ci/native_spreadsheet_coverage.py` | unregistered | `adb68f0ba95540d35de40057f7d5791dee98a2fd19a85ff4d10be10747292156` | 未登録・全体観測では完了しない |
| `packages/tools/ci/native_spreadsheet_floor.py` | independent | `b045d88f7a937ba9b9b660038d53d56a3a9907f76d561d5195225156f2ba7254` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_travel_receipt.py` | independent | `71e0b720dde9888c010176db5b045395f839547c12c7161e65c1a008523260c1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/objectives.py` | independent | `dfe400696f104637afe257924209530949f3bc1f5ac096add1bec930ef9ec2f2` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/production_receipt.py` | independent | `b8da2b2dcce8c778850944143ca87186b1adbe40df678f05dd3eeeb68090cbb8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/provenance.py` | dedicated | `cede5a11f30e1bd7d29ad6a0d9b07f47a550c250b5ccfc8f307668e15773a5cf` | `architecture` / `build/provenance-coverage.json` / 別プロセスを含む証跡の実ソース明細 |
| `packages/tools/ci/quint_checks.py` | unregistered | `2a098075cd999011a273f787bf6f665c30828de79f900a9d1e2e308819437685` | 未登録・全体観測では完了しない |
| `packages/tools/ci/reachability.py` | unregistered | `942bda840854739e9462543e3bc88b9078b2779a865370f8a460643c1fb686c6` | 未登録・全体観測では完了しない |
| `packages/tools/ci/recover_evidence.py` | independent | `27189a6914037855abac0c755dbd239b2217f60f653e37cd6436c4da5c80c4d5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/registry.py` | independent | `2c1aa7febb3f9039ae03e3b044409ff7983f0480c8eff4fc11e95dbaa9809f58` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/release.py` | independent | `daa12072492ce83a76d7cc7a726f85a0ca11b6a753e2122fb093057a4afd67c8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/requirements.py` | independent | `0f9fa94abacf3ff3622fca73b1c0793d7f9ab956e510e2c1991570096784ca2a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/rollout.py` | unregistered | `092666b4a46eb73eeb34a4922583f81b519b16df81c122e9d9fe85b33b9f8776` | 未登録・全体観測では完了しない |
| `packages/tools/ci/sanitize_evidence.py` | independent | `f262500e150ff669a3199e66c73577983199c65c408f5ecb3064ccec372766d8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/screen_privacy.py` | independent | `4ae1beeb32dc3782521b4f0f5a45e144554d92f1395231bf738fa91a973d8a4e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/source_policy.py` | independent | `44ab7008649fc138e145daf376b0ab321d4a37bc437bb8c788dc92a3c73accd8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/suite_layout.py` | independent | `c45e1adaabffaf5a775d483bd69eee251c25285994880a6d13247b75c2822860` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/design_docs.py` | unregistered | `e00b16716a3a6be6a8d0e46841b9fe32508ed138754fab3966a6f9fa01c9c35a` | 未登録・全体観測では完了しない |
| `packages/tools/log_inventory.py` | unregistered | `2468966310777808c0b1fec48421794d52f3de09013cfea059bde6f8a2485a40` | 未登録・全体観測では完了しない |
| `packages/tools/testing/access_actions99.py` | unregistered | `3475c1b8c2e6e8478d7ad3abecd016d38d5c54934ce0415d1c6146b7e4f663e5` | 未登録・全体観測では完了しない |
| `packages/tools/testing/admin_actions99.py` | unregistered | `9fa14dae6e958f9cb44d2917a8d49c78c52a4bd8b73311cb21dca196856cc722` | 未登録・全体観測では完了しない |
| `packages/tools/testing/approval_graph_compatibility.py` | unregistered | `50e6cbadb87f4b3d3d0b72754cb10618c55ff9e9e3d99d7b457835b0642c19dd` | 未登録・全体観測では完了しない |
| `packages/tools/testing/archive_policy96.py` | unregistered | `62d5150757c748525acc0777578acff1b8dc37ae7f155a11f76cbacdb04b4c5b` | 未登録・全体観測では完了しない |
| `packages/tools/testing/audit_scale.py` | unregistered | `b68e8618ac10aed3124672316ad1fc70c72b488719b773520362e778839761e2` | 未登録・全体観測では完了しない |
| `packages/tools/testing/authorization_cases.py` | independent | `d0c372860e35111bb2e0a91924df15aef3c4d959ee5c3898c76e905ded6bb4c8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/body_contract.py` | independent | `084e65167be1ff69427f5e063adf71792a0319b3b8557572ff3a4527fd575c4c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/browser_actions.py` | unregistered | `d31bf58019172493d9f8d2cb89ef290921e46a1917d771310f632c38c9001419` | 未登録・全体観測では完了しない |
| `packages/tools/testing/browser_contract.py` | unregistered | `4f9832fac373a4224ef20ebcc87fc3422ab8290128b6845dd1ebffc651ab5dab` | 未登録・全体観測では完了しない |
| `packages/tools/testing/cedar_observations.py` | unregistered | `655d70bc9ed6963f5610e7cf37e016a92f436a0a6be07505fcc5649cc1ecd4cf` | 未登録・全体観測では完了しない |
| `packages/tools/testing/compare_lean.py` | independent | `e8b3486c245cefa2c81252e9f46a6b835eae557f812fc8384d9aabe1fc3bce70` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/condition_results.py` | independent | `dab9bd6efd78bfc1e55a1714339c4e53c3a5c4a1256b89b34b0dd1e60cacc24e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/coverage_gate.py` | independent | `25f92305adc911a5a53c5539cebe5c1f7623016b076bc6fe4079b238909aa65d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/crypto_inventory.py` | independent | `843e63bacf76141ed758681b39d2d4df60ff088cda474cf3db16703445d7fb9f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/decision_orders.py` | independent | `f683b1604352819e101b0293a101ae6a7ecba2040fb8fc5584c00e8a207cb8a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/encoder_journey.py` | unregistered | `f15a3360885a2ad3dcf36dcf4034c493a520e23e5c2e3b8fb9bb9601a4c4e4d1` | 未登録・全体観測では完了しない |
| `packages/tools/testing/encoder_probe.py` | unregistered | `2302900885bc71e14d219ea884eb67a6fcace454c43cbae882f1292a4903b11d` | 未登録・全体観測では完了しない |
| `packages/tools/testing/encoder_unit.py` | unregistered | `0f612f01052cffb8ced46412de5bbc2fda5d97c00b7bbd0ed5f9f526bb09adb4` | 未登録・全体観測では完了しない |
| `packages/tools/testing/evidence.py` | unregistered | `493aca1873628199a6a998b7e51895d5f39c46f7349ffaab06369f4873a4a79a` | 未登録・全体観測では完了しない |
| `packages/tools/testing/failure_delivery.py` | unregistered | `9795754e8d453ea28d0b6e1c78174ed449a3e8d305f3262e7344d71ed843d290` | 未登録・全体観測では完了しない |
| `packages/tools/testing/frontend_build_coverage.py` | unregistered | `1ac2f9691e3c8e5e7e7e6cca2ec1a2e064e955312626c08058c92f05fe681aea` | 未登録・全体観測では完了しない |
| `packages/tools/testing/frontend_coverage_boot.py` | unregistered | `84b77517d9e255b08231e2b4e02dd5436227f7656bbcfc9d97408d2ad8ff6319` | 未登録・全体観測では完了しない |
| `packages/tools/testing/frontend_coverage_report.py` | independent | `d28d38048d82f3d7bb531423a5c0c6e2c620ef39c2597984367b710c70852bd4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_pyodide_unit.py` | unregistered | `02c24c18231bf75ad44a2c9b8716a0e8ea4d412d5d6b8fa25a3e7063a9816f30` | 未登録・全体観測では完了しない |
| `packages/tools/testing/http_contracts.py` | independent | `546ebc5a27338b15703758e6f79065b6efd057ab9f00d98800d78ad610a57329` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/http_trace.py` | unregistered | `834edc1164a99e8777e67adface8c4717a86286e0ac392a59f5eda9c60b9d066` | 未登録・全体観測では完了しない |
| `packages/tools/testing/interruptions.py` | independent | `30b5bbc1bf41170aecb4140fa10221a1f5dda0b7de6920e878bda97f2ed3ef26` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/lambda_build_coverage.py` | unregistered | `18de748925fe82beb752826106ef78c39689f8f111af1313b5b2c559de0f5108` | 未登録・全体観測では完了しない |
| `packages/tools/testing/lifecycle_policy96.py` | unregistered | `e5084440c30dcb6770bd1c665ec589cbe9f9257e67c0c6386909c8d1ea31b187` | 未登録・全体観測では完了しない |
| `packages/tools/testing/mutation.py` | unregistered | `8be803c7d8ae5ca1f3eff92a2e13afe0f43a4abbe9943503b84cd92782d84cd4` | 未登録・全体観測では完了しない |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | unregistered | `c3144f02c1e3f168b43dc4944f2bae22e8b280037d5ade4bc989c24d209b3553` | 未登録・全体観測では完了しない |
| `packages/tools/testing/operations_policy96.py` | unregistered | `7cba328c45dfe189661d950cb9d96d02526e795f76914aadd24e6a94d00350ed` | 未登録・全体観測では完了しない |
| `packages/tools/testing/paging_evidence.py` | unregistered | `7546f231243bccee56dd2c4980558a9d4f498796237a14cc77daa8ae7e18b55b` | 未登録・全体観測では完了しない |
| `packages/tools/testing/parameter_contract.py` | independent | `aa0f8086c8a8a85f3e5431061f776f30ff16633b0bcf15ef0bfcfc6d31fdebdc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/permission_inventory.py` | independent | `d0bb704605267680817358ef8af3ae65ded78a97ee1cbbd8bb216801d72e333f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/provenance_coverage.py` | independent | `280f4cb56418a9c19363dcec438801a69ce22b0f5a264ff844321534efa3bf74` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/publication_replay.py` | independent | `c32f5a1cdc87f63ceeea942fd247fd7624fd014d623c86744d61fe42da38910a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/reader_actions99.py` | unregistered | `95b794819005332a8c82e83b6623d55fa23030c44deb5f9a6b1e27431e92de47` | 未登録・全体観測では完了しない |
| `packages/tools/testing/reader_journey99.py` | unregistered | `d3765b615a81f2617988e12ed1d6d15846e721c45d3af248e605d6f906cfa7cc` | 未登録・全体観測では完了しない |
| `packages/tools/testing/recovery.py` | unregistered | `dc9bddcb30832bf9d57b38bea7855f5007410913b75fd21d5af0f11dd01c2999` | 未登録・全体観測では完了しない |
| `packages/tools/testing/recovery_evidence.py` | independent | `3831a189e883d14f8531d195c9952bada6a833d51d7f0c2789c4a8253e731edb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/regression.py` | independent | `197ad5d2c36befd7c122b94e2c8adba0ccd853f9f46e96560676add8bef30276` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/release_drill.py` | unregistered | `9c1f060fe22048a2fe165311aedb2fb44b8710f9748bfcb63c0ab04a166bc1f0` | 未登録・全体観測では完了しない |
| `packages/tools/testing/remaining_policy96.py` | unregistered | `3d99161471526bf2a90fd460c5771a120f57fa92a0dac0fcbd816de42dbc3300` | 未登録・全体観測では完了しない |
| `packages/tools/testing/request_contract.py` | independent | `c3635a8f9e2c6f54028d2691e700d65cd73e2575527686ec0dfebdc27cb7ecd7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/screen_routes.py` | unregistered | `f6ff5dce26e43a18ca93a16dce75b6786b23a2f1c195472c8cbba8cc7bf7e5dc` | 未登録・全体観測では完了しない |
| `packages/tools/testing/screen_source.py` | independent | `c5d5f75f54a8116959d7c2f8e4c427d520c2d253a0a8bd520c3a3362b2137764` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/settings_actions99.py` | unregistered | `921aa248a1d9790a6face5db5c0ef1ce087eff3ff230201d3760534822c8c789` | 未登録・全体観測では完了しない |
| `packages/tools/testing/storage_evidence.py` | unregistered | `27a84f1865930517aee9f38d5f031bbe68dcea9c7979e2233a797e94319ff78c` | 未登録・全体観測では完了しない |
| `packages/tools/testing/storage_inventory.py` | independent | `dbb23859ddf9e89a8f352090a1846901b4d0d578e4f3972904d64304c28c94c0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_routes.py` | unregistered | `aaffec02bd889250a0b2aa9d0cc1c32dc487f090b9f6b213954d3f637c1bddbc` | 未登録・全体観測では完了しない |
| `packages/tools/testing/storage_trace.py` | unregistered | `65168f1af00e26358b1d32497734d57c97bf728b13769f4a2325a74eef30a7a5` | 未登録・全体観測では完了しない |
| `packages/tools/testing/synthetic_lifecycle.py` | unregistered | `9a7b60643fc87b56d5ac896da60ccbaef29215339a648ceea6d4fef0e67ccfd4` | 未登録・全体観測では完了しない |
| `packages/tools/testing/tools_cli_coverage.py` | unregistered | `8e4581d3dd2b5b1484263d7d4cb39cd5b97cf02ef957c0f661009d584c0f7486` | 未登録・全体観測では完了しない |
| `packages/tools/testing/type_detection.py` | unregistered | `ab2610e4a5d84f44f5a04a4b002744e90611451b774fbcc6b9c449cbfb797133` | 未登録・全体観測では完了しない |
| `packages/tools/testing/version_compatibility.py` | dedicated | `8444f78421a75b83dc93ee05c048a17e1b5942ff48aee93febcfa551655f50c5` | `replay` / `build/tools-cli-coverage.json` / 旧新版CLIの各局面を別プロセスで測定 |
| `packages/tools/testing/wiki_scale.py` | unregistered | `13a5ce2b05cbda9b5957a935491a3eb7ad7d997c13c22c4f767d8e545e4d7808` | 未登録・全体観測では完了しない |
| `packages/tools/testing/writer_journey99.py` | unregistered | `c37079c7f05b102e3ce11dd7ac7c5cf420ace9b92a64627d9e4758be415e2762` | 未登録・全体観測では完了しない |
| `packages/tools/verify.py` | unregistered | `40b60d7beaf4b7e00cac799116dc33af667182bbf67f406a416c0d0bf46d2b41` | 未登録・全体観測では完了しない |

## 単体測定の対象モジュール

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3380 / 3410 | 99.12％ | 90％ |
| backend | C1（分岐） | 1092 / 1138 | 95.96％ | 85％ |
| database | C0（行） | 171 / 172 | 99.42％ | 90％ |
| database | C1（分岐） | 54 / 58 | 93.10％ | 85％ |
| agent | C0（行） | 182 / 183 | 99.45％ | 90％ |
| agent | C1（分岐） | 69 / 70 | 98.57％ | 85％ |
| model | C0（行） | 1535 / 1602 | 95.82％ | 90％ |
| model | C1（分岐） | 760 / 804 | 94.53％ | 85％ |
| infra | C0（行） | 247 / 255 | 96.86％ | 90％ |
| infra | C1（分岐） | 93 / 100 | 93.00％ | 85％ |
| frontend | C0（行） | 1363 / 1421 | 95.92％ | 90％ |
| frontend | C1（分岐） | 612 / 666 | 91.89％ | 85％ |
| tools | C0（行） | 4281 / 4356 | 98.28％ | 90％ |
| tools | C1（分岐） | 2000 / 2068 | 96.71％ | 85％ |

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。
「独立」は単体でC0 90％、C1 85％を満たした対象。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py`（独立・分岐なし） | 6 / 6 | 分岐なし |
| `packages/agent/src/embeddings.py`（独立） | 81 / 82 | 29 / 30 |
| `packages/agent/src/retrieval.py`（独立） | 79 / 79 | 32 / 32 |
| `packages/agent/src/semantic.py`（独立） | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py`（独立） | 108 / 108 | 38 / 38 |
| `packages/backend/src/api.py`（独立） | 313 / 313 | 42 / 42 |
| `packages/backend/src/approval_graph.py`（独立） | 115 / 115 | 40 / 40 |
| `packages/backend/src/browser_session.py`（独立） | 44 / 44 | 12 / 12 |
| `packages/backend/src/catalog.py`（独立） | 64 / 64 | 30 / 30 |
| `packages/backend/src/cover_image.py`（独立） | 76 / 77 | 34 / 36 |
| `packages/backend/src/directory.py`（独立） | 114 / 114 | 30 / 30 |
| `packages/backend/src/errors.py`（独立） | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py`（独立） | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py`（独立） | 347 / 355 | 130 / 140 |
| `packages/backend/src/insights.py`（独立） | 105 / 105 | 40 / 40 |
| `packages/backend/src/messages.py`（独立） | 54 / 54 | 32 / 32 |
| `packages/backend/src/native_evidence.py`（独立） | 126 / 127 | 48 / 50 |
| `packages/backend/src/native_review.py`（独立） | 127 / 127 | 58 / 58 |
| `packages/backend/src/operations.py`（独立） | 124 / 124 | 45 / 46 |
| `packages/backend/src/organization_changes.py`（独立） | 130 / 132 | 49 / 54 |
| `packages/backend/src/outbox.py`（独立） | 29 / 29 | 8 / 8 |
| `packages/backend/src/publication_review_data.py`（独立） | 33 / 33 | 12 / 12 |
| `packages/backend/src/responses/common.py`（独立・分岐なし） | 6 / 6 | 分岐なし |
| `packages/backend/src/responses/documents.py`（独立・分岐なし） | 46 / 46 | 分岐なし |
| `packages/backend/src/responses/governance.py`（独立・分岐なし） | 41 / 41 | 分岐なし |
| `packages/backend/src/responses/knowledge.py`（独立・分岐なし） | 14 / 14 | 分岐なし |
| `packages/backend/src/responses/permissions.py`（独立） | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py`（独立） | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py`（独立） | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py`（独立） | 120 / 120 | 16 / 16 |
| `packages/backend/src/spreadsheet.py`（独立） | 420 / 429 | 146 / 154 |
| `packages/backend/src/verification_cleanup.py`（独立） | 64 / 64 | 40 / 40 |
| `packages/backend/src/wiki.py`（独立） | 532 / 541 | 190 / 206 |
| `packages/backend/src/worker.py`（独立） | 51 / 51 | 14 / 14 |
| `packages/database/src/store.py`（独立） | 171 / 172 | 54 / 58 |
| `packages/frontend/src/web_app/attachment_download.py`（独立） | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py`（独立） | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py`（独立） | 203 / 203 | 112 / 114 |
| `packages/frontend/src/web_app/markdown_import.py`（独立） | 144 / 145 | 80 / 82 |
| `packages/frontend/src/web_app/native_grid.py`（独立） | 603 / 651 | 232 / 272 |
| `packages/frontend/src/web_app/native_tables.py`（独立） | 237 / 246 | 128 / 138 |
| `packages/frontend/src/web_app/navigation.py`（独立） | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py`（独立） | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/reader_state.py`（独立） | 43 / 43 | 22 / 22 |
| `packages/infra/app.py` | 132 / 137 | 19 / 22 |
| `packages/infra/approval_graph_floor.py` | 115 / 118 | 74 / 78 |
| `packages/model/src/decision.py`（独立） | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py`（独立） | 245 / 250 | 130 / 132 |
| `packages/model/src/spreadsheet_data_table.py`（独立） | 222 / 222 | 99 / 100 |
| `packages/model/src/spreadsheet_formula.py`（独立） | 475 / 507 | 211 / 234 |
| `packages/model/src/spreadsheet_functions.py`（独立） | 340 / 349 | 194 / 202 |
| `packages/model/src/spreadsheet_pivot.py`（独立） | 241 / 262 | 122 / 132 |
| `packages/tools/ci/acceptance_verdict.py`（独立） | 47 / 47 | 14 / 14 |
| `packages/tools/ci/alias_history.py`（独立） | 110 / 110 | 54 / 54 |
| `packages/tools/ci/approval_graph_rollout.py`（独立） | 119 / 128 | 57 / 62 |
| `packages/tools/ci/archive_storage.py`（独立） | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py`（独立） | 112 / 112 | 56 / 56 |
| `packages/tools/ci/assurance.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py`（独立） | 26 / 26 | 4 / 4 |
| `packages/tools/ci/browser_download.py`（独立） | 115 / 115 | 47 / 48 |
| `packages/tools/ci/browser_runs.py`（独立） | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py`（独立） | 76 / 76 | 30 / 30 |
| `packages/tools/ci/cognito/index.py`（独立） | 22 / 22 | 8 / 8 |
| `packages/tools/ci/core_capture.py`（独立） | 240 / 242 | 88 / 90 |
| `packages/tools/ci/design_check.py`（独立） | 56 / 56 | 14 / 14 |
| `packages/tools/ci/evidence_inputs.py`（独立） | 134 / 134 | 78 / 80 |
| `packages/tools/ci/formal_scope.py`（独立） | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py`（独立） | 188 / 188 | 116 / 116 |
| `packages/tools/ci/guide_images.py`（独立） | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_range_probe.py`（独立） | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py`（独立） | 141 / 141 | 66 / 66 |
| `packages/tools/ci/incident.py`（独立） | 23 / 23 | 6 / 6 |
| `packages/tools/ci/monthly.py`（独立） | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_perf_receipt.py`（独立） | 72 / 73 | 29 / 30 |
| `packages/tools/ci/native_print_evidence.py`（独立） | 27 / 27 | 18 / 18 |
| `packages/tools/ci/native_spreadsheet_floor.py`（独立） | 85 / 86 | 51 / 52 |
| `packages/tools/ci/native_travel_receipt.py`（独立） | 89 / 89 | 16 / 16 |
| `packages/tools/ci/objectives.py`（独立） | 40 / 40 | 22 / 22 |
| `packages/tools/ci/production_receipt.py`（独立） | 22 / 22 | 6 / 6 |
| `packages/tools/ci/recover_evidence.py`（独立） | 46 / 46 | 24 / 24 |
| `packages/tools/ci/registry.py`（独立） | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py`（独立） | 30 / 30 | 11 / 12 |
| `packages/tools/ci/requirements.py`（独立） | 33 / 33 | 18 / 18 |
| `packages/tools/ci/sanitize_evidence.py`（独立） | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py`（独立） | 77 / 79 | 48 / 52 |
| `packages/tools/ci/suite_layout.py`（独立） | 14 / 14 | 8 / 8 |
| `packages/tools/testing/authorization_cases.py`（独立） | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py`（独立） | 84 / 84 | 26 / 26 |
| `packages/tools/testing/compare_lean.py`（独立） | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py`（独立） | 94 / 94 | 63 / 64 |
| `packages/tools/testing/coverage_gate.py`（独立） | 327 / 343 | 182 / 196 |
| `packages/tools/testing/crypto_inventory.py`（独立） | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py`（独立） | 13 / 13 | 4 / 4 |
| `packages/tools/testing/frontend_coverage_report.py`（独立） | 149 / 163 | 86 / 92 |
| `packages/tools/testing/http_contracts.py`（独立） | 191 / 208 | 136 / 152 |
| `packages/tools/testing/interruptions.py`（独立） | 9 / 9 | 2 / 2 |
| `packages/tools/testing/parameter_contract.py`（独立） | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py`（独立） | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py`（独立） | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py`（独立） | 40 / 40 | 14 / 14 |
| `packages/tools/testing/recovery_evidence.py`（独立） | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py`（独立） | 45 / 47 | 18 / 20 |
| `packages/tools/testing/request_contract.py`（独立） | 97 / 97 | 44 / 44 |
| `packages/tools/testing/screen_source.py`（独立） | 109 / 113 | 32 / 36 |
| `packages/tools/testing/storage_inventory.py`（独立） | 183 / 187 | 98 / 102 |

## 独立単体・分岐なしの検証

C0下限は必須です。C1は分岐がない実ソースと0/0の明細が一致したものだけ該当なしです。
- `packages/agent/src/candidates.py`: 候補の選別と順位はsimilarに委譲し、識別子の写像だけを行う。（正本SHA256 `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623`）
- `packages/backend/src/responses/common.py`: 共通・エラー応答は宣言型であり、型と余剰項目の判定はPydanticに委譲する。（正本SHA256 `8a2d86a0c218fecdce339f5e4f136e7fa3af243635dda460e236fa29f0461cef`）
- `packages/backend/src/responses/documents.py`: 文書・版・個人下書きの宣言型であり、省略可能な項目と厳密型をPydanticで判定する。（正本SHA256 `f8f6293abd0fbee969000f892b94f5d49743af5d054acaa47d26737a23cf3826`）
- `packages/backend/src/responses/governance.py`: 本人・組織・承認経路の宣言型であり、省略可能な項目と厳密型をPydanticで判定する。（正本SHA256 `8f7f075fcc28f7c65e23a9fed616ea134fb34ffbbdbc588ca29e6ba813142a10`）
- `packages/backend/src/responses/knowledge.py`: 知識・引用・規程応答の宣言型であり、厳密型と列挙の判定はPydanticに委譲する。（正本SHA256 `3936b073ff2b78c5018c72dd7d9a605e2c2d7eed3049f07916894968aa9f9e46`）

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
| C0（行） | 168 / 173 | 97.11％ | 90％ |
| C1（分岐） | 54 / 60 | 90.00％ | 85％ |

## ブラウザー専用の行・分岐計測

[ブラウザー実測の入力と集計](browser-coverage.json)

合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。

| 指標 | 実行数 / 対象数 | 実測 |
| --- | ---: | ---: |
| C0（行） | 4573 / 12989 | 35.21％ |
| C1（分岐） | 1758 / 6700 | 26.24％ |

## 表計算有効版の独立ブラウザー計測

[実測の全位置・各局面と元データ](native-spreadsheet-coverage.json)

表計算有効・無効の実Pyodide計測と同一配布物での位置和集合。CPythonの単体・全体ゲートとは別です。
表計算専用は全 native_ モジュールと共有表計算modelを一切除かず抽出します。
計測器付き性能操作は各幅で入力30回・派生30回・再送回復を独立実行します。回復工程に時間測定値はなく、通常版p95とは合算しません。

| 範囲 | 指標 | 実行 / 対象 | 実測 | 下限 | 判定 |
| --- | --- | ---: | ---: | ---: | --- |
| 有効・全配布 | branch | 3987/6700 | 59.51％ | 85％ | 未達 |
| 有効・全配布 | line | 9126/12989 | 70.26％ | 90％ | 未達 |
| 無効・全配布 | branch | 1758/6700 | 26.24％ | 85％ | 未達 |
| 無効・全配布 | line | 4573/12989 | 35.21％ | 90％ | 未達 |
| 全配布の位置和集合 | branch | 4811/6700 | 71.81％ | 85％ | 未達 |
| 全配布の位置和集合 | line | 10541/12989 | 81.15％ | 90％ | 未達 |
| 有効・表計算専用 | branch | 2985/4152 | 71.89％ | 85％ | 未達 |
| 有効・表計算専用 | line | 6807/8154 | 83.48％ | 90％ | 未達 |

| 表計算専用ソース | C0 実行/対象 | C1 実行/対象 |
| --- | ---: | ---: |
| `native_batch.py` | 203/242 | 106/137 |
| `native_borders.py` | 113/117 | 58/62 |
| `native_chart_ui.py` | 300/316 | 124/146 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_data_ui.py` | 233/237 | 80/87 |
| `native_export_ui.py` | 250/259 | 119/129 |
| `native_format.py` | 54/72 | 33/52 |
| `native_formula.py` | 24/32 | 12/16 |
| `native_grid.py` | 538/651 | 224/341 |
| `native_grid_ui.py` | 1137/1236 | 418/497 |
| `native_import_ui.py` | 194/204 | 49/60 |
| `native_inline_ui.py` | 207/247 | 86/120 |
| `native_merges.py` | 143/164 | 74/94 |
| `native_pivot_ui.py` | 244/293 | 109/136 |
| `native_rule_ui.py` | 211/242 | 78/109 |
| `native_state.py` | 21/21 | 5/6 |
| `native_table_ui.py` | 292/311 | 116/138 |
| `native_tables.py` | 212/246 | 110/149 |
| `spreadsheet_chart.py` | 207/250 | 110/160 |
| `spreadsheet_data_table.py` | 191/222 | 84/115 |
| `spreadsheet_display.py` | 40/42 | 21/22 |
| `spreadsheet_export.py` | 383/470 | 190/261 |
| `spreadsheet_formula.py` | 407/507 | 183/265 |
| `spreadsheet_functions.py` | 149/349 | 73/220 |
| `spreadsheet_import.py` | 419/600 | 210/366 |
| `spreadsheet_layout.py` | 88/112 | 22/45 |
| `spreadsheet_limits.py` | 27/28 | 0/0 |
| `spreadsheet_pivot.py` | 211/262 | 115/157 |
| `spreadsheet_rules.py` | 190/240 | 112/155 |
| `spreadsheet_workbook.py` | 110/166 | 63/105 |

## 配布Wasm純処理の独立単体検査

[全計測位置と独立fixture証跡](native-pyodide-unit.json)
同一配布Pyodide WASMをNodeで実行した独立純処理。ブラウザーUI、CPython単体とは合算しません。
fixture 71件・期待例外 339件。

| 検査範囲 | C0 実行/総数 | C1 実行/総数 |
| --- | ---: | ---: |
| 純処理の独立分母 | 4516/4788 | 2482/2724 |
| 全配布の分母 | 4516/12989 | 2482/6700 |
| `native_batch.py` | 215/242 | 115/137 |
| `native_borders.py` | 115/117 | 60/62 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_format.py` | 68/72 | 48/52 |
| `native_formula.py` | 18/32 | 9/16 |
| `native_grid.py` | 598/651 | 285/341 |
| `native_merges.py` | 149/164 | 77/94 |
| `native_tables.py` | 224/246 | 122/149 |
| `spreadsheet_chart.py` | 247/250 | 155/160 |
| `spreadsheet_data_table.py` | 222/222 | 114/115 |
| `spreadsheet_display.py` | 42/42 | 21/22 |
| `spreadsheet_export.py` | 453/470 | 251/261 |
| `spreadsheet_formula.py` | 476/507 | 243/265 |
| `spreadsheet_functions.py` | 340/349 | 212/220 |
| `spreadsheet_import.py` | 572/600 | 335/366 |
| `spreadsheet_layout.py` | 111/112 | 44/45 |
| `spreadsheet_limits.py` | 28/28 | 0/0 |
| `spreadsheet_pivot.py` | 243/262 | 146/157 |
| `spreadsheet_rules.py` | 228/240 | 146/155 |
| `spreadsheet_workbook.py` | 158/166 | 98/105 |

UI固有とパッケージ別の全実行率・個別分岐の未達は別掲し、純処理の合格に置き換えません。

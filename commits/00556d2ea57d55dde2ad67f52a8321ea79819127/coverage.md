# パッケージ別カバレッジ

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3568 / 3576 | 99.78％ | 90％ |
| backend | C1（分岐） | 1193 / 1216 | 98.11％ | 85％ |
| database | C0（行） | 204 / 204 | 100.00％ | 90％ |
| database | C1（分岐） | 72 / 74 | 97.30％ | 85％ |
| agent | C0（行） | 185 / 185 | 100.00％ | 90％ |
| agent | C1（分岐） | 72 / 72 | 100.00％ | 85％ |
| model | C0（行） | 3296 / 3419 | 96.40％ | 90％ |
| model | C1（分岐） | 1654 / 1742 | 94.95％ | 85％ |
| infra | C0（行） | 247 / 255 | 96.86％ | 90％ |
| infra | C1（分岐） | 93 / 100 | 93.00％ | 85％ |

## CPython全体の追加観測（全体下限の対象外）

- frontend/ covered_lines 2263 / 10037 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- frontend/ covered_branches 1034 / 3904 （PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定）
- tools/ covered_lines 13134 / 14573 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）
- tools/ covered_branches 5927 / 6408 （別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定）

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py` | 6 / 6 | 分岐なし |
| `packages/agent/src/embeddings.py` | 84 / 84 | 32 / 32 |
| `packages/agent/src/retrieval.py` | 79 / 79 | 32 / 32 |
| `packages/agent/src/semantic.py` | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py` | 108 / 108 | 38 / 38 |
| `packages/backend/src/api.py` | 346 / 346 | 55 / 58 |
| `packages/backend/src/approval_graph.py` | 115 / 115 | 40 / 40 |
| `packages/backend/src/browser_session.py` | 44 / 44 | 12 / 12 |
| `packages/backend/src/catalog.py` | 78 / 78 | 34 / 34 |
| `packages/backend/src/cover_image.py` | 77 / 77 | 35 / 36 |
| `packages/backend/src/directory.py` | 124 / 124 | 30 / 30 |
| `packages/backend/src/errors.py` | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py` | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py` | 359 / 360 | 139 / 140 |
| `packages/backend/src/insights.py` | 107 / 108 | 43 / 44 |
| `packages/backend/src/messages.py` | 54 / 54 | 32 / 32 |
| `packages/backend/src/native_evidence.py` | 128 / 129 | 48 / 50 |
| `packages/backend/src/native_review.py` | 127 / 127 | 58 / 58 |
| `packages/backend/src/operations.py` | 147 / 148 | 58 / 60 |
| `packages/backend/src/organization_changes.py` | 131 / 132 | 51 / 54 |
| `packages/backend/src/outbox.py` | 29 / 29 | 8 / 8 |
| `packages/backend/src/publication_review_data.py` | 33 / 33 | 12 / 12 |
| `packages/backend/src/responses/common.py` | 6 / 6 | 分岐なし |
| `packages/backend/src/responses/documents.py` | 46 / 46 | 分岐なし |
| `packages/backend/src/responses/governance.py` | 47 / 47 | 2 / 2 |
| `packages/backend/src/responses/knowledge.py` | 14 / 14 | 分岐なし |
| `packages/backend/src/responses/permissions.py` | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py` | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py` | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py` | 120 / 120 | 16 / 16 |
| `packages/backend/src/spreadsheet.py` | 459 / 461 | 172 / 176 |
| `packages/backend/src/verification_cleanup.py` | 64 / 64 | 40 / 40 |
| `packages/backend/src/wiki.py` | 576 / 577 | 218 / 222 |
| `packages/backend/src/worker.py` | 52 / 52 | 14 / 14 |
| `packages/database/src/store.py` | 204 / 204 | 72 / 74 |
| `packages/frontend/src/web_app/app.py` | 0 / 655 | 0 / 292 |
| `packages/frontend/src/web_app/approval_ui.py` | 0 / 271 | 0 / 112 |
| `packages/frontend/src/web_app/attachment_download.py` | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py` | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py` | 311 / 311 | 175 / 178 |
| `packages/frontend/src/web_app/governance_ui.py` | 0 / 126 | 0 / 32 |
| `packages/frontend/src/web_app/guide.py` | 2 / 2 | 分岐なし |
| `packages/frontend/src/web_app/intake_ui.py` | 0 / 190 | 0 / 50 |
| `packages/frontend/src/web_app/markdown_import.py` | 133 / 135 | 73 / 76 |
| `packages/frontend/src/web_app/native_batch.py` | 224 / 243 | 120 / 134 |
| `packages/frontend/src/web_app/native_borders.py` | 124 / 126 | 60 / 62 |
| `packages/frontend/src/web_app/native_chart_ui.py` | 0 / 316 | 0 / 108 |
| `packages/frontend/src/web_app/native_data_model.py` | 9 / 16 | 1 / 2 |
| `packages/frontend/src/web_app/native_data_ui.py` | 0 / 237 | 0 / 60 |
| `packages/frontend/src/web_app/native_export_ui.py` | 0 / 315 | 0 / 114 |
| `packages/frontend/src/web_app/native_format.py` | 73 / 94 | 40 / 62 |
| `packages/frontend/src/web_app/native_formula.py` | 30 / 32 | 12 / 14 |
| `packages/frontend/src/web_app/native_grid.py` | 641 / 683 | 255 / 290 |
| `packages/frontend/src/web_app/native_grid_ui.py` | 0 / 1252 | 0 / 370 |
| `packages/frontend/src/web_app/native_import_ui.py` | 0 / 204 | 0 / 42 |
| `packages/frontend/src/web_app/native_inline_ui.py` | 0 / 253 | 0 / 114 |
| `packages/frontend/src/web_app/native_merges.py` | 125 / 175 | 59 / 86 |
| `packages/frontend/src/web_app/native_pivot_ui.py` | 0 / 293 | 0 / 104 |
| `packages/frontend/src/web_app/native_rule_ui.py` | 0 / 242 | 0 / 72 |
| `packages/frontend/src/web_app/native_state.py` | 0 / 21 | 0 / 4 |
| `packages/frontend/src/web_app/native_table_ui.py` | 0 / 331 | 0 / 104 |
| `packages/frontend/src/web_app/native_tables.py` | 223 / 234 | 116 / 126 |
| `packages/frontend/src/web_app/navigation.py` | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py` | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/publication_review.py` | 0 / 69 | 0 / 34 |
| `packages/frontend/src/web_app/reader.py` | 6 / 195 | 2 / 60 |
| `packages/frontend/src/web_app/reader_ai.py` | 103 / 189 | 47 / 86 |
| `packages/frontend/src/web_app/reader_state.py` | 43 / 43 | 22 / 22 |
| `packages/frontend/src/web_app/review_ui.py` | 0 / 139 | 0 / 46 |
| `packages/frontend/src/web_app/rich_editor.py` | 0 / 458 | 0 / 200 |
| `packages/frontend/src/web_app/session.py` | 47 / 118 | 6 / 38 |
| `packages/frontend/src/web_app/shell.py` | 0 / 212 | 0 / 62 |
| `packages/frontend/src/web_app/ui.py` | 5 / 696 | 1 / 358 |
| `packages/frontend/src/web_app/workspace.py` | 31 / 1028 | 7 / 352 |
| `packages/infra/app.py` | 132 / 137 | 19 / 22 |
| `packages/infra/approval_graph_floor.py` | 115 / 118 | 74 / 78 |
| `packages/model/encoder/handler.py` | 0 / 29 | 0 / 4 |
| `packages/model/src/decision.py` | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py` | 246 / 251 | 130 / 132 |
| `packages/model/src/spreadsheet_data_table.py` | 222 / 222 | 99 / 100 |
| `packages/model/src/spreadsheet_display.py` | 43 / 43 | 18 / 20 |
| `packages/model/src/spreadsheet_export.py` | 527 / 543 | 264 / 274 |
| `packages/model/src/spreadsheet_formula.py` | 540 / 568 | 243 / 264 |
| `packages/model/src/spreadsheet_functions.py` | 340 / 349 | 194 / 202 |
| `packages/model/src/spreadsheet_import.py` | 599 / 622 | 326 / 348 |
| `packages/model/src/spreadsheet_layout.py` | 111 / 112 | 39 / 40 |
| `packages/model/src/spreadsheet_limits.py` | 28 / 28 | 分岐なし |
| `packages/model/src/spreadsheet_pivot.py` | 239 / 263 | 122 / 132 |
| `packages/model/src/spreadsheet_rules.py` | 231 / 240 | 134 / 140 |
| `packages/model/src/spreadsheet_workbook.py` | 158 / 166 | 81 / 86 |
| `packages/tools/build_encoder.py` | 21 / 22 | 7 / 8 |
| `packages/tools/build_frontend.py` | 114 / 173 | 34 / 60 |
| `packages/tools/build_lambda.py` | 55 / 55 | 22 / 22 |
| `packages/tools/ci/acceptance_verdict.py` | 47 / 47 | 14 / 14 |
| `packages/tools/ci/alias_history.py` | 110 / 110 | 54 / 54 |
| `packages/tools/ci/approval_graph_rollout.py` | 119 / 128 | 57 / 62 |
| `packages/tools/ci/archive_storage.py` | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py` | 112 / 112 | 56 / 56 |
| `packages/tools/ci/assurance.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py` | 26 / 26 | 4 / 4 |
| `packages/tools/ci/browser_coverage.py` | 191 / 202 | 64 / 66 |
| `packages/tools/ci/browser_download.py` | 115 / 115 | 47 / 48 |
| `packages/tools/ci/browser_runs.py` | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py` | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py` | 343 / 344 | 193 / 194 |
| `packages/tools/ci/check_text.py` | 0 / 48 | 0 / 24 |
| `packages/tools/ci/cognito/index.py` | 22 / 22 | 8 / 8 |
| `packages/tools/ci/core_capture.py` | 240 / 242 | 88 / 90 |
| `packages/tools/ci/dependencies.py` | 180 / 186 | 69 / 74 |
| `packages/tools/ci/design_check.py` | 56 / 56 | 14 / 14 |
| `packages/tools/ci/evidence_inputs.py` | 134 / 134 | 78 / 80 |
| `packages/tools/ci/formal_scope.py` | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py` | 188 / 188 | 116 / 116 |
| `packages/tools/ci/guide_images.py` | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_range_probe.py` | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py` | 141 / 141 | 66 / 66 |
| `packages/tools/ci/guide_traceability.py` | 306 / 314 | 168 / 176 |
| `packages/tools/ci/history.py` | 541 / 574 | 240 / 272 |
| `packages/tools/ci/history_impact.py` | 644 / 660 | 440 / 478 |
| `packages/tools/ci/incident.py` | 23 / 23 | 6 / 6 |
| `packages/tools/ci/lifecycle.py` | 57 / 57 | 6 / 6 |
| `packages/tools/ci/monthly.py` | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_distribution.py` | 126 / 130 | 50 / 54 |
| `packages/tools/ci/native_guide_index.py` | 82 / 82 | 43 / 44 |
| `packages/tools/ci/native_perf_receipt.py` | 72 / 73 | 29 / 30 |
| `packages/tools/ci/native_print_evidence.py` | 30 / 30 | 22 / 22 |
| `packages/tools/ci/native_pyodide_unit.py` | 120 / 121 | 46 / 48 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 275 / 283 | 68 / 72 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | 539 / 567 | 289 / 324 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 85 / 86 | 51 / 52 |
| `packages/tools/ci/native_travel_receipt.py` | 89 / 89 | 16 / 16 |
| `packages/tools/ci/objectives.py` | 40 / 40 | 22 / 22 |
| `packages/tools/ci/production_receipt.py` | 22 / 22 | 6 / 6 |
| `packages/tools/ci/provenance.py` | 190 / 225 | 75 / 100 |
| `packages/tools/ci/quint_checks.py` | 110 / 111 | 37 / 40 |
| `packages/tools/ci/reachability.py` | 423 / 436 | 255 / 264 |
| `packages/tools/ci/recover_evidence.py` | 46 / 46 | 24 / 24 |
| `packages/tools/ci/registry.py` | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py` | 30 / 30 | 11 / 12 |
| `packages/tools/ci/requirements.py` | 33 / 33 | 18 / 18 |
| `packages/tools/ci/rollout.py` | 27 / 27 | 6 / 6 |
| `packages/tools/ci/sanitize_evidence.py` | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py` | 89 / 93 | 55 / 60 |
| `packages/tools/ci/suite_layout.py` | 14 / 14 | 8 / 8 |
| `packages/tools/design_docs.py` | 217 / 218 | 113 / 114 |
| `packages/tools/log_inventory.py` | 206 / 209 | 89 / 92 |
| `packages/tools/testing/access_actions99.py` | 57 / 57 | 30 / 30 |
| `packages/tools/testing/admin_actions99.py` | 78 / 78 | 38 / 38 |
| `packages/tools/testing/approval_graph_compatibility.py` | 0 / 181 | 0 / 20 |
| `packages/tools/testing/archive_policy96.py` | 44 / 44 | 22 / 22 |
| `packages/tools/testing/audit_scale.py` | 34 / 36 | 8 / 8 |
| `packages/tools/testing/authorization_cases.py` | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py` | 84 / 84 | 26 / 26 |
| `packages/tools/testing/browser_actions.py` | 58 / 58 | 26 / 26 |
| `packages/tools/testing/browser_contract.py` | 172 / 173 | 67 / 68 |
| `packages/tools/testing/cedar_observations.py` | 29 / 29 | 8 / 8 |
| `packages/tools/testing/compare_lean.py` | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py` | 117 / 117 | 78 / 78 |
| `packages/tools/testing/coverage_gate.py` | 422 / 436 | 215 / 228 |
| `packages/tools/testing/crypto_inventory.py` | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py` | 13 / 13 | 4 / 4 |
| `packages/tools/testing/encoder_journey.py` | 46 / 176 | 7 / 24 |
| `packages/tools/testing/encoder_probe.py` | 0 / 56 | 0 / 14 |
| `packages/tools/testing/encoder_unit.py` | 62 / 152 | 20 / 42 |
| `packages/tools/testing/evidence.py` | 127 / 128 | 54 / 56 |
| `packages/tools/testing/failure_delivery.py` | 54 / 102 | 14 / 18 |
| `packages/tools/testing/frontend_build_coverage.py` | 115 / 116 | 41 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py` | 50 / 50 | 10 / 10 |
| `packages/tools/testing/frontend_coverage_report.py` | 158 / 163 | 87 / 92 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 171 / 172 | 67 / 68 |
| `packages/tools/testing/graph_policy96.py` | 39 / 39 | 20 / 20 |
| `packages/tools/testing/http_contracts.py` | 205 / 212 | 150 / 156 |
| `packages/tools/testing/http_trace.py` | 588 / 612 | 304 / 328 |
| `packages/tools/testing/interruptions.py` | 9 / 9 | 2 / 2 |
| `packages/tools/testing/lambda_build_coverage.py` | 168 / 171 | 58 / 62 |
| `packages/tools/testing/lifecycle_policy96.py` | 61 / 61 | 30 / 30 |
| `packages/tools/testing/mutation.py` | 65 / 66 | 17 / 18 |
| `packages/tools/testing/native_policy96.py` | 32 / 32 | 18 / 18 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 19 / 241 | 1 / 32 |
| `packages/tools/testing/operations_policy96.py` | 46 / 46 | 30 / 30 |
| `packages/tools/testing/paging_evidence.py` | 42 / 44 | 24 / 26 |
| `packages/tools/testing/parameter_contract.py` | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py` | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py` | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py` | 40 / 40 | 14 / 14 |
| `packages/tools/testing/reader_actions99.py` | 34 / 35 | 17 / 18 |
| `packages/tools/testing/reader_journey99.py` | 75 / 75 | 38 / 38 |
| `packages/tools/testing/recovery.py` | 287 / 295 | 47 / 52 |
| `packages/tools/testing/recovery_evidence.py` | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py` | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py` | 24 / 24 | 4 / 4 |
| `packages/tools/testing/remaining_policy96.py` | 72 / 72 | 40 / 40 |
| `packages/tools/testing/request_contract.py` | 107 / 107 | 46 / 46 |
| `packages/tools/testing/screen_routes.py` | 104 / 105 | 55 / 56 |
| `packages/tools/testing/screen_source.py` | 179 / 183 | 74 / 78 |
| `packages/tools/testing/settings_actions99.py` | 66 / 66 | 28 / 28 |
| `packages/tools/testing/storage_evidence.py` | 68 / 68 | 32 / 32 |
| `packages/tools/testing/storage_inventory.py` | 210 / 214 | 111 / 114 |
| `packages/tools/testing/storage_routes.py` | 92 / 94 | 45 / 48 |
| `packages/tools/testing/storage_trace.py` | 158 / 158 | 71 / 72 |
| `packages/tools/testing/synthetic_lifecycle.py` | 136 / 388 | 15 / 44 |
| `packages/tools/testing/tools_cli_coverage.py` | 190 / 190 | 60 / 60 |
| `packages/tools/testing/type_detection.py` | 55 / 55 | 26 / 26 |
| `packages/tools/testing/version_compatibility.py` | 16 / 92 | 1 / 18 |
| `packages/tools/testing/wiki_scale.py` | 87 / 87 | 26 / 26 |
| `packages/tools/testing/writer_journey99.py` | 61 / 61 | 30 / 30 |
| `packages/tools/verify.py` | 141 / 144 | 33 / 34 |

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
| `packages/tools/build_encoder.py` | 単体下限の対象 |
| `packages/tools/build_frontend.py` | 画面配布・オフライン再生成CLIの専用計測 |
| `packages/tools/build_lambda.py` | Lambda・DSQL Layerビルドの専用単体・実ビルド計測 |
| `packages/tools/ci/acceptance_verdict.py` | 単体下限の対象 |
| `packages/tools/ci/alias_history.py` | 単体下限の対象 |
| `packages/tools/ci/approval_graph_rollout.py` | 単体下限の対象 |
| `packages/tools/ci/archive_storage.py` | 単体下限の対象 |
| `packages/tools/ci/artifact_source.py` | 単体下限の対象 |
| `packages/tools/ci/assurance.py` | 単体下限の対象 |
| `packages/tools/ci/auth_smoke.py` | 単体下限の対象 |
| `packages/tools/ci/browser_coverage.py` | 単体下限の対象 |
| `packages/tools/ci/browser_download.py` | 単体下限の対象 |
| `packages/tools/ci/browser_runs.py` | 単体下限の対象 |
| `packages/tools/ci/browser_trace.py` | 単体下限の対象 |
| `packages/tools/ci/capacity.py` | 単体下限の対象 |
| `packages/tools/ci/check_text.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/ci/cognito/index.py` | 単体下限の対象 |
| `packages/tools/ci/core_capture.py` | 単体下限の対象 |
| `packages/tools/ci/dependencies.py` | 単体下限の対象 |
| `packages/tools/ci/design_check.py` | 単体下限の対象 |
| `packages/tools/ci/evidence_inputs.py` | 単体下限の対象 |
| `packages/tools/ci/formal_scope.py` | 単体下限の対象 |
| `packages/tools/ci/gates.py` | 単体下限の対象 |
| `packages/tools/ci/guide_images.py` | 単体下限の対象 |
| `packages/tools/ci/guide_range_probe.py` | 単体下限の対象 |
| `packages/tools/ci/guide_stage_ranges.py` | 単体下限の対象 |
| `packages/tools/ci/guide_traceability.py` | 単体下限の対象 |
| `packages/tools/ci/history.py` | 単体下限の対象 |
| `packages/tools/ci/history_impact.py` | 単体下限の対象 |
| `packages/tools/ci/incident.py` | 単体下限の対象 |
| `packages/tools/ci/lifecycle.py` | 単体下限の対象 |
| `packages/tools/ci/monthly.py` | 単体下限の対象 |
| `packages/tools/ci/native_distribution.py` | 単体下限の対象 |
| `packages/tools/ci/native_guide_index.py` | 単体下限の対象 |
| `packages/tools/ci/native_perf_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/native_print_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/native_pyodide_unit.py` | 単体下限の対象 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 単体下限の対象 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | 単体下限の対象 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 単体下限の対象 |
| `packages/tools/ci/native_travel_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/objectives.py` | 単体下限の対象 |
| `packages/tools/ci/production_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/provenance.py` | 配布・公開証跡の専用計測（別プロセス含む） |
| `packages/tools/ci/quint_checks.py` | 単体下限の対象 |
| `packages/tools/ci/reachability.py` | 単体下限の対象 |
| `packages/tools/ci/recover_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/registry.py` | 単体下限の対象 |
| `packages/tools/ci/release.py` | 単体下限の対象 |
| `packages/tools/ci/requirements.py` | 単体下限の対象 |
| `packages/tools/ci/rollout.py` | 単体下限の対象 |
| `packages/tools/ci/sanitize_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/screen_privacy.py` | 単体下限の対象 |
| `packages/tools/ci/source_policy.py` | 単体下限の対象 |
| `packages/tools/ci/suite_layout.py` | 単体下限の対象 |
| `packages/tools/design_docs.py` | 単体下限の対象 |
| `packages/tools/log_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/access_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/admin_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/approval_graph_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/archive_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/audit_scale.py` | 単体下限の対象 |
| `packages/tools/testing/authorization_cases.py` | 単体下限の対象 |
| `packages/tools/testing/body_contract.py` | 単体下限の対象 |
| `packages/tools/testing/browser_actions.py` | 単体下限の対象 |
| `packages/tools/testing/browser_contract.py` | 単体下限の対象 |
| `packages/tools/testing/cedar_observations.py` | 単体下限の対象 |
| `packages/tools/testing/compare_lean.py` | 単体下限の対象 |
| `packages/tools/testing/condition_results.py` | 単体下限の対象 |
| `packages/tools/testing/coverage_gate.py` | 単体下限の対象 |
| `packages/tools/testing/crypto_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/decision_orders.py` | 単体下限の対象 |
| `packages/tools/testing/encoder_journey.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_probe.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/encoder_unit.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/evidence.py` | 単体下限の対象 |
| `packages/tools/testing/failure_delivery.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/frontend_build_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_coverage_boot.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_coverage_report.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 単体下限の対象 |
| `packages/tools/testing/graph_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/http_contracts.py` | 単体下限の対象 |
| `packages/tools/testing/http_trace.py` | 単体下限の対象 |
| `packages/tools/testing/interruptions.py` | 単体下限の対象 |
| `packages/tools/testing/lambda_build_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/lifecycle_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/mutation.py` | 単体下限の対象 |
| `packages/tools/testing/native_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/operations_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/paging_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/parameter_contract.py` | 単体下限の対象 |
| `packages/tools/testing/permission_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/provenance_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/publication_replay.py` | 単体下限の対象 |
| `packages/tools/testing/reader_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/reader_journey99.py` | 単体下限の対象 |
| `packages/tools/testing/recovery.py` | 単体下限の対象 |
| `packages/tools/testing/recovery_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/regression.py` | 単体下限の対象 |
| `packages/tools/testing/release_drill.py` | 単体下限の対象 |
| `packages/tools/testing/remaining_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/request_contract.py` | 単体下限の対象 |
| `packages/tools/testing/screen_routes.py` | 単体下限の対象 |
| `packages/tools/testing/screen_source.py` | 単体下限の対象 |
| `packages/tools/testing/settings_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/storage_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/storage_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/storage_routes.py` | 単体下限の対象 |
| `packages/tools/testing/storage_trace.py` | 単体下限の対象 |
| `packages/tools/testing/synthetic_lifecycle.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |
| `packages/tools/testing/tools_cli_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/type_detection.py` | 単体下限の対象 |
| `packages/tools/testing/version_compatibility.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/testing/wiki_scale.py` | 単体下限の対象 |
| `packages/tools/testing/writer_journey99.py` | 単体下限の対象 |
| `packages/tools/verify.py` | 単体下限の対象 |

### 独立単体・専用計測・未登録の母集団

測定対象の分類。個別証跡を未照合のため合格を意味しない。
- independent: 156ファイル
- package_unit: 2ファイル
- dedicated: 50ファイル
- unregistered: 0ファイル

| 正本 | 区分 | SHA256 | 必要な証跡（producer / artifact / 判定範囲） |
| --- | --- | --- | --- |
| `packages/agent/src/candidates.py` | independent | `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/embeddings.py` | independent | `ca38358ca819ab5773be91dc0cf2df283f3deaa6c729efe3fff27c473527f39e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/retrieval.py` | independent | `619ef7c1df67f2c6f33943415d8d2d6f5b5677579e2ab79b5672e0384aba4b0f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/semantic.py` | independent | `730bc571c9530ff5773422eb9f67dd2044013870e9205a3c1d02bb13033c7ad4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/activity.py` | independent | `2d8291fa357a6da84f33b52a76dca797ff8f1dcb49e9dc890ab7adad1d2db622` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/api.py` | independent | `a706738f8687a923d3ae4293c0f6120daefa87f403475b5ca8bb9e09f4b42d14` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/approval_graph.py` | independent | `a032c6ef548b0ddb7ee936f5077a584faf1b722c539016c36140c2ed01a01e13` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/browser_session.py` | independent | `e0b8f1a001b7ed1d6d95c2bc152972eb7c399d2c7b088c5f91eed8f68950d7df` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/catalog.py` | independent | `4bded70f686185366cc3ee9f04b38d9b379b211a1e4355708ea4a0e54c58de01` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/cover_image.py` | independent | `d731e944e94f1912ffb4d93d5a1a39e2bc89301f08b59f2510774f94bb817722` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/directory.py` | independent | `ef1ce4de659339c416528e3c2857e290bffd2fc9f6856c2c86c74aacd68cf3d4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/errors.py` | independent | `922df6ef9050cf94488dfe3f9dc5d9150342014926894636d49375df7de33ddc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/event_log.py` | independent | `2e25c23cb26cf9d1607fa00ee3412e8e7b90d99a7cc102d34563578003fb5c88` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/governance.py` | independent | `541862b1bae31ab452a24f79f332124db3da9d1a196815202dd02b0a65ca0957` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/insights.py` | independent | `a20c4f1f29602179748496deca17547c733d8ca36822ebdaeb565dbba82d0ac4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/messages.py` | independent | `a308d7e99ec56d403fb5c7395d9beb1c712704b4aacd616034ec18bf8cfd4231` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_evidence.py` | independent | `27c2773002c961de4aa368e911981c09c121545400f08a18f31a89f4ff5513eb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_review.py` | independent | `cee8a015bf0724a36723ec90943c3bb1794b8556f9132726488caef8141fdaaa` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/operations.py` | independent | `19b63e7a7a1f9a537d15401c398dd068c75a6784c61ae42afa0513d2b8860167` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/organization_changes.py` | independent | `f810610c7b00e5596b5c158be1f40e08230fbd3e6cb9121303f1d282dc9f4a9f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/outbox.py` | independent | `62c1463becbb7aff848658e8862f99fcede50e3b28f9c13e39f2a239e33ece22` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/publication_review_data.py` | independent | `23aa1b3bf4986455b1376cd50d46e60a4cd432c8a7acff70ac5ad5f1e69862d7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/common.py` | independent | `8a2d86a0c218fecdce339f5e4f136e7fa3af243635dda460e236fa29f0461cef` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/documents.py` | independent | `f8f6293abd0fbee969000f892b94f5d49743af5d054acaa47d26737a23cf3826` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/governance.py` | independent | `c4dde26d2a6fcc3ede41f9f60e79e135e7918b3cef653ed9f03fa9cd24679107` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/knowledge.py` | independent | `3936b073ff2b78c5018c72dd7d9a605e2c2d7eed3049f07916894968aa9f9e46` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/permissions.py` | independent | `0c41206fe156455f627cbedb01b1773ec87e7cf7baa699224d1c4fb20e64f430` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/security.py` | independent | `3d6b1cbca77ee05c87ec9502636b41e55487cdf5244e8612c6cbe0aea4bb3428` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/reviews.py` | independent | `e086c8ded86df8e004e9b05b7bc923796c977e4f9e7fc8f5c6b876fa3f81d69b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/schemas.py` | independent | `11650701b6a2aea2828222e340027cf0c86406e92ac8951319fa3d6b1a73f30e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/spreadsheet.py` | independent | `07efa49061abed31b8a351bfb9d838c206f4971034ad74163c5c9f63dc705cdb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/verification_cleanup.py` | independent | `89195093657fc3b59485e5e1d8c874241b74ae6ebb3a2c041ef9b5161cfeee4f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/wiki.py` | independent | `f79ad4912aafcb5f72d54b03121480e7b5c48dd470c98e044e4270d4451f961f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/worker.py` | independent | `8ae35c300c12bc094f3fcf2589e5ac481521e556205645950f3824da8f0437fb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/database/src/store.py` | independent | `6288eb2197090458b8bb05ffc8631765267d437d5deace87b1ccce17b31e3799` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/frontend/src/web_app/app.py` | dedicated | `4fb57ee66c04f3107d3788aacc0df0ef0e3089dd6fcdaf0972f05464311da28b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/approval_ui.py` | dedicated | `4bc50b42213e1194ecfb900c2f2dce4e4f3636138991b7f4417b00f1ddb92f27` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/attachment_download.py` | independent | `a5eb31a6714ec780d19657ee22b96ec02207175baa84b1b139658a36c98ec26f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/dashboard_inputs.py` | independent | `35c9ae96a0dd3919d92906318ffe66f47c61134a7747dcb64c9e42fda3347e6f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/editor.py` | independent | `edd3e894ddedbe9ea7c6a7b9ff194c0d85e976e3d70ea9822b5dd9929c277171` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/governance_ui.py` | dedicated | `4ee43915a31985f43406ce621d8cdd08505344a70d292a7e81a4f45bf5b647a3` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/guide.py` | dedicated | `b85bf830290be78192c7c31f675f7999003a086b2923d1b5966ded5f72e8be7b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/intake_ui.py` | dedicated | `11a6a373d043636fb2fd9e975a2a2bb974d9014a5a80caaed588332fa9b50415` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/markdown_import.py` | independent | `3cf80a513a8b5836cff759b980a1a1e295a053491f1258bee6164218b235cc2d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_batch.py` | dedicated | `ec6ca75443ebcca97bad8fb79378041bfa9c1ce86cfc0d2866b699cb94604235` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_borders.py` | dedicated | `e46b2f4c8ce8996f06a79e1943d572dbc95116d644247aa688f83652dc0813e0` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_chart_ui.py` | dedicated | `701192d970c0f944a1adb3a54ce862b31e7a2e463683e6c673d9934f2795f149` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_data_model.py` | dedicated | `bb3f30726ba99752b3606519edba2ed937b71b06e67fc5451da37aedc9bcbf8f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_data_ui.py` | dedicated | `4af7dcffcd0ee2fe11d6a89be9722d337d6cc55b526b6fb8b4d09755d699f9dd` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_export_ui.py` | dedicated | `e9521b174a4d26daacd6846ddd28ef90d3604867765fceeb672c831209ba250f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_format.py` | dedicated | `583875c58c48dd60a56a2c9b885bcea0e8adde6347094e37ebe7cd7795d719b5` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_formula.py` | dedicated | `bd13ad54d33d7f8df70fbdea9ba88da837d254690f73deea52b9f58eec1964c4` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid.py` | independent | `b6a85d696e27496e4a6c3079ff26cd27d1a0254ff900fc31993387212c0279d1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid_ui.py` | dedicated | `ff228fdb4f94bdfcb2d553a6c8fa31a8173ef62ac02f85eeacd43272640d8814` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_import_ui.py` | dedicated | `af0a92e590cc9a0e3b56a5259ceddff1b49014a08fdb8ffe76d80718c5c07be1` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_inline_ui.py` | dedicated | `e780a75f6d26c925a555091f561a1d083a4861ce050287ef87c353f05163c0af` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_merges.py` | dedicated | `53268ec238a73b5344f89f95440125bf965fe936aaabaa64584ad62c9848fe8c` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_pivot_ui.py` | dedicated | `b787f37db41c8760ff1d20cbc6d0cae10dcab750b20a04899b6cef04d25aba6e` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_rule_ui.py` | dedicated | `532f0facf797655f1d9c0733a9cb5be02290a693ba3137a9af1bf1f73c24a7e9` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_state.py` | dedicated | `7f8d09947b29b72d8bf0970da6e36947da8ad068d06ce471a5e9ecf9e05ef844` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_table_ui.py` | dedicated | `034e0ed7dc770284749403e0417ccdb6b0094f7f24a4a9d6f8e49e187f152b42` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_tables.py` | independent | `b7c0380ffcc722c773a600bf22b1ad3761e46f760e5fa90f010a48df33aeeab9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/navigation.py` | independent | `6f3be0ac2259bc52791fb4a0dda6f3229ed9906144cdaa39e89aff680f3d7cff` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/organization_inputs.py` | independent | `85cd4f2ea5e014b82fb89f2d6c728fc6b0db195d596fd97c125d43ab3d5497f3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/publication_review.py` | dedicated | `134373136739d0606e0b7c98e0cd1632d6165525b26402cfc0c8d16929ba2861` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader.py` | dedicated | `41f9cae5daf0318b797388cf5f115d769a10315752aef84274cc5427b951579a` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader_ai.py` | dedicated | `f82bd1fce0c994a912e9a4a687928f01261174c761906c3950a31d346ac8339b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/reader_state.py` | independent | `7cb83fe4cf284e078b787e737ed7c3887b0690a3a8904869e96b4c01a49be1ea` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/review_ui.py` | dedicated | `f2a16e57571e31b406a0ca830a18a8dff830669f4d04ab7d67ff477fdb0b7d00` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/rich_editor.py` | dedicated | `fb44866052b801c0261cec3c141016bd5c5b618ff666edabbf28dae2f4e1f717` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/session.py` | dedicated | `8303bcaed294d63fa3ff2e3bb2fa942c6b70d729b3496fd41d37ae4dd23e3e7d` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/shell.py` | dedicated | `3118c272ed163f82145d92769f5c0aa3cfe60a99f3ec0771826bf302bd078ce0` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/ui.py` | dedicated | `50ea9a5fc4716ee287f46e7f5062994c0938c758894d3764d608c4c1905441e5` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/workspace.py` | dedicated | `b9ba6c3ee6c2aa8943a418b57dc91003594173924e057ae3cfe4188cd33d7ddf` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/infra/app.py` | package_unit | `51d59bb47b2c2ac4add1b7b7d98f8604dd58733a8595efce8b54e6eade9f519c` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/infra/approval_graph_floor.py` | package_unit | `889ed27fa38cf93eae02eaf60b4fe0f1e7b71a52b3b2d691c6ae8a54b0bb813c` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/model/encoder/handler.py` | dedicated | `6d87ac8a0254006bf9ecbddc0678628a5604e84b79a4f01897e762828a6409f1` | `distribution` / `build/evidence/encoder-unit-coverage.json` / 固定encoderロック・モデル資材と各処理を単体で照合 |
| `packages/model/src/decision.py` | independent | `2f00b52435a0c127d722fc8de41fc97e8aadc1669abcb481e29437131c381143` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/model/src/spreadsheet_chart.py` | independent | `bab1bf1abea4b1655ede6cb66a2e19474dba3c1d7a4aaa813e26d4999969913d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_data_table.py` | independent | `47b2a060f583037bb5dddfab376a2a1fcb04629e26888f61b6e76046ec22d104` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_display.py` | dedicated | `e9103f2db8692b19f5eea2af20fd72e2fd1e9e5198b3662b7140f320fbd48e1f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_export.py` | dedicated | `52b500755394fe43e54810cd990b573b82d3d85efa4f9919e17d8a8f9a0a392b` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_formula.py` | independent | `eee7683c0dbebac2b94e6b24da4e383fe97a8452b3d8fa33708a16257abbd66b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_functions.py` | independent | `9b27d6d935f7d451598082bfcd338b6e93426f9790c4d5f13514a2eccfaa1380` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_import.py` | dedicated | `327731a69acf9600697c388389a11cf967a03758fe97b57f10deed64889f061c` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_layout.py` | dedicated | `2f5ec3b1079a72981faeaea20953610f2d000ea650f54d161091435991aa13d7` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_limits.py` | dedicated | `02537052daed6f55e291c97a9bfc9ae2586c0eb474e898e51b1a26f1557c73c6` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_pivot.py` | independent | `43645d45c435a88e27e5127116382cc038c37d52e0e0a5672156ddb30502e0a5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_rules.py` | dedicated | `f79ae25948660ba0d9054f56275a2d9572ba02a1163c7d3879ef0705bddaaaef` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_workbook.py` | dedicated | `c85480586cb7f8e1f665e9713a8c221899b7950e394634ba8f8952da1dee7769` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/tools/build_encoder.py` | independent | `8fdba2f87a3ec85c42e634dbbb8115ca5c0566804cb45ac1096c9bc329c34f0a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/build_frontend.py` | dedicated | `5db35100126f3d45a1c24cd1fdb90305a61c55f6dbcb14c63c4415057ead1b77` | `distribution` / `build/evidence/frontend-build-coverage.json` / 実CLIの再生成・拒否を子プロセスで測定 |
| `packages/tools/build_lambda.py` | dedicated | `ef5db0cd67810407bc02c682f4c458d071257ad2a7d7d812689bc9d8443bbdbb` | `distribution` / `build/evidence/lambda-build-coverage.json` / 独立単体と実Layer再生成を別測定 |
| `packages/tools/ci/acceptance_verdict.py` | independent | `5c395bcaf8c540513092b6519240b833db78afecc3d337caa1d57711fc02b53d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/alias_history.py` | independent | `a28d128834453981d9234586b7b4ccfff4ff9b5a70ac8de9ecf95c39a4515d8c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/approval_graph_rollout.py` | independent | `ecda2b5a40e3139b9195a9c84c2070b62ef324d5aa551db4dffc82d3a4ee3cd5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/archive_storage.py` | independent | `f2f37f0c88b96ad365aed61b0a3c63d75fe68d9eb5ad3890dced8a67461f01b6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/artifact_source.py` | independent | `53140ac237849d2ad48b36589c272015241b7a9f03ca82338aed9b1209b0ca18` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/assurance.py` | independent | `297e9129bf921625586f0d1950900cae06f83d4c1618230f0d4288500f150de5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/auth_smoke.py` | independent | `fab9706e43bb0e856c0540f037d64722feffe49dfb22432a3626f686b172b2fe` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_coverage.py` | independent | `8a15b99947a4dc7aa837230b0ff76f81a41d0b37ed4d0cd0144e2b58a91ba899` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_download.py` | independent | `5e3720eeee47905e2f6676e56cdbd9293b88016f2eb3458d175c87f56cfd5c49` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_runs.py` | independent | `1b25d11d3a3565a773be1ac0af756681fa6de1eae02ce56a2b2fae68dd3eb710` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_trace.py` | independent | `4c2008ecdf22a032b2a444a369c3142d455abe2576cee42d3d40e626a030cfde` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/capacity.py` | independent | `3ec2aa23dd04b06304b5e08ba6f89cea6f4b968086d30c67b2ecef5ecc280f75` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/check_text.py` | dedicated | `c3933cf34e314aaeb1fa395028adf3e4df277dc62c50b95eea332792e68c098a` | `replay` / `build/tools-cli-coverage.json` / 実Git CLIの正常・拒否位置を測定 |
| `packages/tools/ci/cognito/index.py` | independent | `d90c7f027e66fd96930c06b2043fb5179812630c4557dece1039c45788f450ed` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/core_capture.py` | independent | `734ce26780188c23e99ea3e6b4f68ea8a0b67d4bdb521b4a6f544f25f81d7458` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/dependencies.py` | independent | `032e09c727f850082e43582beb5eba946185e5f57fb502ca440090ac9b673961` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/design_check.py` | independent | `2c460121eb416573a5d8cfa09a8efaca3b0f6d469e19a432f97718ddf8ca768f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/evidence_inputs.py` | independent | `5c8e408f2e39eb8cd81d05041951bc0c972750601f7007cfd7bf51887fd5e863` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/formal_scope.py` | independent | `aa6d5e1761bc026c0036d3a3d2757b5aa95144ed397b8edf756277b2cd6c003b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/gates.py` | independent | `2cea738b6acfe50e49cb943b06010a1d1531b8671aed6daafd784e91654993a8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_images.py` | independent | `238c395f57a129422450220e75ff105984c6989164fb79894353a22c39cf633c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_range_probe.py` | independent | `94f1367e878469c1e3729bc46ac0c26414ab8e4af096cba3859989be3201abf8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_stage_ranges.py` | independent | `435ae9464bfe8bbc4c9410915f055915eae8bf63d77c77bc20552b0701ff4ce1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_traceability.py` | independent | `fc9825a065385d6116e03e5d4cc9935d48880c060fd9c1016911b3ddbe5a9ab7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/history.py` | independent | `581073b042a840b58af35fb8962018e427dd18dde213066ebbab09acae7e4997` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/history_impact.py` | independent | `cbce40806bb6e8f13f1c6e3a9d38f2366f5c44ef034f499517e90114f74f90f1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/incident.py` | independent | `25bbc1ecf4c4e96d8ea335d7219ae1e9bab4f92a950c40f586a63f19a4a24329` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/lifecycle.py` | independent | `0756b4cf143b0bfb2c30c020979d09b807427ccf2b9008050a8dbf86bef66e45` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/monthly.py` | independent | `79b2db87b06620248c7440f4416febd961516182cffa68bf6220759043c37009` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_distribution.py` | independent | `71d51573bba310832538c630d946fd4543b9eac2a91ef6a3bc7cec04f6155a30` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_guide_index.py` | independent | `e6f1647da9764b5d9c8b8076a12dd39862415ee17ea7d885ecce31166fff558e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_perf_receipt.py` | independent | `010659dfb82710b2cd6ba58085b7fcee82ea87feac3dc83fe760e60756666655` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_print_evidence.py` | independent | `be7ee0516e483c993d55b8d991e6a99690b5594eefb22037810d4e336b2765ba` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_pyodide_unit.py` | independent | `50cb5a416776cd65276d77f35334f3666a8ce9b4665d2f988279ecab5160f83c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_browser.py` | independent | `4ea1bd7dcb2694bb36a3136375dc1817f09978194b9a9a7b6408b71c67dff599` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | independent | `da6fc53c4b1ae0a12444e3d259ff741da01327b0c06d7eaa33f23e77bb99fb5d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_floor.py` | independent | `b045d88f7a937ba9b9b660038d53d56a3a9907f76d561d5195225156f2ba7254` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_travel_receipt.py` | independent | `71e0b720dde9888c010176db5b045395f839547c12c7161e65c1a008523260c1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/objectives.py` | independent | `dfe400696f104637afe257924209530949f3bc1f5ac096add1bec930ef9ec2f2` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/production_receipt.py` | independent | `b8da2b2dcce8c778850944143ca87186b1adbe40df678f05dd3eeeb68090cbb8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/provenance.py` | dedicated | `9961671bc65d1de2aa07e5e68e3cbecf1717f5c0a06db9f4f0c086fac2c5e599` | `architecture` / `build/provenance-coverage.json` / 別プロセスを含む証跡の実ソース明細 |
| `packages/tools/ci/quint_checks.py` | independent | `2a098075cd999011a273f787bf6f665c30828de79f900a9d1e2e308819437685` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/reachability.py` | independent | `942bda840854739e9462543e3bc88b9078b2779a865370f8a460643c1fb686c6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/recover_evidence.py` | independent | `27189a6914037855abac0c755dbd239b2217f60f653e37cd6436c4da5c80c4d5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/registry.py` | independent | `83cdb718e8b5bafbd697af63422149013a9b856371f58dd75eae659f632d0bfb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/release.py` | independent | `daa12072492ce83a76d7cc7a726f85a0ca11b6a753e2122fb093057a4afd67c8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/requirements.py` | independent | `0f9fa94abacf3ff3622fca73b1c0793d7f9ab956e510e2c1991570096784ca2a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/rollout.py` | independent | `092666b4a46eb73eeb34a4922583f81b519b16df81c122e9d9fe85b33b9f8776` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/sanitize_evidence.py` | independent | `f262500e150ff669a3199e66c73577983199c65c408f5ecb3064ccec372766d8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/screen_privacy.py` | independent | `4ae1beeb32dc3782521b4f0f5a45e144554d92f1395231bf738fa91a973d8a4e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/source_policy.py` | independent | `56bdb1e8e0708277837f27385d899f1bfa746f161dd7b13eefa047fad88db2a4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/suite_layout.py` | independent | `ca619508a7760bef31dc077941245c2adabe4b40cf2f7c459ae2847ff079766f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/design_docs.py` | independent | `f6ce29b37a909f51f843c7b211096f39b6ae72ab4b5f801407c2a4de4076d901` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/log_inventory.py` | independent | `829ef733f124a5c39530e2b60244ebe7a11e4562d6c1771c02d06021d3e87f53` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/access_actions99.py` | independent | `3475c1b8c2e6e8478d7ad3abecd016d38d5c54934ce0415d1c6146b7e4f663e5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/admin_actions99.py` | independent | `9fa14dae6e958f9cb44d2917a8d49c78c52a4bd8b73311cb21dca196856cc722` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/approval_graph_compatibility.py` | dedicated | `50e6cbadb87f4b3d3d0b72754cb10618c55ff9e9e3d99d7b457835b0642c19dd` | `replay` / `build/evidence/compatibility-tools-coverage.json` / 旧・新版の同一DB実CLI/子処理を独立位置別に測定 |
| `packages/tools/testing/archive_policy96.py` | independent | `62d5150757c748525acc0777578acff1b8dc37ae7f155a11f76cbacdb04b4c5b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/audit_scale.py` | independent | `87a7214b26e9141387ef9e220455c5ab0db2afd456c67d55b97c58db94dada42` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/authorization_cases.py` | independent | `d0c372860e35111bb2e0a91924df15aef3c4d959ee5c3898c76e905ded6bb4c8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/body_contract.py` | independent | `084e65167be1ff69427f5e063adf71792a0319b3b8557572ff3a4527fd575c4c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/browser_actions.py` | independent | `d31bf58019172493d9f8d2cb89ef290921e46a1917d771310f632c38c9001419` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/browser_contract.py` | independent | `e40ac7ec39226fe13a940baea4f83acadd330f7db3fa24384b1d0546379337d5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/cedar_observations.py` | independent | `9ab4f130abd28eb168a49c1824bc81e21b73c73789247fea63756dddd23f7445` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/compare_lean.py` | independent | `e8b3486c245cefa2c81252e9f46a6b835eae557f812fc8384d9aabe1fc3bce70` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/condition_results.py` | independent | `1ed7afb1cac229cd3bc667ba663a34dbe805a5038d5639ecda28f5d728cc98d5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/coverage_gate.py` | independent | `dd2f403e220283da557ded4c11512e898fe379624ed48ceea1edaaa4d5d2b3a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/crypto_inventory.py` | independent | `843e63bacf76141ed758681b39d2d4df60ff088cda474cf3db16703445d7fb9f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/decision_orders.py` | independent | `f683b1604352819e101b0293a101ae6a7ecba2040fb8fc5584c00e8a207cb8a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/encoder_journey.py` | dedicated | `8583d9c30abed9872946a0d3da74c67bc5045b120a4a793ce06091c3c39dc75a` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/encoder_probe.py` | dedicated | `2302900885bc71e14d219ea884eb67a6fcace454c43cbae882f1292a4903b11d` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/encoder_unit.py` | dedicated | `0802696981877690f5f1d36fb3346369f3d0d88298247babde57bcdb33a5c3b5` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/evidence.py` | independent | `493aca1873628199a6a998b7e51895d5f39c46f7349ffaab06369f4873a4a79a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/failure_delivery.py` | dedicated | `277550d310452d0ea2b6313f49d6fdd6caa8b57d0acd8011e1e9e37d0b3a97fd` | `architecture` / `build/failure-delivery-coverage.json` / 既存ロック済み実Moto障害配信と独立フィルター境界検査の位置別測定（実AWSではない） |
| `packages/tools/testing/frontend_build_coverage.py` | independent | `1ac2f9691e3c8e5e7e7e6cca2ec1a2e064e955312626c08058c92f05fe681aea` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_coverage_boot.py` | independent | `84b77517d9e255b08231e2b4e02dd5436227f7656bbcfc9d97408d2ad8ff6319` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_coverage_report.py` | independent | `d28d38048d82f3d7bb531423a5c0c6e2c620ef39c2597984367b710c70852bd4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_pyodide_unit.py` | independent | `b6c267bf536030e5ef856e8ce62a0e27a0f9c90f41a405bf0760b9666c666648` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/graph_policy96.py` | independent | `099adf5587f948c7e46efe87d27e02b5f6682232f754718a86a9963bbf047ec0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/http_contracts.py` | independent | `338290755ae2ecb13087a3f5323749976e38dde689ea2ff08bf55ab12530ba3a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/http_trace.py` | independent | `9bc2e0af1a3a6526aba43298cc7bdbcaf7605aa6d7cc6ac10564559273cbcfef` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/interruptions.py` | independent | `30b5bbc1bf41170aecb4140fa10221a1f5dda0b7de6920e878bda97f2ed3ef26` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/lambda_build_coverage.py` | independent | `18de748925fe82beb752826106ef78c39689f8f111af1313b5b2c559de0f5108` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/lifecycle_policy96.py` | independent | `e5084440c30dcb6770bd1c665ec589cbe9f9257e67c0c6386909c8d1ea31b187` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/mutation.py` | independent | `0d0173f1bded31e38f4e000e2d47654e0193f7239e5bb00e9e57e1e81e5c648c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/native_policy96.py` | independent | `60294c79909c5c0c4ef897149baa2a6793a7e5a552084d0af877f4c77eea6108` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | dedicated | `c3144f02c1e3f168b43dc4944f2bae22e8b280037d5ade4bc989c24d209b3553` | `replay` / `build/evidence/compatibility-tools-coverage.json` / 旧・新版の同一DB実CLI/子処理を独立位置別に測定 |
| `packages/tools/testing/operations_policy96.py` | independent | `7cba328c45dfe189661d950cb9d96d02526e795f76914aadd24e6a94d00350ed` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/paging_evidence.py` | independent | `8b150a03082cffafca4416bc76ca1f386ac1a47ca7efb96cc3e852f509ab64ed` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/parameter_contract.py` | independent | `aa0f8086c8a8a85f3e5431061f776f30ff16633b0bcf15ef0bfcfc6d31fdebdc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/permission_inventory.py` | independent | `d0bb704605267680817358ef8af3ae65ded78a97ee1cbbd8bb216801d72e333f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/provenance_coverage.py` | independent | `280f4cb56418a9c19363dcec438801a69ce22b0f5a264ff844321534efa3bf74` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/publication_replay.py` | independent | `c32f5a1cdc87f63ceeea942fd247fd7624fd014d623c86744d61fe42da38910a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/reader_actions99.py` | independent | `95b794819005332a8c82e83b6623d55fa23030c44deb5f9a6b1e27431e92de47` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/reader_journey99.py` | independent | `d3765b615a81f2617988e12ed1d6d15846e721c45d3af248e605d6f906cfa7cc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/recovery.py` | independent | `29df3a90b7a81a85c878639fa4a06597dca3d0affedba8866d12a0abe781b275` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/recovery_evidence.py` | independent | `c87bd1697e5e4fe7d7fab595ed3ead2a47103d81683c522c58a0feaaf92b8233` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/regression.py` | independent | `197ad5d2c36befd7c122b94e2c8adba0ccd853f9f46e96560676add8bef30276` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/release_drill.py` | independent | `9c1f060fe22048a2fe165311aedb2fb44b8710f9748bfcb63c0ab04a166bc1f0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/remaining_policy96.py` | independent | `50b1731e300bd32b7eedde7307f4a5db443d3ff851ce2b9b81981ed4fdb588cc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/request_contract.py` | independent | `392cbd92a9680c559276ef8003b66633a90974ce353c585369f1fc4a64d64cf0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/screen_routes.py` | independent | `f6ff5dce26e43a18ca93a16dce75b6786b23a2f1c195472c8cbba8cc7bf7e5dc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/screen_source.py` | independent | `ca76aba15f880f83badcb9378cd892d0e6d299295e51ce1aa1772b1b242b2e8d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/settings_actions99.py` | independent | `921aa248a1d9790a6face5db5c0ef1ce087eff3ff230201d3760534822c8c789` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_evidence.py` | independent | `52af96491ae43ca4c38723641967982084188d8daf6411f7d1ee03d15f99f746` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_inventory.py` | independent | `4c604e3f0c30fc7775ecc2ed3997a73f6b3a87b2c68be25f95afbb71f3de6748` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_routes.py` | independent | `aaffec02bd889250a0b2aa9d0cc1c32dc487f090b9f6b213954d3f637c1bddbc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_trace.py` | independent | `2c5afc4d3ac68b5fb351d677defe90c8324f7b07a28d5a0b7e583a37451c7d4c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/synthetic_lifecycle.py` | dedicated | `8ff1fb864642b9f42ba0b9ca0471420c191e87f0873691888f5abd3ce153491e` | `architecture` / `build/synthetic-lifecycle-coverage.json` / 既存の実Moto経路と合成構成の正負検査を同一ソースで位置別に測定 |
| `packages/tools/testing/tools_cli_coverage.py` | independent | `8e4581d3dd2b5b1484263d7d4cb39cd5b97cf02ef957c0f661009d584c0f7486` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/type_detection.py` | independent | `ab2610e4a5d84f44f5a04a4b002744e90611451b774fbcc6b9c449cbfb797133` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/version_compatibility.py` | dedicated | `8444f78421a75b83dc93ee05c048a17e1b5942ff48aee93febcfa551655f50c5` | `replay` / `build/tools-cli-coverage.json` / 旧新版CLIの各局面を別プロセスで測定 |
| `packages/tools/testing/wiki_scale.py` | independent | `13a5ce2b05cbda9b5957a935491a3eb7ad7d997c13c22c4f767d8e545e4d7808` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/writer_journey99.py` | independent | `c37079c7f05b102e3ce11dd7ac7c5cf420ace9b92a64627d9e4758be415e2762` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/verify.py` | independent | `93006cfaba153d0d2a944e0d9eff581d8a0a9e470d2f0f0da6d16f30097e1344` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |

## 単体測定の対象モジュール

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3522 / 3576 | 98.49％ | 90％ |
| backend | C1（分岐） | 1147 / 1216 | 94.33％ | 85％ |
| database | C0（行） | 200 / 204 | 98.04％ | 90％ |
| database | C1（分岐） | 68 / 74 | 91.89％ | 85％ |
| agent | C0（行） | 185 / 185 | 100.00％ | 90％ |
| agent | C1（分岐） | 72 / 72 | 100.00％ | 85％ |
| model | C0（行） | 1590 / 1665 | 95.50％ | 90％ |
| model | C1（分岐） | 788 / 834 | 94.48％ | 85％ |
| infra | C0（行） | 247 / 255 | 96.86％ | 90％ |
| infra | C1（分岐） | 93 / 100 | 93.00％ | 85％ |
| frontend | C0（行） | 1482 / 1539 | 96.30％ | 90％ |
| frontend | C1（分岐） | 677 / 730 | 92.74％ | 85％ |
| tools | C0（行） | 12393 / 12684 | 97.71％ | 90％ |
| tools | C1（分岐） | 5694 / 5990 | 95.06％ | 85％ |

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。
「独立」は単体でC0 90％、C1 85％を満たした対象。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py`（独立・分岐なし） | 6 / 6 | 分岐なし |
| `packages/agent/src/embeddings.py`（独立） | 84 / 84 | 32 / 32 |
| `packages/agent/src/retrieval.py`（独立） | 79 / 79 | 32 / 32 |
| `packages/agent/src/semantic.py`（独立） | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py`（独立） | 108 / 108 | 38 / 38 |
| `packages/backend/src/api.py`（独立） | 345 / 346 | 53 / 58 |
| `packages/backend/src/approval_graph.py`（独立） | 115 / 115 | 40 / 40 |
| `packages/backend/src/browser_session.py`（独立） | 44 / 44 | 12 / 12 |
| `packages/backend/src/catalog.py`（独立） | 78 / 78 | 34 / 34 |
| `packages/backend/src/cover_image.py`（独立） | 76 / 77 | 34 / 36 |
| `packages/backend/src/directory.py`（独立） | 124 / 124 | 30 / 30 |
| `packages/backend/src/errors.py`（独立） | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py`（独立） | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py`（独立） | 354 / 360 | 131 / 140 |
| `packages/backend/src/insights.py`（独立） | 106 / 108 | 42 / 44 |
| `packages/backend/src/messages.py`（独立） | 54 / 54 | 32 / 32 |
| `packages/backend/src/native_evidence.py`（独立） | 128 / 129 | 48 / 50 |
| `packages/backend/src/native_review.py`（独立） | 127 / 127 | 58 / 58 |
| `packages/backend/src/operations.py`（独立） | 147 / 148 | 58 / 60 |
| `packages/backend/src/organization_changes.py`（独立） | 130 / 132 | 49 / 54 |
| `packages/backend/src/outbox.py`（独立） | 29 / 29 | 8 / 8 |
| `packages/backend/src/publication_review_data.py`（独立） | 33 / 33 | 12 / 12 |
| `packages/backend/src/responses/common.py`（独立・分岐なし） | 6 / 6 | 分岐なし |
| `packages/backend/src/responses/documents.py`（独立・分岐なし） | 46 / 46 | 分岐なし |
| `packages/backend/src/responses/governance.py`（独立） | 47 / 47 | 2 / 2 |
| `packages/backend/src/responses/knowledge.py`（独立・分岐なし） | 14 / 14 | 分岐なし |
| `packages/backend/src/responses/permissions.py`（独立） | 8 / 8 | 6 / 6 |
| `packages/backend/src/responses/security.py`（独立） | 26 / 26 | 14 / 16 |
| `packages/backend/src/reviews.py`（独立） | 52 / 52 | 6 / 6 |
| `packages/backend/src/schemas.py`（独立） | 120 / 120 | 16 / 16 |
| `packages/backend/src/spreadsheet.py`（独立） | 437 / 461 | 153 / 176 |
| `packages/backend/src/verification_cleanup.py`（独立） | 64 / 64 | 40 / 40 |
| `packages/backend/src/wiki.py`（独立） | 561 / 577 | 205 / 222 |
| `packages/backend/src/worker.py`（独立） | 52 / 52 | 14 / 14 |
| `packages/database/src/store.py`（独立） | 200 / 204 | 68 / 74 |
| `packages/frontend/src/web_app/attachment_download.py`（独立） | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/dashboard_inputs.py`（独立） | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/editor.py`（独立） | 311 / 311 | 175 / 178 |
| `packages/frontend/src/web_app/markdown_import.py`（独立） | 133 / 135 | 73 / 76 |
| `packages/frontend/src/web_app/native_grid.py`（独立） | 639 / 683 | 253 / 290 |
| `packages/frontend/src/web_app/native_tables.py`（独立） | 223 / 234 | 116 / 126 |
| `packages/frontend/src/web_app/navigation.py`（独立） | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/organization_inputs.py`（独立） | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/reader_state.py`（独立） | 43 / 43 | 22 / 22 |
| `packages/infra/app.py` | 132 / 137 | 19 / 22 |
| `packages/infra/approval_graph_floor.py` | 115 / 118 | 74 / 78 |
| `packages/model/src/decision.py`（独立） | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py`（独立） | 246 / 251 | 130 / 132 |
| `packages/model/src/spreadsheet_data_table.py`（独立） | 222 / 222 | 99 / 100 |
| `packages/model/src/spreadsheet_formula.py`（独立） | 531 / 568 | 239 / 264 |
| `packages/model/src/spreadsheet_functions.py`（独立） | 340 / 349 | 194 / 202 |
| `packages/model/src/spreadsheet_pivot.py`（独立） | 239 / 263 | 122 / 132 |
| `packages/tools/build_encoder.py`（独立） | 21 / 22 | 7 / 8 |
| `packages/tools/ci/acceptance_verdict.py`（独立） | 47 / 47 | 14 / 14 |
| `packages/tools/ci/alias_history.py`（独立） | 110 / 110 | 54 / 54 |
| `packages/tools/ci/approval_graph_rollout.py`（独立） | 119 / 128 | 57 / 62 |
| `packages/tools/ci/archive_storage.py`（独立） | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py`（独立） | 112 / 112 | 56 / 56 |
| `packages/tools/ci/assurance.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py`（独立） | 26 / 26 | 4 / 4 |
| `packages/tools/ci/browser_coverage.py`（独立） | 191 / 202 | 64 / 66 |
| `packages/tools/ci/browser_download.py`（独立） | 115 / 115 | 47 / 48 |
| `packages/tools/ci/browser_runs.py`（独立） | 100 / 100 | 36 / 36 |
| `packages/tools/ci/browser_trace.py`（独立） | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py`（独立） | 328 / 344 | 177 / 194 |
| `packages/tools/ci/cognito/index.py`（独立） | 22 / 22 | 8 / 8 |
| `packages/tools/ci/core_capture.py`（独立） | 240 / 242 | 88 / 90 |
| `packages/tools/ci/dependencies.py`（独立） | 180 / 186 | 69 / 74 |
| `packages/tools/ci/design_check.py`（独立） | 56 / 56 | 14 / 14 |
| `packages/tools/ci/evidence_inputs.py`（独立） | 134 / 134 | 78 / 80 |
| `packages/tools/ci/formal_scope.py`（独立） | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py`（独立） | 188 / 188 | 116 / 116 |
| `packages/tools/ci/guide_images.py`（独立） | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_range_probe.py`（独立） | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py`（独立） | 141 / 141 | 66 / 66 |
| `packages/tools/ci/guide_traceability.py`（独立） | 305 / 314 | 167 / 176 |
| `packages/tools/ci/history.py`（独立） | 541 / 574 | 240 / 272 |
| `packages/tools/ci/history_impact.py`（独立） | 644 / 660 | 440 / 478 |
| `packages/tools/ci/incident.py`（独立） | 23 / 23 | 6 / 6 |
| `packages/tools/ci/lifecycle.py`（独立） | 57 / 57 | 6 / 6 |
| `packages/tools/ci/monthly.py`（独立） | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_distribution.py`（独立） | 124 / 130 | 48 / 54 |
| `packages/tools/ci/native_guide_index.py`（独立） | 82 / 82 | 43 / 44 |
| `packages/tools/ci/native_perf_receipt.py`（独立） | 72 / 73 | 29 / 30 |
| `packages/tools/ci/native_print_evidence.py`（独立） | 29 / 30 | 21 / 22 |
| `packages/tools/ci/native_pyodide_unit.py`（独立） | 120 / 121 | 46 / 48 |
| `packages/tools/ci/native_spreadsheet_browser.py`（独立） | 275 / 283 | 68 / 72 |
| `packages/tools/ci/native_spreadsheet_coverage.py`（独立） | 539 / 567 | 289 / 324 |
| `packages/tools/ci/native_spreadsheet_floor.py`（独立） | 85 / 86 | 51 / 52 |
| `packages/tools/ci/native_travel_receipt.py`（独立） | 89 / 89 | 16 / 16 |
| `packages/tools/ci/objectives.py`（独立） | 40 / 40 | 22 / 22 |
| `packages/tools/ci/production_receipt.py`（独立） | 22 / 22 | 6 / 6 |
| `packages/tools/ci/quint_checks.py`（独立） | 110 / 111 | 37 / 40 |
| `packages/tools/ci/reachability.py`（独立） | 423 / 436 | 255 / 264 |
| `packages/tools/ci/recover_evidence.py`（独立） | 46 / 46 | 24 / 24 |
| `packages/tools/ci/registry.py`（独立） | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py`（独立） | 30 / 30 | 11 / 12 |
| `packages/tools/ci/requirements.py`（独立） | 33 / 33 | 18 / 18 |
| `packages/tools/ci/rollout.py`（独立） | 27 / 27 | 6 / 6 |
| `packages/tools/ci/sanitize_evidence.py`（独立） | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py`（独立） | 89 / 93 | 55 / 60 |
| `packages/tools/ci/suite_layout.py`（独立） | 14 / 14 | 8 / 8 |
| `packages/tools/design_docs.py`（独立） | 217 / 218 | 113 / 114 |
| `packages/tools/log_inventory.py`（独立） | 204 / 209 | 87 / 92 |
| `packages/tools/testing/access_actions99.py`（独立） | 57 / 57 | 30 / 30 |
| `packages/tools/testing/admin_actions99.py`（独立） | 78 / 78 | 38 / 38 |
| `packages/tools/testing/archive_policy96.py`（独立） | 44 / 44 | 22 / 22 |
| `packages/tools/testing/audit_scale.py`（独立） | 34 / 36 | 8 / 8 |
| `packages/tools/testing/authorization_cases.py`（独立） | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py`（独立） | 84 / 84 | 26 / 26 |
| `packages/tools/testing/browser_actions.py`（独立） | 58 / 58 | 26 / 26 |
| `packages/tools/testing/browser_contract.py`（独立） | 172 / 173 | 67 / 68 |
| `packages/tools/testing/cedar_observations.py`（独立） | 29 / 29 | 8 / 8 |
| `packages/tools/testing/compare_lean.py`（独立） | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py`（独立） | 117 / 117 | 78 / 78 |
| `packages/tools/testing/coverage_gate.py`（独立） | 422 / 436 | 215 / 228 |
| `packages/tools/testing/crypto_inventory.py`（独立） | 97 / 100 | 36 / 40 |
| `packages/tools/testing/decision_orders.py`（独立） | 13 / 13 | 4 / 4 |
| `packages/tools/testing/evidence.py`（独立） | 127 / 128 | 54 / 56 |
| `packages/tools/testing/frontend_build_coverage.py`（独立） | 112 / 116 | 38 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py`（独立） | 50 / 50 | 10 / 10 |
| `packages/tools/testing/frontend_coverage_report.py`（独立） | 149 / 163 | 86 / 92 |
| `packages/tools/testing/frontend_pyodide_unit.py`（独立） | 171 / 172 | 67 / 68 |
| `packages/tools/testing/graph_policy96.py`（独立） | 39 / 39 | 20 / 20 |
| `packages/tools/testing/http_contracts.py`（独立） | 194 / 212 | 139 / 156 |
| `packages/tools/testing/http_trace.py`（独立） | 588 / 612 | 304 / 328 |
| `packages/tools/testing/interruptions.py`（独立） | 9 / 9 | 2 / 2 |
| `packages/tools/testing/lambda_build_coverage.py`（独立） | 168 / 171 | 58 / 62 |
| `packages/tools/testing/lifecycle_policy96.py`（独立） | 61 / 61 | 30 / 30 |
| `packages/tools/testing/mutation.py`（独立） | 65 / 66 | 17 / 18 |
| `packages/tools/testing/native_policy96.py`（独立） | 32 / 32 | 18 / 18 |
| `packages/tools/testing/operations_policy96.py`（独立） | 46 / 46 | 30 / 30 |
| `packages/tools/testing/paging_evidence.py`（独立） | 42 / 44 | 24 / 26 |
| `packages/tools/testing/parameter_contract.py`（独立） | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py`（独立） | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py`（独立） | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py`（独立） | 40 / 40 | 14 / 14 |
| `packages/tools/testing/reader_actions99.py`（独立） | 34 / 35 | 17 / 18 |
| `packages/tools/testing/reader_journey99.py`（独立） | 75 / 75 | 38 / 38 |
| `packages/tools/testing/recovery.py`（独立） | 287 / 295 | 47 / 52 |
| `packages/tools/testing/recovery_evidence.py`（独立） | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py`（独立） | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py`（独立） | 24 / 24 | 4 / 4 |
| `packages/tools/testing/remaining_policy96.py`（独立） | 72 / 72 | 40 / 40 |
| `packages/tools/testing/request_contract.py`（独立） | 107 / 107 | 46 / 46 |
| `packages/tools/testing/screen_routes.py`（独立） | 104 / 105 | 55 / 56 |
| `packages/tools/testing/screen_source.py`（独立） | 179 / 183 | 74 / 78 |
| `packages/tools/testing/settings_actions99.py`（独立） | 66 / 66 | 28 / 28 |
| `packages/tools/testing/storage_evidence.py`（独立） | 68 / 68 | 32 / 32 |
| `packages/tools/testing/storage_inventory.py`（独立） | 205 / 214 | 106 / 114 |
| `packages/tools/testing/storage_routes.py`（独立） | 92 / 94 | 45 / 48 |
| `packages/tools/testing/storage_trace.py`（独立） | 158 / 158 | 69 / 72 |
| `packages/tools/testing/tools_cli_coverage.py`（独立） | 190 / 190 | 60 / 60 |
| `packages/tools/testing/type_detection.py`（独立） | 55 / 55 | 26 / 26 |
| `packages/tools/testing/wiki_scale.py`（独立） | 87 / 87 | 26 / 26 |
| `packages/tools/testing/writer_journey99.py`（独立） | 61 / 61 | 30 / 30 |
| `packages/tools/verify.py`（独立） | 141 / 144 | 33 / 34 |

## 独立単体・分岐なしの検証

C0下限は必須です。C1は分岐がない実ソースと0/0の明細が一致したものだけ該当なしです。
- `packages/agent/src/candidates.py`: 候補の選別と順位はsimilarに委譲し、識別子の写像だけを行う。（正本SHA256 `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623`）
- `packages/backend/src/responses/common.py`: 共通・エラー応答は宣言型であり、型と余剰項目の判定はPydanticに委譲する。（正本SHA256 `8a2d86a0c218fecdce339f5e4f136e7fa3af243635dda460e236fa29f0461cef`）
- `packages/backend/src/responses/documents.py`: 文書・版・個人下書きの宣言型であり、省略可能な項目と厳密型をPydanticで判定する。（正本SHA256 `f8f6293abd0fbee969000f892b94f5d49743af5d054acaa47d26737a23cf3826`）
- `packages/backend/src/responses/knowledge.py`: 知識・引用・規程応答の宣言型であり、厳密型と列挙の判定はPydanticに委譲する。（正本SHA256 `3936b073ff2b78c5018c72dd7d9a605e2c2d7eed3049f07916894968aa9f9e46`）

## 配布したエンコーダーの専用単体計測

[単体の実測値](encoder-unit-coverage.json)・[実モデルの順位](encoder.json)

専用ロックでビルドした配布物のPythonソースが対象です。ネイティブライブラリ内部やAWS上の実行は網羅率に含みません。

| 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | ---: | ---: | ---: |
| C0（行） | 29 / 29 | 100.00％ | 90％ |
| C1（分岐） | 4 / 4 | 100.00％ | 85％ |

## エンコーダー検査器の独立単体計測

[全計測位置](encoder-tools-coverage.json)

| 対象 | C0 | C1 |
| --- | ---: | ---: |
| packages/tools/testing/encoder_journey.py | 175/176 | 21/24 |
| packages/tools/testing/encoder_probe.py | 56/56 | 13/14 |
| packages/tools/testing/encoder_unit.py | 150/152 | 40/42 |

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

## 合成ライフサイクル検査器の独立位置別計測

[全計測位置](synthetic-lifecycle-coverage.json)・[実合成経路と未実行境界](synthetic-lifecycle.json)

| 対象 | C0 | C1 |
| --- | ---: | ---: |
| packages/tools/testing/synthetic_lifecycle.py | 382/388 | 39/44 |

## 合成障害配信検査器の独立位置別計測

[全計測位置](failure-delivery-coverage.json)・[合成障害配信原本](failure-delivery.json)

| 対象 | C0 | C1 |
| --- | ---: | ---: |
| packages/tools/testing/failure_delivery.py | 102/102 | 18/18 |

## 旧版・新版の互換検査器の独立位置別計測

[全計測位置](compatibility-tools-coverage.json)・[承認原本](approval-graph-compatibility.json)・[表計算原本](native-spreadsheet-compatibility.json)
同じ合成DBで新旧版を接続した実HTTPと、検査器自身の行・分岐です。本番有効化ではありません。

| 対象 | C0 | C1 |
| --- | ---: | ---: |
| packages/tools/testing/approval_graph_compatibility.py | 180/181 | 18/20 |
| packages/tools/testing/native_spreadsheet_compatibility.py | 240/241 | 30/32 |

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
| C0（行） | 4665 / 13446 | 34.69％ |
| C1（分岐） | 1781 / 6954 | 25.61％ |

## 表計算有効版の独立ブラウザー計測

[実測の全位置・各局面と元データ](native-spreadsheet-coverage.json)

表計算有効・無効の実Pyodide計測と同一配布物での位置和集合。CPythonの単体・全体ゲートとは別です。
表計算専用は全 native_ モジュールと共有表計算modelを一切除かず抽出します。
計測器付き性能操作は各幅で入力30回・派生30回・再送回復を独立実行します。回復工程に時間測定値はなく、通常版p95とは合算しません。

| 範囲 | 指標 | 実行 / 対象 | 実測 | 下限 | 判定 |
| --- | --- | ---: | ---: | ---: | --- |
| 有効・全配布 | branch | 4208/6954 | 60.51％ | 85％ | 未達 |
| 有効・全配布 | line | 9563/13446 | 71.12％ | 90％ | 未達 |
| 無効・全配布 | branch | 1781/6954 | 25.61％ | 85％ | 未達 |
| 無効・全配布 | line | 4665/13446 | 34.69％ | 90％ | 未達 |
| 全配布の位置和集合 | branch | 5040/6954 | 72.48％ | 85％ | 未達 |
| 全配布の位置和集合 | line | 10988/13446 | 81.72％ | 90％ | 未達 |
| 有効・表計算専用 | branch | 3159/4320 | 73.12％ | 85％ | 未達 |
| 有効・表計算専用 | line | 7149/8474 | 84.36％ | 90％ | 未達 |

| 表計算専用ソース | C0 実行/対象 | C1 実行/対象 |
| --- | ---: | ---: |
| `native_batch.py` | 209/243 | 112/138 |
| `native_borders.py` | 122/126 | 58/62 |
| `native_chart_ui.py` | 300/316 | 124/146 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_data_ui.py` | 233/237 | 80/87 |
| `native_export_ui.py` | 300/315 | 133/149 |
| `native_format.py` | 75/94 | 43/62 |
| `native_formula.py` | 24/32 | 12/16 |
| `native_grid.py` | 583/683 | 249/359 |
| `native_grid_ui.py` | 1173/1252 | 441/511 |
| `native_import_ui.py` | 194/204 | 49/60 |
| `native_inline_ui.py` | 212/253 | 91/126 |
| `native_merges.py` | 157/175 | 82/97 |
| `native_pivot_ui.py` | 244/293 | 109/136 |
| `native_rule_ui.py` | 214/242 | 79/109 |
| `native_state.py` | 21/21 | 5/6 |
| `native_table_ui.py` | 306/331 | 126/156 |
| `native_tables.py` | 201/234 | 101/137 |
| `spreadsheet_chart.py` | 208/251 | 110/160 |
| `spreadsheet_data_table.py` | 194/222 | 86/115 |
| `spreadsheet_display.py` | 41/43 | 21/22 |
| `spreadsheet_export.py` | 455/543 | 234/308 |
| `spreadsheet_formula.py` | 463/568 | 210/295 |
| `spreadsheet_functions.py` | 149/349 | 73/220 |
| `spreadsheet_import.py` | 432/622 | 215/379 |
| `spreadsheet_layout.py` | 90/112 | 24/45 |
| `spreadsheet_limits.py` | 27/28 | 0/0 |
| `spreadsheet_pivot.py` | 212/263 | 115/157 |
| `spreadsheet_rules.py` | 191/240 | 113/155 |
| `spreadsheet_workbook.py` | 110/166 | 63/105 |

## 配布Wasm純処理の独立単体検査

[全計測位置と独立fixture証跡](native-pyodide-unit.json)
同一配布Pyodide WASMをNodeで実行した独立純処理。ブラウザーUI、CPython単体とは合算しません。
fixture 81件・期待例外 398件。

| 検査範囲 | C0 実行/総数 | C1 実行/総数 |
| --- | ---: | ---: |
| 純処理の独立分母 | 5095/5321 | 2826/3029 |
| 全配布の分母 | 5095/13446 | 2826/6954 |
| `editor.py` | 310/311 | 191/195 |
| `native_batch.py` | 227/243 | 127/138 |
| `native_borders.py` | 124/126 | 60/62 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_format.py` | 89/94 | 58/62 |
| `native_formula.py` | 30/32 | 14/16 |
| `native_grid.py` | 641/683 | 314/359 |
| `native_merges.py` | 168/175 | 87/97 |
| `native_tables.py` | 221/234 | 122/137 |
| `spreadsheet_chart.py` | 248/251 | 155/160 |
| `spreadsheet_data_table.py` | 222/222 | 114/115 |
| `spreadsheet_display.py` | 43/43 | 21/22 |
| `spreadsheet_export.py` | 525/543 | 296/308 |
| `spreadsheet_formula.py` | 539/568 | 273/295 |
| `spreadsheet_functions.py` | 340/349 | 212/220 |
| `spreadsheet_import.py` | 593/622 | 347/379 |
| `spreadsheet_layout.py` | 111/112 | 44/45 |
| `spreadsheet_limits.py` | 28/28 | 0/0 |
| `spreadsheet_pivot.py` | 241/263 | 146/157 |
| `spreadsheet_rules.py` | 228/240 | 146/155 |
| `spreadsheet_workbook.py` | 158/166 | 98/105 |

UI固有とパッケージ別の全実行率・個別分岐の未達は別掲し、純処理の合格に置き換えません。

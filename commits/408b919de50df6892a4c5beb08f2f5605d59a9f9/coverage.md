# パッケージ別カバレッジ

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3948 / 3963 | 99.62％ | 90％ |
| backend | C1（分岐） | 1317 / 1340 | 98.28％ | 85％ |
| database | C0（行） | 308 / 310 | 99.35％ | 90％ |
| database | C1（分岐） | 122 / 126 | 96.83％ | 85％ |
| agent | C0（行） | 185 / 185 | 100.00％ | 90％ |
| agent | C1（分岐） | 72 / 72 | 100.00％ | 85％ |
| model | C0（行） | 3455 / 3563 | 96.97％ | 90％ |
| model | C1（分岐） | 1738 / 1810 | 96.02％ | 85％ |
| infra | C0（行） | 314 / 327 | 96.02％ | 90％ |
| infra | C1（分岐） | 123 / 132 | 93.18％ | 85％ |
| frontend | C0（行） | 1638 / 1697 | 96.52％ | 90％ |
| frontend | C1（分岐） | 764 / 818 | 93.40％ | 85％ |
| tools | C0（行） | 20361 / 22040 | 92.38％ | 90％ |
| tools | C1（分岐） | 9224 / 9816 | 93.97％ | 85％ |

全体の下限は7パッケージそれぞれで判定します。toolsは子プロセス専用の正本を含む全件です。
frontendはCPythonで単体を実行する正本の全体実測です。ブラウザー専用分は分けて示します。

## ブラウザー専用ファイルのCPython観測（全体下限の対象外）

- frontend/ covered_lines 950 / 9338 （ブラウザー実測は専用証跡に記録）
- frontend/ covered_branches 434 / 3464 （ブラウザー実測は専用証跡に記録）

## ファイル別の観測値

Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。

| ファイル | C0（行） | C1（分岐） |
| --- | ---: | ---: |
| `packages/agent/src/candidates.py` | 6 / 6 | 分岐なし |
| `packages/agent/src/embeddings.py` | 84 / 84 | 32 / 32 |
| `packages/agent/src/retrieval.py` | 79 / 79 | 32 / 32 |
| `packages/agent/src/semantic.py` | 16 / 16 | 8 / 8 |
| `packages/backend/src/activity.py` | 108 / 108 | 38 / 38 |
| `packages/backend/src/api.py` | 46 / 46 | 2 / 2 |
| `packages/backend/src/apis/announcements.py` | 22 / 22 | 分岐なし |
| `packages/backend/src/apis/approvals.py` | 35 / 35 | 2 / 2 |
| `packages/backend/src/apis/documents.py` | 63 / 63 | 2 / 2 |
| `packages/backend/src/apis/inquiries.py` | 30 / 30 | 2 / 2 |
| `packages/backend/src/apis/knowledge.py` | 21 / 21 | 4 / 4 |
| `packages/backend/src/apis/organizations.py` | 31 / 31 | 分岐なし |
| `packages/backend/src/apis/profiles.py` | 33 / 33 | 4 / 4 |
| `packages/backend/src/apis/publication.py` | 22 / 22 | 分岐なし |
| `packages/backend/src/apis/regulations.py` | 23 / 23 | 分岐なし |
| `packages/backend/src/apis/reports.py` | 20 / 20 | 分岐なし |
| `packages/backend/src/approval_graph.py` | 115 / 115 | 40 / 40 |
| `packages/backend/src/authentication.py` | 54 / 54 | 16 / 16 |
| `packages/backend/src/browser_session.py` | 48 / 48 | 12 / 12 |
| `packages/backend/src/catalog.py` | 174 / 174 | 72 / 72 |
| `packages/backend/src/core/citations.py` | 54 / 54 | 28 / 28 |
| `packages/backend/src/cover_image.py` | 77 / 77 | 35 / 36 |
| `packages/backend/src/directory.py` | 124 / 124 | 30 / 30 |
| `packages/backend/src/errors.py` | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py` | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py` | 359 / 360 | 139 / 140 |
| `packages/backend/src/insights.py` | 107 / 108 | 43 / 44 |
| `packages/backend/src/messages.py` | 55 / 55 | 32 / 32 |
| `packages/backend/src/native_activation.py` | 51 / 53 | 14 / 16 |
| `packages/backend/src/native_evidence.py` | 128 / 129 | 48 / 50 |
| `packages/backend/src/native_review.py` | 134 / 134 | 60 / 60 |
| `packages/backend/src/operations.py` | 153 / 154 | 62 / 64 |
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
| `packages/backend/src/schemas.py` | 125 / 125 | 18 / 18 |
| `packages/backend/src/spreadsheet.py` | 485 / 487 | 190 / 192 |
| `packages/backend/src/verification_cleanup.py` | 134 / 137 | 83 / 86 |
| `packages/backend/src/wiki.py` | 581 / 584 | 216 / 220 |
| `packages/backend/src/worker.py` | 53 / 53 | 14 / 14 |
| `packages/database/src/objects.py` | 26 / 26 | 6 / 6 |
| `packages/database/src/store.py` | 282 / 284 | 116 / 120 |
| `packages/frontend/src/web_app/actions/attachment_download.py` | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/actions/markdown_import.py` | 133 / 135 | 73 / 76 |
| `packages/frontend/src/web_app/actions/reader_ai.py` | 103 / 189 | 47 / 86 |
| `packages/frontend/src/web_app/apis/session.py` | 47 / 118 | 6 / 38 |
| `packages/frontend/src/web_app/app.py` | 0 / 638 | 0 / 280 |
| `packages/frontend/src/web_app/components/approval_ui.py` | 59 / 306 | 36 / 128 |
| `packages/frontend/src/web_app/components/controls.py` | 49 / 49 | 24 / 24 |
| `packages/frontend/src/web_app/components/publication_review.py` | 0 / 69 | 0 / 34 |
| `packages/frontend/src/web_app/components/shell.py` | 0 / 213 | 0 / 62 |
| `packages/frontend/src/web_app/components/ui.py` | 5 / 695 | 1 / 358 |
| `packages/frontend/src/web_app/editor.py` | 312 / 312 | 175 / 178 |
| `packages/frontend/src/web_app/native_batch.py` | 227 / 248 | 121 / 134 |
| `packages/frontend/src/web_app/native_borders.py` | 124 / 126 | 60 / 62 |
| `packages/frontend/src/web_app/native_chart_ui.py` | 0 / 385 | 0 / 136 |
| `packages/frontend/src/web_app/native_data_model.py` | 9 / 16 | 1 / 2 |
| `packages/frontend/src/web_app/native_data_ui.py` | 0 / 284 | 0 / 80 |
| `packages/frontend/src/web_app/native_export_ui.py` | 0 / 413 | 0 / 150 |
| `packages/frontend/src/web_app/native_format.py` | 78 / 95 | 44 / 62 |
| `packages/frontend/src/web_app/native_formula.py` | 89 / 91 | 28 / 30 |
| `packages/frontend/src/web_app/native_grid.py` | 686 / 731 | 277 / 314 |
| `packages/frontend/src/web_app/native_grid_ui.py` | 0 / 1389 | 0 / 416 |
| `packages/frontend/src/web_app/native_import_ui.py` | 0 / 237 | 0 / 50 |
| `packages/frontend/src/web_app/native_inline_ui.py` | 0 / 282 | 0 / 126 |
| `packages/frontend/src/web_app/native_merges.py` | 144 / 188 | 69 / 94 |
| `packages/frontend/src/web_app/native_pivot_ui.py` | 0 / 371 | 0 / 122 |
| `packages/frontend/src/web_app/native_rule_ui.py` | 0 / 281 | 0 / 92 |
| `packages/frontend/src/web_app/native_state.py` | 0 / 46 | 0 / 8 |
| `packages/frontend/src/web_app/native_table_ui.py` | 0 / 365 | 0 / 120 |
| `packages/frontend/src/web_app/native_tables.py` | 227 / 239 | 119 / 130 |
| `packages/frontend/src/web_app/pages/governance_ui.py` | 0 / 126 | 0 / 32 |
| `packages/frontend/src/web_app/pages/intake_ui.py` | 0 / 190 | 0 / 50 |
| `packages/frontend/src/web_app/pages/manual.py` | 0 / 146 | 0 / 48 |
| `packages/frontend/src/web_app/pages/reader.py` | 6 / 196 | 2 / 60 |
| `packages/frontend/src/web_app/pages/review_ui.py` | 0 / 139 | 0 / 46 |
| `packages/frontend/src/web_app/pages/workspace.py` | 57 / 1026 | 19 / 350 |
| `packages/frontend/src/web_app/rich_editor.py` | 0 / 468 | 0 / 208 |
| `packages/frontend/src/web_app/routing/navigation.py` | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/runtime/articles.py` | 55 / 55 | 36 / 36 |
| `packages/frontend/src/web_app/runtime/dashboard_inputs.py` | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/runtime/guide.py` | 2 / 2 | 分岐なし |
| `packages/frontend/src/web_app/runtime/organization_inputs.py` | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/runtime/reader_state.py` | 43 / 43 | 22 / 22 |
| `packages/infra/app.py` | 147 / 156 | 26 / 30 |
| `packages/infra/approval_graph_floor.py` | 167 / 171 | 97 / 102 |
| `packages/model/encoder/handler.py` | 0 / 29 | 0 / 4 |
| `packages/model/src/decision.py` | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py` | 269 / 274 | 150 / 152 |
| `packages/model/src/spreadsheet_data_table.py` | 228 / 228 | 101 / 102 |
| `packages/model/src/spreadsheet_display.py` | 43 / 43 | 18 / 20 |
| `packages/model/src/spreadsheet_export.py` | 536 / 553 | 267 / 278 |
| `packages/model/src/spreadsheet_formula.py` | 571 / 593 | 255 / 270 |
| `packages/model/src/spreadsheet_functions.py` | 343 / 349 | 198 / 202 |
| `packages/model/src/spreadsheet_import.py` | 612 / 630 | 337 / 354 |
| `packages/model/src/spreadsheet_layout.py` | 111 / 112 | 39 / 40 |
| `packages/model/src/spreadsheet_limits.py` | 30 / 30 | 分岐なし |
| `packages/model/src/spreadsheet_pivot.py` | 292 / 315 | 151 / 160 |
| `packages/model/src/spreadsheet_rules.py` | 241 / 250 | 134 / 140 |
| `packages/model/src/spreadsheet_workbook.py` | 167 / 174 | 84 / 88 |
| `packages/tools/build_encoder.py` | 21 / 22 | 7 / 8 |
| `packages/tools/build_frontend.py` | 115 / 179 | 34 / 60 |
| `packages/tools/build_lambda.py` | 55 / 55 | 22 / 22 |
| `packages/tools/ci/acceptance_verdict.py` | 47 / 47 | 14 / 14 |
| `packages/tools/ci/account_capacity.py` | 74 / 74 | 20 / 20 |
| `packages/tools/ci/alias_history.py` | 128 / 128 | 68 / 68 |
| `packages/tools/ci/approval_graph_rollout.py` | 158 / 169 | 75 / 82 |
| `packages/tools/ci/architecture_matrix.py` | 102 / 103 | 41 / 42 |
| `packages/tools/ci/archive_storage.py` | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py` | 137 / 137 | 76 / 76 |
| `packages/tools/ci/assurance.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py` | 28 / 28 | 6 / 6 |
| `packages/tools/ci/browser_coverage.py` | 191 / 202 | 64 / 66 |
| `packages/tools/ci/browser_download.py` | 246 / 246 | 107 / 108 |
| `packages/tools/ci/browser_runs.py` | 114 / 114 | 40 / 40 |
| `packages/tools/ci/browser_trace.py` | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py` | 402 / 404 | 224 / 226 |
| `packages/tools/ci/capacity_estimates.py` | 57 / 57 | 40 / 40 |
| `packages/tools/ci/check_text.py` | 0 / 48 | 0 / 24 |
| `packages/tools/ci/cognito/index.py` | 22 / 22 | 8 / 8 |
| `packages/tools/ci/conflict_schedule.py` | 131 / 131 | 64 / 64 |
| `packages/tools/ci/core_capture.py` | 266 / 268 | 96 / 98 |
| `packages/tools/ci/decision_examples.py` | 57 / 57 | 36 / 36 |
| `packages/tools/ci/decision_report.py` | 66 / 66 | 26 / 26 |
| `packages/tools/ci/decision_space.py` | 89 / 89 | 40 / 40 |
| `packages/tools/ci/dependencies.py` | 180 / 186 | 69 / 74 |
| `packages/tools/ci/design_check.py` | 56 / 56 | 14 / 14 |
| `packages/tools/ci/developer_guide.py` | 75 / 75 | 32 / 32 |
| `packages/tools/ci/development.py` | 252 / 252 | 108 / 108 |
| `packages/tools/ci/difference.py` | 117 / 118 | 35 / 36 |
| `packages/tools/ci/entrypoints.py` | 180 / 180 | 100 / 100 |
| `packages/tools/ci/evidence_inputs.py` | 147 / 147 | 88 / 90 |
| `packages/tools/ci/feature_receipt.py` | 121 / 122 | 22 / 22 |
| `packages/tools/ci/finite_check.py` | 151 / 152 | 49 / 50 |
| `packages/tools/ci/finite_traces.py` | 43 / 43 | 20 / 20 |
| `packages/tools/ci/formal_scope.py` | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py` | 271 / 278 | 153 / 160 |
| `packages/tools/ci/guide_images.py` | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_pages.py` | 113 / 114 | 41 / 42 |
| `packages/tools/ci/guide_range_probe.py` | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py` | 168 / 168 | 78 / 78 |
| `packages/tools/ci/guide_traceability.py` | 323 / 331 | 172 / 180 |
| `packages/tools/ci/history.py` | 594 / 630 | 260 / 294 |
| `packages/tools/ci/history_impact.py` | 1148 / 1192 | 792 / 864 |
| `packages/tools/ci/incident.py` | 23 / 23 | 6 / 6 |
| `packages/tools/ci/input_observations.py` | 83 / 83 | 28 / 28 |
| `packages/tools/ci/lean_proofs.py` | 134 / 135 | 47 / 48 |
| `packages/tools/ci/lifecycle.py` | 100 / 100 | 25 / 28 |
| `packages/tools/ci/manual_catalog.py` | 107 / 108 | 53 / 54 |
| `packages/tools/ci/migration_report.py` | 49 / 49 | 18 / 18 |
| `packages/tools/ci/monthly.py` | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_distribution.py` | 127 / 131 | 50 / 54 |
| `packages/tools/ci/native_guide_index.py` | 132 / 132 | 73 / 74 |
| `packages/tools/ci/native_perf_receipt.py` | 93 / 95 | 42 / 44 |
| `packages/tools/ci/native_print_evidence.py` | 30 / 30 | 22 / 22 |
| `packages/tools/ci/native_pyodide_unit.py` | 120 / 121 | 46 / 48 |
| `packages/tools/ci/native_spreadsheet_browser.py` | 298 / 306 | 78 / 82 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | 577 / 606 | 304 / 340 |
| `packages/tools/ci/native_spreadsheet_floor.py` | 88 / 90 | 54 / 56 |
| `packages/tools/ci/native_travel_receipt.py` | 91 / 91 | 18 / 18 |
| `packages/tools/ci/objectives.py` | 40 / 40 | 22 / 22 |
| `packages/tools/ci/obligation_scope.py` | 182 / 183 | 74 / 76 |
| `packages/tools/ci/obligations.py` | 206 / 214 | 103 / 116 |
| `packages/tools/ci/operation_report.py` | 81 / 81 | 36 / 36 |
| `packages/tools/ci/portal_shards.py` | 208 / 208 | 74 / 74 |
| `packages/tools/ci/production_receipt.py` | 25 / 25 | 7 / 8 |
| `packages/tools/ci/provenance.py` | 190 / 225 | 75 / 100 |
| `packages/tools/ci/python_policy.py` | 175 / 175 | 104 / 104 |
| `packages/tools/ci/quint_checks.py` | 110 / 111 | 37 / 40 |
| `packages/tools/ci/reachability.py` | 424 / 437 | 255 / 264 |
| `packages/tools/ci/recover_evidence.py` | 62 / 63 | 31 / 32 |
| `packages/tools/ci/registry.py` | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py` | 32 / 32 | 11 / 12 |
| `packages/tools/ci/requirements.py` | 34 / 34 | 18 / 18 |
| `packages/tools/ci/review_check.py` | 68 / 69 | 21 / 22 |
| `packages/tools/ci/rollout.py` | 27 / 27 | 6 / 6 |
| `packages/tools/ci/sanitize_evidence.py` | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py` | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py` | 148 / 152 | 95 / 100 |
| `packages/tools/ci/spec_coverage.py` | 194 / 194 | 110 / 110 |
| `packages/tools/ci/sql_proofs.py` | 132 / 133 | 49 / 50 |
| `packages/tools/ci/static_checks.py` | 139 / 139 | 65 / 66 |
| `packages/tools/ci/static_receipt.py` | 159 / 160 | 53 / 56 |
| `packages/tools/ci/suite_layout.py` | 25 / 26 | 11 / 12 |
| `packages/tools/ci/ui_controls.py` | 123 / 123 | 76 / 76 |
| `packages/tools/ci/video.py` | 112 / 113 | 19 / 20 |
| `packages/tools/ci/video_codec.py` | 54 / 54 | 10 / 10 |
| `packages/tools/ci/video_manifest.py` | 102 / 102 | 16 / 16 |
| `packages/tools/design_docs.py` | 240 / 241 | 127 / 128 |
| `packages/tools/log_inventory.py` | 252 / 254 | 122 / 124 |
| `packages/tools/testing/access_actions99.py` | 57 / 57 | 30 / 30 |
| `packages/tools/testing/admin_actions99.py` | 78 / 78 | 38 / 38 |
| `packages/tools/testing/approval_graph_compatibility.py` | 0 / 181 | 0 / 20 |
| `packages/tools/testing/archive_policy96.py` | 44 / 44 | 22 / 22 |
| `packages/tools/testing/audit_scale.py` | 34 / 36 | 8 / 8 |
| `packages/tools/testing/authorization_cases.py` | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py` | 85 / 85 | 26 / 26 |
| `packages/tools/testing/browser_actions.py` | 58 / 58 | 26 / 26 |
| `packages/tools/testing/browser_contract.py` | 247 / 252 | 111 / 116 |
| `packages/tools/testing/cedar_observations.py` | 29 / 29 | 8 / 8 |
| `packages/tools/testing/compare_lean.py` | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py` | 117 / 117 | 78 / 78 |
| `packages/tools/testing/coverage_gate.py` | 539 / 552 | 274 / 286 |
| `packages/tools/testing/crypto_inventory.py` | 97 / 100 | 36 / 40 |
| `packages/tools/testing/dashboard_actions99.py` | 48 / 48 | 24 / 24 |
| `packages/tools/testing/decision_orders.py` | 13 / 13 | 4 / 4 |
| `packages/tools/testing/draft_retry99.py` | 42 / 42 | 18 / 18 |
| `packages/tools/testing/encoder_journey.py` | 46 / 176 | 7 / 24 |
| `packages/tools/testing/encoder_probe.py` | 0 / 56 | 0 / 14 |
| `packages/tools/testing/encoder_unit.py` | 62 / 152 | 20 / 42 |
| `packages/tools/testing/evidence.py` | 127 / 128 | 54 / 56 |
| `packages/tools/testing/failure_delivery.py` | 54 / 102 | 14 / 18 |
| `packages/tools/testing/frontend_build_coverage.py` | 116 / 117 | 41 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py` | 50 / 50 | 10 / 10 |
| `packages/tools/testing/frontend_coverage_report.py` | 166 / 171 | 91 / 96 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 240 / 242 | 84 / 86 |
| `packages/tools/testing/graph_policy96.py` | 39 / 39 | 20 / 20 |
| `packages/tools/testing/http_contracts.py` | 209 / 217 | 155 / 162 |
| `packages/tools/testing/http_trace.py` | 590 / 614 | 304 / 328 |
| `packages/tools/testing/inquiry_actions99.py` | 50 / 50 | 24 / 24 |
| `packages/tools/testing/interruptions.py` | 9 / 9 | 2 / 2 |
| `packages/tools/testing/lambda_build_coverage.py` | 183 / 186 | 62 / 66 |
| `packages/tools/testing/lifecycle_policy96.py` | 61 / 61 | 30 / 30 |
| `packages/tools/testing/local_portal.py` | 24 / 24 | 4 / 4 |
| `packages/tools/testing/manual_actions.py` | 42 / 42 | 20 / 20 |
| `packages/tools/testing/migration_lab.py` | 20 / 20 | 6 / 6 |
| `packages/tools/testing/mutation.py` | 83 / 87 | 23 / 26 |
| `packages/tools/testing/native_policy96.py` | 32 / 32 | 18 / 18 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 37 / 388 | 1 / 44 |
| `packages/tools/testing/obligation_runtime.py` | 81 / 113 | 30 / 30 |
| `packages/tools/testing/operation_contract.py` | 110 / 110 | 40 / 40 |
| `packages/tools/testing/operations_policy96.py` | 91 / 91 | 64 / 64 |
| `packages/tools/testing/paging_evidence.py` | 214 / 219 | 113 / 118 |
| `packages/tools/testing/parameter_contract.py` | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py` | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py` | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py` | 40 / 40 | 14 / 14 |
| `packages/tools/testing/reader_actions99.py` | 47 / 47 | 24 / 24 |
| `packages/tools/testing/reader_journey99.py` | 89 / 89 | 44 / 44 |
| `packages/tools/testing/record_fields.py` | 60 / 60 | 36 / 36 |
| `packages/tools/testing/recovery.py` | 299 / 307 | 49 / 54 |
| `packages/tools/testing/recovery_evidence.py` | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py` | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py` | 24 / 24 | 4 / 4 |
| `packages/tools/testing/remaining_policy96.py` | 72 / 72 | 40 / 40 |
| `packages/tools/testing/request_contract.py` | 117 / 117 | 48 / 48 |
| `packages/tools/testing/review_actions99.py` | 48 / 48 | 24 / 24 |
| `packages/tools/testing/screen_routes.py` | 495 / 501 | 287 / 296 |
| `packages/tools/testing/screen_source.py` | 185 / 189 | 78 / 82 |
| `packages/tools/testing/settings_actions99.py` | 71 / 71 | 30 / 30 |
| `packages/tools/testing/sql_meaning.py` | 108 / 108 | 50 / 50 |
| `packages/tools/testing/sql_mutations.py` | 84 / 84 | 36 / 36 |
| `packages/tools/testing/sql_replay.py` | 141 / 143 | 42 / 44 |
| `packages/tools/testing/storage_evidence.py` | 68 / 68 | 32 / 32 |
| `packages/tools/testing/storage_inventory.py` | 217 / 223 | 115 / 120 |
| `packages/tools/testing/storage_routes.py` | 92 / 94 | 45 / 48 |
| `packages/tools/testing/storage_trace.py` | 166 / 166 | 71 / 72 |
| `packages/tools/testing/synthetic_lifecycle.py` | 156 / 394 | 21 / 44 |
| `packages/tools/testing/tools_cli_coverage.py` | 190 / 190 | 60 / 60 |
| `packages/tools/testing/type_detection.py` | 55 / 55 | 26 / 26 |
| `packages/tools/testing/version_compatibility.py` | 16 / 96 | 1 / 20 |
| `packages/tools/testing/wiki_scale.py` | 87 / 87 | 26 / 26 |
| `packages/tools/testing/writer_journey99.py` | 63 / 63 | 32 / 32 |
| `packages/tools/verify.py` | 186 / 189 | 35 / 36 |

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
| `packages/backend/src/apis/announcements.py` | 単体下限の対象 |
| `packages/backend/src/apis/approvals.py` | 単体下限の対象 |
| `packages/backend/src/apis/documents.py` | 単体下限の対象 |
| `packages/backend/src/apis/inquiries.py` | 単体下限の対象 |
| `packages/backend/src/apis/knowledge.py` | 単体下限の対象 |
| `packages/backend/src/apis/organizations.py` | 単体下限の対象 |
| `packages/backend/src/apis/profiles.py` | 単体下限の対象 |
| `packages/backend/src/apis/publication.py` | 単体下限の対象 |
| `packages/backend/src/apis/regulations.py` | 単体下限の対象 |
| `packages/backend/src/apis/reports.py` | 単体下限の対象 |
| `packages/backend/src/approval_graph.py` | 単体下限の対象 |
| `packages/backend/src/authentication.py` | 単体下限の対象 |
| `packages/backend/src/browser_session.py` | 単体下限の対象 |
| `packages/backend/src/catalog.py` | 単体下限の対象 |
| `packages/backend/src/core/citations.py` | 単体下限の対象 |
| `packages/backend/src/cover_image.py` | 単体下限の対象 |
| `packages/backend/src/directory.py` | 単体下限の対象 |
| `packages/backend/src/errors.py` | 単体下限の対象 |
| `packages/backend/src/event_log.py` | 単体下限の対象 |
| `packages/backend/src/governance.py` | 単体下限の対象 |
| `packages/backend/src/insights.py` | 単体下限の対象 |
| `packages/backend/src/messages.py` | 単体下限の対象 |
| `packages/backend/src/native_activation.py` | 単体下限の対象 |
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
| `packages/database/src/objects.py` | 単体下限の対象 |
| `packages/database/src/store.py` | 単体下限の対象 |
| `packages/frontend/src/web_app/actions/attachment_download.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/actions/markdown_import.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/actions/reader_ai.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/apis/session.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/app.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/components/approval_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/components/controls.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/components/publication_review.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/components/shell.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/components/ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/editor.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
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
| `packages/frontend/src/web_app/pages/governance_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/pages/intake_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/pages/manual.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/pages/reader.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/pages/review_ui.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/pages/workspace.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/rich_editor.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/routing/navigation.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/runtime/articles.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/runtime/dashboard_inputs.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/runtime/guide.py` | ブラウザー配布版の専用計測・CPython単体未登録 |
| `packages/frontend/src/web_app/runtime/organization_inputs.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
| `packages/frontend/src/web_app/runtime/reader_state.py` | 単体下限の対象・ブラウザー配布版の専用計測 |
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
| `packages/tools/ci/account_capacity.py` | 単体下限の対象 |
| `packages/tools/ci/alias_history.py` | 単体下限の対象 |
| `packages/tools/ci/approval_graph_rollout.py` | 単体下限の対象 |
| `packages/tools/ci/architecture_matrix.py` | 単体下限の対象 |
| `packages/tools/ci/archive_storage.py` | 単体下限の対象 |
| `packages/tools/ci/artifact_source.py` | 単体下限の対象 |
| `packages/tools/ci/assurance.py` | 単体下限の対象 |
| `packages/tools/ci/auth_smoke.py` | 単体下限の対象 |
| `packages/tools/ci/browser_coverage.py` | 単体下限の対象 |
| `packages/tools/ci/browser_download.py` | 単体下限の対象 |
| `packages/tools/ci/browser_runs.py` | 単体下限の対象 |
| `packages/tools/ci/browser_trace.py` | 単体下限の対象 |
| `packages/tools/ci/capacity.py` | 単体下限の対象 |
| `packages/tools/ci/capacity_estimates.py` | 単体下限の対象 |
| `packages/tools/ci/check_text.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/ci/cognito/index.py` | 単体下限の対象 |
| `packages/tools/ci/conflict_schedule.py` | 単体下限の対象 |
| `packages/tools/ci/core_capture.py` | 単体下限の対象 |
| `packages/tools/ci/decision_examples.py` | 単体下限の対象 |
| `packages/tools/ci/decision_report.py` | 単体下限の対象 |
| `packages/tools/ci/decision_space.py` | 単体下限の対象 |
| `packages/tools/ci/dependencies.py` | 単体下限の対象 |
| `packages/tools/ci/design_check.py` | 単体下限の対象 |
| `packages/tools/ci/developer_guide.py` | 単体下限の対象 |
| `packages/tools/ci/development.py` | 単体下限の対象 |
| `packages/tools/ci/difference.py` | 単体下限の対象 |
| `packages/tools/ci/entrypoints.py` | 単体下限の対象 |
| `packages/tools/ci/evidence_inputs.py` | 単体下限の対象 |
| `packages/tools/ci/feature_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/finite_check.py` | 単体下限の対象 |
| `packages/tools/ci/finite_traces.py` | 単体下限の対象 |
| `packages/tools/ci/formal_scope.py` | 単体下限の対象 |
| `packages/tools/ci/gates.py` | 単体下限の対象 |
| `packages/tools/ci/guide_images.py` | 単体下限の対象 |
| `packages/tools/ci/guide_pages.py` | 単体下限の対象 |
| `packages/tools/ci/guide_range_probe.py` | 単体下限の対象 |
| `packages/tools/ci/guide_stage_ranges.py` | 単体下限の対象 |
| `packages/tools/ci/guide_traceability.py` | 単体下限の対象 |
| `packages/tools/ci/history.py` | 単体下限の対象 |
| `packages/tools/ci/history_impact.py` | 単体下限の対象 |
| `packages/tools/ci/incident.py` | 単体下限の対象 |
| `packages/tools/ci/input_observations.py` | 単体下限の対象 |
| `packages/tools/ci/lean_proofs.py` | 単体下限の対象 |
| `packages/tools/ci/lifecycle.py` | 単体下限の対象 |
| `packages/tools/ci/manual_catalog.py` | 単体下限の対象 |
| `packages/tools/ci/migration_report.py` | 単体下限の対象 |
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
| `packages/tools/ci/obligation_scope.py` | 単体下限の対象 |
| `packages/tools/ci/obligations.py` | 単体下限の対象 |
| `packages/tools/ci/operation_report.py` | 単体下限の対象 |
| `packages/tools/ci/portal_shards.py` | 単体下限の対象 |
| `packages/tools/ci/production_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/provenance.py` | 配布・公開証跡の専用計測（別プロセス含む） |
| `packages/tools/ci/python_policy.py` | 単体下限の対象 |
| `packages/tools/ci/quint_checks.py` | 単体下限の対象 |
| `packages/tools/ci/reachability.py` | 単体下限の対象 |
| `packages/tools/ci/recover_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/registry.py` | 単体下限の対象 |
| `packages/tools/ci/release.py` | 単体下限の対象 |
| `packages/tools/ci/requirements.py` | 単体下限の対象 |
| `packages/tools/ci/review_check.py` | 単体下限の対象 |
| `packages/tools/ci/rollout.py` | 単体下限の対象 |
| `packages/tools/ci/sanitize_evidence.py` | 単体下限の対象 |
| `packages/tools/ci/screen_privacy.py` | 単体下限の対象 |
| `packages/tools/ci/source_policy.py` | 単体下限の対象 |
| `packages/tools/ci/spec_coverage.py` | 単体下限の対象 |
| `packages/tools/ci/sql_proofs.py` | 単体下限の対象 |
| `packages/tools/ci/static_checks.py` | 単体下限の対象 |
| `packages/tools/ci/static_receipt.py` | 単体下限の対象 |
| `packages/tools/ci/suite_layout.py` | 単体下限の対象 |
| `packages/tools/ci/ui_controls.py` | 単体下限の対象 |
| `packages/tools/ci/video.py` | 単体下限の対象 |
| `packages/tools/ci/video_codec.py` | 単体下限の対象 |
| `packages/tools/ci/video_manifest.py` | 単体下限の対象 |
| `packages/tools/design_docs.py` | 単体下限の対象 |
| `packages/tools/log_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/access_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/admin_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/approval_graph_compatibility.py` | 専用計測・旧・新版の同一DB実CLI/子処理を独立位置別に測定（build/evidence/compatibility-tools-coverage.json） |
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
| `packages/tools/testing/dashboard_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/decision_orders.py` | 単体下限の対象 |
| `packages/tools/testing/draft_retry99.py` | 単体下限の対象 |
| `packages/tools/testing/encoder_journey.py` | 専用計測・同一実encoder実行に連動した独立検査器の位置別下限（build/evidence/encoder-tools-coverage.json） |
| `packages/tools/testing/encoder_probe.py` | 専用計測・同一実encoder実行に連動した独立検査器の位置別下限（build/evidence/encoder-tools-coverage.json） |
| `packages/tools/testing/encoder_unit.py` | 専用計測・同一実encoder実行に連動した独立検査器の位置別下限（build/evidence/encoder-tools-coverage.json） |
| `packages/tools/testing/evidence.py` | 単体下限の対象 |
| `packages/tools/testing/failure_delivery.py` | 専用計測・既存ロック済み実Moto障害配信と独立フィルター境界検査の位置別測定（実AWSではない）（build/failure-delivery-coverage.json） |
| `packages/tools/testing/frontend_build_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_coverage_boot.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_coverage_report.py` | 単体下限の対象 |
| `packages/tools/testing/frontend_pyodide_unit.py` | 単体下限の対象 |
| `packages/tools/testing/graph_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/http_contracts.py` | 単体下限の対象 |
| `packages/tools/testing/http_trace.py` | 単体下限の対象 |
| `packages/tools/testing/inquiry_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/interruptions.py` | 単体下限の対象 |
| `packages/tools/testing/lambda_build_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/lifecycle_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/local_portal.py` | 単体下限の対象 |
| `packages/tools/testing/manual_actions.py` | 単体下限の対象 |
| `packages/tools/testing/migration_lab.py` | 単体下限の対象 |
| `packages/tools/testing/mutation.py` | 単体下限の対象 |
| `packages/tools/testing/native_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | 専用計測・旧・新版の同一DB実CLI/子処理を独立位置別に測定（build/evidence/compatibility-tools-coverage.json） |
| `packages/tools/testing/obligation_runtime.py` | 単体下限の対象 |
| `packages/tools/testing/operation_contract.py` | 単体下限の対象 |
| `packages/tools/testing/operations_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/paging_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/parameter_contract.py` | 単体下限の対象 |
| `packages/tools/testing/permission_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/provenance_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/publication_replay.py` | 単体下限の対象 |
| `packages/tools/testing/reader_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/reader_journey99.py` | 単体下限の対象 |
| `packages/tools/testing/record_fields.py` | 単体下限の対象 |
| `packages/tools/testing/recovery.py` | 単体下限の対象 |
| `packages/tools/testing/recovery_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/regression.py` | 単体下限の対象 |
| `packages/tools/testing/release_drill.py` | 単体下限の対象 |
| `packages/tools/testing/remaining_policy96.py` | 単体下限の対象 |
| `packages/tools/testing/request_contract.py` | 単体下限の対象 |
| `packages/tools/testing/review_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/screen_routes.py` | 単体下限の対象 |
| `packages/tools/testing/screen_source.py` | 単体下限の対象 |
| `packages/tools/testing/settings_actions99.py` | 単体下限の対象 |
| `packages/tools/testing/sql_meaning.py` | 単体下限の対象 |
| `packages/tools/testing/sql_mutations.py` | 単体下限の対象 |
| `packages/tools/testing/sql_replay.py` | 単体下限の対象 |
| `packages/tools/testing/storage_evidence.py` | 単体下限の対象 |
| `packages/tools/testing/storage_inventory.py` | 単体下限の対象 |
| `packages/tools/testing/storage_routes.py` | 単体下限の対象 |
| `packages/tools/testing/storage_trace.py` | 単体下限の対象 |
| `packages/tools/testing/synthetic_lifecycle.py` | 専用計測・既存の実Moto経路と合成構成の正負検査を同一ソースで位置別に測定（build/synthetic-lifecycle-coverage.json） |
| `packages/tools/testing/tools_cli_coverage.py` | 単体下限の対象 |
| `packages/tools/testing/type_detection.py` | 単体下限の対象 |
| `packages/tools/testing/version_compatibility.py` | Git検査・版互換CLIの専用計測（子プロセス含む） |
| `packages/tools/testing/wiki_scale.py` | 単体下限の対象 |
| `packages/tools/testing/writer_journey99.py` | 単体下限の対象 |
| `packages/tools/verify.py` | 単体下限の対象 |

### 独立単体・専用計測・未登録の母集団

測定対象の分類。個別証跡を未照合のため合格を意味しない。
- independent: 218ファイル
- package_unit: 2ファイル
- dedicated: 51ファイル
- unregistered: 0ファイル

| 正本 | 区分 | SHA256 | 必要な証跡（producer / artifact / 判定範囲） |
| --- | --- | --- | --- |
| `packages/agent/src/candidates.py` | independent | `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/embeddings.py` | independent | `ca38358ca819ab5773be91dc0cf2df283f3deaa6c729efe3fff27c473527f39e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/retrieval.py` | independent | `619ef7c1df67f2c6f33943415d8d2d6f5b5677579e2ab79b5672e0384aba4b0f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/agent/src/semantic.py` | independent | `730bc571c9530ff5773422eb9f67dd2044013870e9205a3c1d02bb13033c7ad4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/activity.py` | independent | `2d8291fa357a6da84f33b52a76dca797ff8f1dcb49e9dc890ab7adad1d2db622` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/api.py` | independent | `dd4a77f8631aa61e43c5a16da7bc61c210cce68d0877cb8410cb6cfabf6474e3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/announcements.py` | independent | `85acc3739f32c0f3dbdfc66c208ba7d6629f63fcb1f9c92a1c0545913729f153` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/approvals.py` | independent | `201f2dc56030431e5dee8dd064bda4c55293bfcd1fe123e101771a63d693c6bb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/documents.py` | independent | `9083bd653d7c1141a02c6de0924768671580578e0032c3211d5f543b47cac688` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/inquiries.py` | independent | `b445553f55000dd0313a322a3e37daacc2990aadc45b38406ee0377d0c95e0ae` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/knowledge.py` | independent | `835e5f0c3906db5a34435e48e8bc94b622a10cef90cfc9b2b0ba6c82d2edcae1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/organizations.py` | independent | `c66ab47fca744930c6e9457bd89ae8afb3f7aa681a074c51bf6ea81791b4a28c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/profiles.py` | independent | `9f06831555646ac1f93720e1c64aebabd90fafce5ceff46a8b20e8c13ea5b396` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/publication.py` | independent | `b8dc8184788fbba90cc47a481cc3c0ce0224641d3632540b6a1a569bbc9b8691` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/regulations.py` | independent | `e36bf8b6a0a7fa822675acdb8359ae0e3af2c3f0dbcf54f0510b2437b9e839f4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/apis/reports.py` | independent | `054885e15e7752efb628f70e4257144a6c6fc59f65482585843116a52fa0dfb9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/approval_graph.py` | independent | `a032c6ef548b0ddb7ee936f5077a584faf1b722c539016c36140c2ed01a01e13` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/authentication.py` | independent | `1c880a8da984adceface8c14b5fea18478a6f23b6bca28d52e4ca5a247802d7e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/browser_session.py` | independent | `f2a3d08c3ff2a9556e4d600361cbfda381feedce36927d82162869ffc70a8ace` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/catalog.py` | independent | `80e3589a0960c2953122156d79797416bfa29737965a64bfea194478f0b96ea1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/core/citations.py` | independent | `b049e2913580709c1b4c41cc6da07359ebef64ef7b4d5949b5afbbec3d7dc719` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/cover_image.py` | independent | `d731e944e94f1912ffb4d93d5a1a39e2bc89301f08b59f2510774f94bb817722` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/directory.py` | independent | `ef1ce4de659339c416528e3c2857e290bffd2fc9f6856c2c86c74aacd68cf3d4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/errors.py` | independent | `922df6ef9050cf94488dfe3f9dc5d9150342014926894636d49375df7de33ddc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/event_log.py` | independent | `2e25c23cb26cf9d1607fa00ee3412e8e7b90d99a7cc102d34563578003fb5c88` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/governance.py` | independent | `c760665393c2c85ef7b8536875ef722a888c6872bf82bb62149e54476251b076` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/insights.py` | independent | `a20c4f1f29602179748496deca17547c733d8ca36822ebdaeb565dbba82d0ac4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/messages.py` | independent | `60b8b04219d1cff5fe6400ad29b7a1429ae3116384c015d0cf09729d65766c63` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_activation.py` | independent | `796e471b50248b4ede4f51613ca0f54be42cea25defea716a6f4e1eca4ccd734` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_evidence.py` | independent | `d4bb162e588b0ef1f318311d047de12c4b07da8769618e68ee593adcae4bde2b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/native_review.py` | independent | `cea593b3ac3ca1c662b3df0ce797cfe317e4a65f20a0cd7071c986cb1c14fa99` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/operations.py` | independent | `2cee9924d33a7226159b0a9b937cb12e7331418f0c8df2712d37a68009d9e5d0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/organization_changes.py` | independent | `f810610c7b00e5596b5c158be1f40e08230fbd3e6cb9121303f1d282dc9f4a9f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/outbox.py` | independent | `62c1463becbb7aff848658e8862f99fcede50e3b28f9c13e39f2a239e33ece22` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/publication_review_data.py` | independent | `816ec25e1328e2b653091d5c47e232796be53daec791c2ea86974a5d2e6008f9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/common.py` | independent | `9b39b553f3b346a44cc394b2bafbfdb089f46a989fd178f97871952e3eb52c8e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/documents.py` | independent | `f8f6293abd0fbee969000f892b94f5d49743af5d054acaa47d26737a23cf3826` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/governance.py` | independent | `c4dde26d2a6fcc3ede41f9f60e79e135e7918b3cef653ed9f03fa9cd24679107` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/knowledge.py` | independent | `3936b073ff2b78c5018c72dd7d9a605e2c2d7eed3049f07916894968aa9f9e46` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/permissions.py` | independent | `0c41206fe156455f627cbedb01b1773ec87e7cf7baa699224d1c4fb20e64f430` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/responses/security.py` | independent | `29722bca6db5a561febf7d0f9b86cd048d35370b635e84926b06c3c953011bc5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/reviews.py` | independent | `e086c8ded86df8e004e9b05b7bc923796c977e4f9e7fc8f5c6b876fa3f81d69b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/schemas.py` | independent | `28fd703ef57ca36103a498a4e61ffa3103086c90456b6764a582161cf2d50b5b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/spreadsheet.py` | independent | `6caa8e9668b9a21b74cbd109c445b1faf96bc8d3241224fe3db192e255e74989` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/verification_cleanup.py` | independent | `c1fce340416df237d86d6d018aeda547d7caab4f8bd6fe5b0b44e93097affefc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/wiki.py` | independent | `b29cf5f4679484fe304c92fe95e260d7e398545f25c476721aacc42cb33ba1be` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/backend/src/worker.py` | independent | `8a5091c58e2da00db4c41c7de1c06f2fe13318be3df3d6b510c767b70e645768` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/database/src/objects.py` | independent | `857e77ad77136637ed8e1db28994d5bc8abaca5ba3c685e65520213bf79f7df0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/database/src/store.py` | independent | `1604367ec17500e6d4cf2f4efe0e6119ff54d354b45d20ee297d7b2dc7fb544c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/frontend/src/web_app/actions/attachment_download.py` | independent | `a5eb31a6714ec780d19657ee22b96ec02207175baa84b1b139658a36c98ec26f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/actions/markdown_import.py` | independent | `6835bc447dcbf2dc02740974059015e072380b531a78c91b5be2d1362576072b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/actions/reader_ai.py` | dedicated | `d5f7135a98b5449c527b64f71644c04f6d3833a95d4de21622f0e1e05f857b4e` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/apis/session.py` | dedicated | `29d18fda329a08189718a56ca7c072e514e84ef537997f26aee88eb2d8e20832` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/app.py` | dedicated | `430ac77494a74f41e76034f2cf45daab54b9b49fe226484926d858e2cb1b005a` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/components/approval_ui.py` | dedicated | `f9465e34b62f3f978e1064a80bde9df20df0904bcb25013ed3cf7b439cdd54b4` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/components/controls.py` | independent | `b95f1a2050938ba29a20f6646defa0657349f0126e777391545edb771646edf5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/components/publication_review.py` | dedicated | `134373136739d0606e0b7c98e0cd1632d6165525b26402cfc0c8d16929ba2861` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/components/shell.py` | dedicated | `4176b5df1ddc00a0a1fdbbca955ff43d604a9a3e772dff232dd24eca6f5fcd64` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/components/ui.py` | dedicated | `8e4feaf2064471b89f61c442b9b8e2e1660782819d75b2ca3d8c7ac16f60e8a7` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/editor.py` | independent | `d8723b55c8fb3259c113fd6ffc4d11cff84ebac29219033d162abf4ad20a677b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_batch.py` | dedicated | `184e547d68fd1d0d676fd523ce22907b52b591e971bfb10d3fc7508c2521b248` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_borders.py` | dedicated | `e46b2f4c8ce8996f06a79e1943d572dbc95116d644247aa688f83652dc0813e0` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_chart_ui.py` | dedicated | `40b560b4369417d3fe3a3fcf7d73b99b75ebead8d005ebd9587f8c79ffc2aa36` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_data_model.py` | dedicated | `bb3f30726ba99752b3606519edba2ed937b71b06e67fc5451da37aedc9bcbf8f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_data_ui.py` | dedicated | `7757a884b2181dbfd0e55982207d43786db1396488b299af397293dbb5e5f345` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_export_ui.py` | dedicated | `e11e8523de552a7628425fa7dfe64bff465ddefea3f86182dc4a811ece7f36ad` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_format.py` | dedicated | `7244633ef19903594d7f34000959605c28c2dc328ba23c9c0a1d35d9c15e8daf` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_formula.py` | dedicated | `3b83d858c60056e26b3767a7633837749203fb4ca2dfd5374f79dfea4c45655a` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid.py` | independent | `4a1908ea06915070d8b6369b5c1d975a911b43707852e2da846ab1cd1a0682bf` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_grid_ui.py` | dedicated | `3b6e73c3c46bd90d003d54c04f5036f2660b5c2f72de5a9c54ccdf8de4640215` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_import_ui.py` | dedicated | `73a4cc586ec0702f31bab339f7501fe8075938b925329946cfb037884c529a04` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_inline_ui.py` | dedicated | `84a09808e5cd363362e61ac8607c119883ecc44069e210688438cf776f11117f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_merges.py` | dedicated | `17c76d75715dde1d52ab690e013386236a7af95e9e31cd4ff7fac4ab2ee1c147` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/native_pivot_ui.py` | dedicated | `94d598baa6255e685d73d63a2a61d343e445eae40128645d54591a2dd425a97c` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_rule_ui.py` | dedicated | `852ec82ee0f9fb47299a12738dc58114efa1aef6d9f679f29f7113110607c7d6` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_state.py` | dedicated | `bfb91b6a01f40e072bb67a771e1c45a2315da19c16615345992b4963c8fe717c` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_table_ui.py` | dedicated | `c75aafa0543e1f9180f4014955d4057a8d42c6cd6373371262db7b1694b45738` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/native_tables.py` | independent | `a2be63c01296784ce75a03be8641c199f94b041b37f228af24defe9486c7fe48` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/frontend/src/web_app/pages/governance_ui.py` | dedicated | `81801dc8534bd64f0290f51283763ceb66e4aea17e6091e4881309f5c3a4d2c6` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/pages/intake_ui.py` | dedicated | `662e680a4cc7075f8313a8f681bd7b5f139a201726ed95028f5ea5c55ffaf70a` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/pages/manual.py` | dedicated | `52a4bf49469f391267267bae5876e221720f7e1e20f2a6fd24e1862c42a07fce` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/pages/reader.py` | dedicated | `235f55244b875a105a9ecc84b0c0dda68f8fc2c80847c285cf810f63ed5170cb` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/pages/review_ui.py` | dedicated | `77fe9adea71274e5fc9fec3ce370fcdaae5f62363163cade166457a9f3d00cf8` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/pages/workspace.py` | dedicated | `3abdce28c00c2e8c3eddf8556b0aa3a137032f2611c8961740ede19d54d57640` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/rich_editor.py` | dedicated | `5164079ff4d1e88c4f85a4bb59b5d76ccbb83e5c1a82f97bf7c26dd06b339507` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/routing/navigation.py` | independent | `6f3be0ac2259bc52791fb4a0dda6f3229ed9906144cdaa39e89aff680f3d7cff` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/runtime/articles.py` | independent | `9843526eb123987c4a70f77aa9e8d9a9a7a4b8a7f6a21a498e8b0315273bb87b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/runtime/dashboard_inputs.py` | independent | `35c9ae96a0dd3919d92906318ffe66f47c61134a7747dcb64c9e42fda3347e6f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/runtime/guide.py` | dedicated | `7c46c1d30c305145e08ba4caba7b76e58759c3f5ab186637db2e7a5139328992` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/runtime/organization_inputs.py` | independent | `85cd4f2ea5e014b82fb89f2d6c728fc6b0db195d596fd97c125d43ab3d5497f3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/frontend/src/web_app/runtime/reader_state.py` | independent | `7cb83fe4cf284e078b787e737ed7c3887b0690a3a8904869e96b4c01a49be1ea` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない |
| `packages/infra/app.py` | package_unit | `d029b317be43f8b494eb822fd8e53b8dc9de6fda5024e1665570ee10271ae4b5` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/infra/approval_graph_floor.py` | package_unit | `46f59ac149e2e20cf189ed6ca81cac2c3c4102c735eed16e8f464e0215d4ee5b` | `acceptance` / `build/unit-coverage.json` / CDK単体パッケージ下限<br>`architecture` / `build/synthetic-lifecycle-template.json` / CDK合成構成・用途の実証跡。単体計測の代用ではない |
| `packages/model/encoder/handler.py` | dedicated | `6d87ac8a0254006bf9ecbddc0678628a5604e84b79a4f01897e762828a6409f1` | `distribution` / `build/evidence/encoder-unit-coverage.json` / 固定encoderロック・モデル資材と各処理を単体で照合 |
| `packages/model/src/decision.py` | independent | `2f00b52435a0c127d722fc8de41fc97e8aadc1669abcb481e29437131c381143` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/model/src/spreadsheet_chart.py` | independent | `007b6f1d262d292fa7abd1aef7e27eba636ded72798a299d530110dabceb0dc3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_data_table.py` | independent | `60dde39388acd8c5fad1c8b2a7d32f6b797736eeb61128432a8ab8ac248a2bce` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_display.py` | dedicated | `e9103f2db8692b19f5eea2af20fd72e2fd1e9e5198b3662b7140f320fbd48e1f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_export.py` | dedicated | `569c45a33fa1162ec7bd34954344d1a818c6e1a9eb9eb8088ded2b8a2e06e624` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_formula.py` | independent | `fd37fa1023d13574ba0bfa1e7a8109d5415aed0885cb03a0dd36cd6f89b61293` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_functions.py` | independent | `9b27d6d935f7d451598082bfcd338b6e93426f9790c4d5f13514a2eccfaa1380` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_import.py` | dedicated | `3ae2e67701ba9f9f0aa6f0a9126f09168727da32c2aa468d3f99e6da29523c12` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_layout.py` | dedicated | `2f5ec3b1079a72981faeaea20953610f2d000ea650f54d161091435991aa13d7` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_limits.py` | dedicated | `1e01c71faf0233fae850a4e95901ad64ea41010f8d7ebdd083f02b39a2482e4f` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_pivot.py` | independent | `e77a0bb90d17b7f913031fd67822a0b226e23eb6c3fc3a63ffe26727b497aa1d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限<br>`native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_rules.py` | dedicated | `dd27c026b92f0e1dfd1946873c7e4c111a9c69d98e52c57d46a83646ba24a736` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/model/src/spreadsheet_workbook.py` | dedicated | `667819cdddd2fb0914de12397550b09bb765be58873947a91a3e4ebe6a3293cb` | `native-coverage` / `build/evidence/native-spreadsheet-coverage.json` / 実配布UIの位置別観測。独立単体と合算しない<br>`native-pyodide-unit` / `build/evidence/native-pyodide-unit.json` / 固定Wasmの純処理独立計測。実ブラウザーと合算しない |
| `packages/tools/build_encoder.py` | independent | `8fdba2f87a3ec85c42e634dbbb8115ca5c0566804cb45ac1096c9bc329c34f0a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/build_frontend.py` | dedicated | `b2833e6309be25b2cce551f8e1a8a2152d583cc96d91d0576edfed5a00c20ff7` | `distribution` / `build/evidence/frontend-build-coverage.json` / 実CLIの再生成・拒否を子プロセスで測定 |
| `packages/tools/build_lambda.py` | dedicated | `ef5db0cd67810407bc02c682f4c458d071257ad2a7d7d812689bc9d8443bbdbb` | `distribution` / `build/evidence/lambda-build-coverage.json` / 独立単体と実Layer再生成を別測定 |
| `packages/tools/ci/acceptance_verdict.py` | independent | `5c395bcaf8c540513092b6519240b833db78afecc3d337caa1d57711fc02b53d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/account_capacity.py` | independent | `bb83ce73bb5c90210f83c6b99f7bdcd87af94c8e7d6a3e5d108eb0a27db14751` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/alias_history.py` | independent | `9d642524fc4fd5da42b831db3fd4d9073f162171ea241ae20fb0881c9b2d5f72` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/approval_graph_rollout.py` | independent | `19f32aa1aa8ba62efae3d1f29a28a064e271c41d361ff8206f40848022d58829` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/architecture_matrix.py` | independent | `d24b9f815e6d00e987c074c94b37dac05a26a02ad71dcdf3e31779f910cde288` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/archive_storage.py` | independent | `f2f37f0c88b96ad365aed61b0a3c63d75fe68d9eb5ad3890dced8a67461f01b6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/artifact_source.py` | independent | `0712f70c3850bebae5b3ece2fcfdbd80a373b4531dd0cce1fe44f9653c8f785f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/assurance.py` | independent | `297e9129bf921625586f0d1950900cae06f83d4c1618230f0d4288500f150de5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/auth_smoke.py` | independent | `e316b99ac4301722bbbecebf6b9313be533f1053498988489140dcc1971bd514` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_coverage.py` | independent | `8a15b99947a4dc7aa837230b0ff76f81a41d0b37ed4d0cd0144e2b58a91ba899` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_download.py` | independent | `b0ad30498d7f01f6c4dc19d593ead27d78ed841d6c83b9ba47f3fd09e29255a0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_runs.py` | independent | `d49d148800fc06d99c61aafa43858988a5921f5d22ae0c6e3bed593c0f2de235` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/browser_trace.py` | independent | `4c2008ecdf22a032b2a444a369c3142d455abe2576cee42d3d40e626a030cfde` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/capacity.py` | independent | `ab3412d1b39eff82b0a3cb1059c6ceb75b76d487ec4d012caa974263cfdb67d4` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/capacity_estimates.py` | independent | `71b00b7c3ee70a27558fc9cdee20daab544d79757576811090d2dd5466e8f7b8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/check_text.py` | dedicated | `c3933cf34e314aaeb1fa395028adf3e4df277dc62c50b95eea332792e68c098a` | `replay` / `build/tools-cli-coverage.json` / 実Git CLIの正常・拒否位置を測定 |
| `packages/tools/ci/cognito/index.py` | independent | `d90c7f027e66fd96930c06b2043fb5179812630c4557dece1039c45788f450ed` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/conflict_schedule.py` | independent | `21266d1cb7dead14c5542377a1ce05066b2f30ff89bc802724399b0922ea9f70` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/core_capture.py` | independent | `8f7d9bfcef61eba22bffb2497669ad76f8b5bfddc648886ab58c06eeeb231a91` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/decision_examples.py` | independent | `0d8ce0cb1dd434fdf098eee8fe88069b5dc603bcd143676c5c82ffa6e007de9c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/decision_report.py` | independent | `40b4e7651af12cfb52cdcf2da170272c595a82f487111b5db86d51a77d3fa3f3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/decision_space.py` | independent | `9f3b4dbd13570978ba2443f45967144806cf87618e08f2c71a5a7db34ef63212` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/dependencies.py` | independent | `032e09c727f850082e43582beb5eba946185e5f57fb502ca440090ac9b673961` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/design_check.py` | independent | `72d1bc9a4fc6872e2582cd3077622392762e0f90a78d5132fee88a617c56d787` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/developer_guide.py` | independent | `8a131bdf134f9daeeddb48b78eaa24258f707bf5167ba9fb64f3b7d1135b0471` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/development.py` | independent | `277c9b8171aafd8b11b51e93c500e13713945fa5c504709193afa58242628bd7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/difference.py` | independent | `ea7d30dd27664c128a10e75c6d46a58c145090d8c848ac147d6a4fc1f8592ffb` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/entrypoints.py` | independent | `5e7a83dfd36537d4697dbad1ef0d3802c46dd0a72a55286d0fa997904a776bd9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/evidence_inputs.py` | independent | `743f41c3adf8eddc49b371f8fb63d73f80639bb720267d76c95e35d6bc3e740b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/feature_receipt.py` | independent | `64c8269ee0489ccba27ad0f801292d778620db5e49097e044aadea160304845f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/finite_check.py` | independent | `a7dd5f700754fccbd0b05ea319d65d468e4c07676e2e0cd88aabef0377838b5a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/finite_traces.py` | independent | `cd92c2965ba48b375f19e33fc598e6f7e35a54b272240307e35c61c2225d5a72` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/formal_scope.py` | independent | `46ad5e745461184cf951d7e79db3721d69e403ff3f273e4d0454e25face2bc61` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/gates.py` | independent | `6f6710e89330a2e86bb37aca2d583d7f271461cc1a6aac87725a576db7c5f8b5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_images.py` | independent | `ab2e68ce771761bdf79f089eebc02c0e3b64de4ac74f4704b9c1ae2b344a3ca0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_pages.py` | independent | `5e459db582f55b8280b11a2d96720864bf4fa041d1adc4882aa62ed339989233` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_range_probe.py` | independent | `94f1367e878469c1e3729bc46ac0c26414ab8e4af096cba3859989be3201abf8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_stage_ranges.py` | independent | `1ce1ff6c208856feaf47375a638c80b81c688cf3e7593adf6fbc941d8064b081` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/guide_traceability.py` | independent | `b29aec984451a21cd08a0e0aae651ea997f2d07e474b276f0681603ce0b4c7ef` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/history.py` | independent | `5e9f206a9979bf98c3804c22c906c73a599d9f28ca6d52db2a1961dcdf772272` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/history_impact.py` | independent | `ad472a5a6b2d8b0381a7260d0e2b287df949467057ec2ce0abd765e4ece2675f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/incident.py` | independent | `25bbc1ecf4c4e96d8ea335d7219ae1e9bab4f92a950c40f586a63f19a4a24329` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/input_observations.py` | independent | `06501af670d35725e4d323714372ff89a1306bf223e2608f2dc0b78659235210` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/lean_proofs.py` | independent | `803fba0f919686b743c4c6f14547f64d36cd41c588dd03d175fad5c55a16fe75` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/lifecycle.py` | independent | `611baa6238b4e5775557a58d937589f716f1506958428fc940b28f0ade87d7a5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/manual_catalog.py` | independent | `9f262fd0e0023497ed2a151bbefe8b722ebc21bb561ac7106b9afe95820d0f63` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/migration_report.py` | independent | `cf1c83a8a6c39329381f949a48bbae0fcba8e8010da5be59c7d1ee4f2bebdef3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/monthly.py` | independent | `79b2db87b06620248c7440f4416febd961516182cffa68bf6220759043c37009` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_distribution.py` | independent | `23962735924946844898b4fecd04a855e90838a89bc3bc170411001c7f480cdc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_guide_index.py` | independent | `87c2c7011245748920b52c0c66afa4d88989108710a096a160bd6c48e52c1f81` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_perf_receipt.py` | independent | `5e450637875139abd224a770220a0e883d2b06a135b503c77bc959c3101ec4d8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_print_evidence.py` | independent | `be7ee0516e483c993d55b8d991e6a99690b5594eefb22037810d4e336b2765ba` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_pyodide_unit.py` | independent | `50cb5a416776cd65276d77f35334f3666a8ce9b4665d2f988279ecab5160f83c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_browser.py` | independent | `1cb7d695ca195fe933444dbaf80cacfc5cb2d43e0c74019377f034a504f803da` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_coverage.py` | independent | `398fcb301658f31e3e5ad4f2e33dba21b829af520ddfd91517131c7858caa45b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_spreadsheet_floor.py` | independent | `a73c01fcec397783f263f523f785f0c3b805a9cc0b45dee7b2e7335e161302d3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/native_travel_receipt.py` | independent | `d5f81325d3c779109c0eec638e7ce042645077b132d020238f17d4a473f5191e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/objectives.py` | independent | `dfe400696f104637afe257924209530949f3bc1f5ac096add1bec930ef9ec2f2` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/obligation_scope.py` | independent | `06a050a9b3aff97f6888b7c2500fd3ffd4b169372e9729da254882aea2dc8819` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/obligations.py` | independent | `03e8a611784fe3dd1b1659f21cd84590f9ecc02a3e6c492c38e7e1efa851de22` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/operation_report.py` | independent | `47d8596854aa766c5fc454b1e365d054a858f5127ab77350a17e5eb3d66ffe7a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/portal_shards.py` | independent | `cf7ab5f459accba3dcc643ac6ec82f581734b7adb123045f7d2c76e7146dc14d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/production_receipt.py` | independent | `92c8349aaf3acca0046188411f604f8d56006318dbfd1e51e03ce180aaabd300` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/provenance.py` | dedicated | `8f5575fe5e0a8f43e5e53cb5bcf36a88337d6fd08460ba9a9a6fe9fc6bfd4967` | `architecture` / `build/provenance-coverage.json` / 別プロセスを含む証跡の実ソース明細 |
| `packages/tools/ci/python_policy.py` | independent | `33dfb28eaccfefac165d19979055671685eb7f5304ca1f9512bf145151aa7f1c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/quint_checks.py` | independent | `2a098075cd999011a273f787bf6f665c30828de79f900a9d1e2e308819437685` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/reachability.py` | independent | `6bd5128f568b00c2e1406af9a7a709db2e10eccca106023f904613a36952de5b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/recover_evidence.py` | independent | `c73ef91d260ffa0a1edc5cb2738792df58a4cd24be398d1661f06cc2dc7570a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/registry.py` | independent | `e3ab2d98661bd442c0d06c0976c6e260471712fd68c4cf97943ec08f56aa3d65` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/release.py` | independent | `bdc456b28bd72b44c3c0be7e5c2d19df0e3d2c4a7f4b2f5cf6fa81bbb28d843f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/requirements.py` | independent | `08a585dd501e18c4626106d3fff19942cf088163e24ad9f0e3f4c3737b8d8d27` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/review_check.py` | independent | `c57b44d2c06257f7d185b63ce558457430e1e8a24786f17b02a04ca5a32b0f7a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/rollout.py` | independent | `55cbaf969a8c4bd4c3e20f9ce5629cbfabc114da7af873b24d9c55b32c4f283e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/sanitize_evidence.py` | independent | `f262500e150ff669a3199e66c73577983199c65c408f5ecb3064ccec372766d8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/screen_privacy.py` | independent | `4ae1beeb32dc3782521b4f0f5a45e144554d92f1395231bf738fa91a973d8a4e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/source_policy.py` | independent | `9b3290b33c61a3e2530e090205dcc79418758ffa6c422fdc2ebc5358b8d02d31` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/spec_coverage.py` | independent | `be7dfdb8f5636141f3bb7cb04920669e4a69b37a3baff922056a276749ea9815` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/sql_proofs.py` | independent | `a1ac0f5d52b85cc3268f72da1717784af785ffeb73a2790acf36ffcd3bc75678` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/static_checks.py` | independent | `084ead52db94486d5ce6414ec5148ef7570114ceb01c69087fc17a9bf73a2773` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/static_receipt.py` | independent | `faeb7172af0898d3e7f10e310773987a138d4e4702c443f78648b31b6574b83a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/suite_layout.py` | independent | `591bc8640a82c3cfc85670d7a2b8b133e6a13ec303e9eb237a57ef85ebd1d21d` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/ui_controls.py` | independent | `d1c5df774bf263f256064b4b636ed6bdfae063442b9a3f77b6536f80a996f516` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/video.py` | independent | `ca67472783879c0e5c88a1b31b5131d419c53b096a335a4ca539517c9da11af5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/video_codec.py` | independent | `085953b1027819c333c5feef358e7a263d5cd2f508eff4feafc91548324c4da3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/ci/video_manifest.py` | independent | `e63a8943a0170c3637db84f4e092b4b632cda52fe0fb5c6bd0a6862b78914fe1` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/design_docs.py` | independent | `98bc96f57ee026326fd12d2411909cced748ebbecd460c210b3b53cadcd43d32` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/log_inventory.py` | independent | `e248a2f88cca3831e901feb79ebdf2026b83e6fed48e8c134c3ba089b3a55cd5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/access_actions99.py` | independent | `3475c1b8c2e6e8478d7ad3abecd016d38d5c54934ce0415d1c6146b7e4f663e5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/admin_actions99.py` | independent | `9fa14dae6e958f9cb44d2917a8d49c78c52a4bd8b73311cb21dca196856cc722` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/approval_graph_compatibility.py` | dedicated | `50e6cbadb87f4b3d3d0b72754cb10618c55ff9e9e3d99d7b457835b0642c19dd` | `replay` / `build/evidence/compatibility-tools-coverage.json` / 旧・新版の同一DB実CLI/子処理を独立位置別に測定 |
| `packages/tools/testing/archive_policy96.py` | independent | `62d5150757c748525acc0777578acff1b8dc37ae7f155a11f76cbacdb04b4c5b` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/audit_scale.py` | independent | `87a7214b26e9141387ef9e220455c5ab0db2afd456c67d55b97c58db94dada42` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/authorization_cases.py` | independent | `d0c372860e35111bb2e0a91924df15aef3c4d959ee5c3898c76e905ded6bb4c8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/body_contract.py` | independent | `2a60a8fe9aa2bdae1f4f18b66a45c401d47f78c7ff3c4248826c85e3a90e9c5a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/browser_actions.py` | independent | `d31bf58019172493d9f8d2cb89ef290921e46a1917d771310f632c38c9001419` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/browser_contract.py` | independent | `75ab89e64574e5d12151a9f966ef02ad5a7844c799381588fa44e6807c9018c9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/cedar_observations.py` | independent | `9ab4f130abd28eb168a49c1824bc81e21b73c73789247fea63756dddd23f7445` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/compare_lean.py` | independent | `e8b3486c245cefa2c81252e9f46a6b835eae557f812fc8384d9aabe1fc3bce70` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/condition_results.py` | independent | `1ed7afb1cac229cd3bc667ba663a34dbe805a5038d5639ecda28f5d728cc98d5` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/coverage_gate.py` | independent | `e3fd77a57b38da36115df4a54c1b92fb6e7a7e08a8546133ed0b1a2d2551c12c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/crypto_inventory.py` | independent | `8f3e595ba8e34190a736a9b9d4a8e0e52d4775260ba10e30e2100b9774e10339` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/dashboard_actions99.py` | independent | `5be7a4e34de5d3b7b240ca2b8a5a4a607cec1754c60b06e6ec591013b2ae5540` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/decision_orders.py` | independent | `f683b1604352819e101b0293a101ae6a7ecba2040fb8fc5584c00e8a207cb8a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/draft_retry99.py` | independent | `86474b6a76a699fe1cf8458458e5067a7a0cb923422946ed870a0a67edd7526c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/encoder_journey.py` | dedicated | `8583d9c30abed9872946a0d3da74c67bc5045b120a4a793ce06091c3c39dc75a` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/encoder_probe.py` | dedicated | `2302900885bc71e14d219ea884eb67a6fcace454c43cbae882f1292a4903b11d` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/encoder_unit.py` | dedicated | `0802696981877690f5f1d36fb3346369f3d0d88298247babde57bcdb33a5c3b5` | `distribution` / `build/evidence/encoder-tools-coverage.json` / 同一実encoder実行に連動した独立検査器の位置別下限 |
| `packages/tools/testing/evidence.py` | independent | `493aca1873628199a6a998b7e51895d5f39c46f7349ffaab06369f4873a4a79a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/failure_delivery.py` | dedicated | `277550d310452d0ea2b6313f49d6fdd6caa8b57d0acd8011e1e9e37d0b3a97fd` | `architecture` / `build/failure-delivery-coverage.json` / 既存ロック済み実Moto障害配信と独立フィルター境界検査の位置別測定（実AWSではない） |
| `packages/tools/testing/frontend_build_coverage.py` | independent | `1579f82472e7d13a79479bfc0c26f7997b3169ff772b35edae45c8f716c21361` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_coverage_boot.py` | independent | `84b77517d9e255b08231e2b4e02dd5436227f7656bbcfc9d97408d2ad8ff6319` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_coverage_report.py` | independent | `92c7423f83f8bf358a470ac1e0895653c8f3c7aa61df1d490f1085736cd22d7c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/frontend_pyodide_unit.py` | independent | `c582da5abc81100cebbfa37e53998285a1e60b2a765ab1140b4de5ede7d2d7e0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/graph_policy96.py` | independent | `099adf5587f948c7e46efe87d27e02b5f6682232f754718a86a9963bbf047ec0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/http_contracts.py` | independent | `df9a0415fa89da2fc51cbc3452e24a4d0a6df5207a231dafb37912567f7dd428` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/http_trace.py` | independent | `9ea41ee58b8663c79ae2af5d44b7d6804063d00743fc8239f87e2bedad1fdc0e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/inquiry_actions99.py` | independent | `98cb3a6ea04365b9f77393e63d123119ffc3b8806a60a740b66e09193f852b7c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/interruptions.py` | independent | `30b5bbc1bf41170aecb4140fa10221a1f5dda0b7de6920e878bda97f2ed3ef26` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/lambda_build_coverage.py` | independent | `cd39de0e8375b4d4884be93935375dd1f3a29a7ae35a5a7bda4ff6c771687276` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/lifecycle_policy96.py` | independent | `e5084440c30dcb6770bd1c665ec589cbe9f9257e67c0c6386909c8d1ea31b187` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/local_portal.py` | independent | `26a0c997764db47bfe025d97452e5e62d0acebd149f6829ca9514f4446089b96` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/manual_actions.py` | independent | `5119d10bdaa7b121f329f602ad6f9f595f922d870526808f42d8c79aeb986eb0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/migration_lab.py` | independent | `b97764bd561aeb07cdd6934c6abd5a8858e667966afc2b4ded7c7f530049ccc6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/mutation.py` | independent | `05193eb755c0a39756349c0d7e73da664eeeb55000ec6b5dfb5c5bd03a1cb0ab` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/native_policy96.py` | independent | `60294c79909c5c0c4ef897149baa2a6793a7e5a552084d0af877f4c77eea6108` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/native_spreadsheet_compatibility.py` | dedicated | `de3f1ebc6b38c49e03b5c8f6f9dd937942fa14f1d57cfc48acf6cd540a041def` | `replay` / `build/evidence/compatibility-tools-coverage.json` / 旧・新版の同一DB実CLI/子処理を独立位置別に測定 |
| `packages/tools/testing/obligation_runtime.py` | independent | `5dd09863aa8d22416ab72d073228f80f60d91bed721b3de312a96b309d52a16f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/operation_contract.py` | independent | `7158213d8ef644b43d5af80525f2458eb8c4dbcf24ea59ae059c5f817db464c7` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/operations_policy96.py` | independent | `80ba9f9a4c22f45546e9bd0c2483decd0a413086a0b2b6f09972d706ce9cce9e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/paging_evidence.py` | independent | `f7675968f7774d2c01b12b5c2a58a9b52e4bd9b3c2eb1e33a20d8199cda8910c` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/parameter_contract.py` | independent | `aa0f8086c8a8a85f3e5431061f776f30ff16633b0bcf15ef0bfcfc6d31fdebdc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/permission_inventory.py` | independent | `d0bb704605267680817358ef8af3ae65ded78a97ee1cbbd8bb216801d72e333f` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/provenance_coverage.py` | independent | `280f4cb56418a9c19363dcec438801a69ce22b0f5a264ff844321534efa3bf74` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/publication_replay.py` | independent | `c32f5a1cdc87f63ceeea942fd247fd7624fd014d623c86744d61fe42da38910a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/reader_actions99.py` | independent | `b20fd21f6c595da2e3b5fa6e871c84e492e29d696ad0a7107e38df42177b49f8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/reader_journey99.py` | independent | `34df05edda61c57e69cf076239fb05b1c81a3851303fe3cb6578b88ed7dee1d9` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/record_fields.py` | independent | `e70df7ad407b23a209133749b8e76360f2af07c05149a69ded971804ae1e83a6` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/recovery.py` | independent | `9faf42865424063887dab0e718fb2b668e96a1254fa884954c2a9799d7d19942` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/recovery_evidence.py` | independent | `c87bd1697e5e4fe7d7fab595ed3ead2a47103d81683c522c58a0feaaf92b8233` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/regression.py` | independent | `197ad5d2c36befd7c122b94e2c8adba0ccd853f9f46e96560676add8bef30276` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/release_drill.py` | independent | `9c1f060fe22048a2fe165311aedb2fb44b8710f9748bfcb63c0ab04a166bc1f0` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/remaining_policy96.py` | independent | `50b1731e300bd32b7eedde7307f4a5db443d3ff851ce2b9b81981ed4fdb588cc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/request_contract.py` | independent | `b0a0ca3ec01267c03a54f30f277329b3e380f8e37875f77a76bd3444724f6806` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/review_actions99.py` | independent | `0a839ddc303a01fc3e3e24b6acc27554b4611e0074113478a21baa17d64f1371` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/screen_routes.py` | independent | `b1f56550f2902f449f69b6e580363fd6bd8db4846b0db38d1d7f8dd1d23af793` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/screen_source.py` | independent | `889f08fa33894375bf4f9ab5aa9f302df8ca4e084a8ca2a33cacf4b0dc5287fa` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/settings_actions99.py` | independent | `693d10d70be9ea8c184a53bef81389008f9a052c26164deb9751b111fcd49b8e` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/sql_meaning.py` | independent | `6166f2876ba118ccfc2314b1d37fd6148dcaff14ed1e340875c688347df6f506` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/sql_mutations.py` | independent | `db982bb3db740330134c238028a352ec93d6d7db0c8bb5228f295581cf4b51f8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/sql_replay.py` | independent | `a37feca321e044cd5783c6ef91cac40a4bd39afc762a493fbb196089f09a81f3` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_evidence.py` | independent | `52af96491ae43ca4c38723641967982084188d8daf6411f7d1ee03d15f99f746` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_inventory.py` | independent | `0b52496e9f726a5d3010b115249c949fb001f259775d6f6dd372c0dc9a09aa77` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_routes.py` | independent | `aaffec02bd889250a0b2aa9d0cc1c32dc487f090b9f6b213954d3f637c1bddbc` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/storage_trace.py` | independent | `974f22e1a845f0a3197a6b753d1274ccd1d5906b83e8209ba69f6eab930bb372` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/synthetic_lifecycle.py` | dedicated | `78e25eb412b5fbc572a9931a74ecbb7ff6d55c5c80b01e3eded6c5cb60976a78` | `architecture` / `build/synthetic-lifecycle-coverage.json` / 既存の実Moto経路と合成構成の正負検査を同一ソースで位置別に測定 |
| `packages/tools/testing/tools_cli_coverage.py` | independent | `8e4581d3dd2b5b1484263d7d4cb39cd5b97cf02ef957c0f661009d584c0f7486` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/type_detection.py` | independent | `ab2610e4a5d84f44f5a04a4b002744e90611451b774fbcc6b9c449cbfb797133` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/version_compatibility.py` | dedicated | `db1bd287516c965916d55ee1ffc595e46ac5322b2899d9ba14ed9a1e1a5de6d5` | `replay` / `build/tools-cli-coverage.json` / 旧新版CLIの各局面を別プロセスで測定 |
| `packages/tools/testing/wiki_scale.py` | independent | `45ecfc7cfe077dea815a99f467e298ee67f62498222d2d543bab2411ed313a23` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/testing/writer_journey99.py` | independent | `cf1bed0096705042a1ed20f50886fd5213c67f1ea45a05db1853e915fb2dfc7a` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |
| `packages/tools/verify.py` | independent | `6172f12e90c405c5ae5ee8aed0a1b709d91f248bbee51b853501f3ac945c1db8` | `acceptance` / `build/unit-coverage.json` / 独立ファイル下限 |

## 単体測定の対象モジュール

| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |
| --- | --- | ---: | ---: | ---: |
| backend | C0（行） | 3919 / 3963 | 98.89％ | 90％ |
| backend | C1（分岐） | 1289 / 1340 | 96.19％ | 85％ |
| database | C0（行） | 302 / 310 | 97.42％ | 90％ |
| database | C1（分岐） | 115 / 126 | 91.27％ | 85％ |
| agent | C0（行） | 185 / 185 | 100.00％ | 90％ |
| agent | C1（分岐） | 72 / 72 | 100.00％ | 85％ |
| model | C0（行） | 1709 / 1771 | 96.50％ | 90％ |
| model | C1（分岐） | 854 / 890 | 95.96％ | 85％ |
| infra | C0（行） | 314 / 327 | 96.02％ | 90％ |
| infra | C1（分岐） | 123 / 132 | 93.18％ | 85％ |
| frontend | C0（行） | 1637 / 1697 | 96.46％ | 90％ |
| frontend | C1（分岐） | 763 / 818 | 93.28％ | 85％ |
| tools | C0（行） | 19596 / 19988 | 98.04％ | 90％ |
| tools | C1（分岐） | 8967 / 9384 | 95.56％ | 85％ |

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
| `packages/backend/src/api.py`（独立） | 46 / 46 | 2 / 2 |
| `packages/backend/src/apis/announcements.py`（独立・分岐なし） | 22 / 22 | 分岐なし |
| `packages/backend/src/apis/approvals.py`（独立） | 35 / 35 | 2 / 2 |
| `packages/backend/src/apis/documents.py`（独立） | 63 / 63 | 2 / 2 |
| `packages/backend/src/apis/inquiries.py`（独立） | 30 / 30 | 2 / 2 |
| `packages/backend/src/apis/knowledge.py`（独立） | 21 / 21 | 4 / 4 |
| `packages/backend/src/apis/organizations.py`（独立・分岐なし） | 31 / 31 | 分岐なし |
| `packages/backend/src/apis/profiles.py`（独立） | 33 / 33 | 4 / 4 |
| `packages/backend/src/apis/publication.py`（独立・分岐なし） | 22 / 22 | 分岐なし |
| `packages/backend/src/apis/regulations.py`（独立・分岐なし） | 23 / 23 | 分岐なし |
| `packages/backend/src/apis/reports.py`（独立・分岐なし） | 20 / 20 | 分岐なし |
| `packages/backend/src/approval_graph.py`（独立） | 115 / 115 | 40 / 40 |
| `packages/backend/src/authentication.py`（独立） | 54 / 54 | 16 / 16 |
| `packages/backend/src/browser_session.py`（独立） | 48 / 48 | 12 / 12 |
| `packages/backend/src/catalog.py`（独立） | 174 / 174 | 71 / 72 |
| `packages/backend/src/core/citations.py`（独立） | 54 / 54 | 28 / 28 |
| `packages/backend/src/cover_image.py`（独立） | 76 / 77 | 34 / 36 |
| `packages/backend/src/directory.py`（独立） | 124 / 124 | 30 / 30 |
| `packages/backend/src/errors.py`（独立） | 10 / 10 | 2 / 2 |
| `packages/backend/src/event_log.py`（独立） | 81 / 81 | 10 / 10 |
| `packages/backend/src/governance.py`（独立） | 354 / 360 | 131 / 140 |
| `packages/backend/src/insights.py`（独立） | 106 / 108 | 42 / 44 |
| `packages/backend/src/messages.py`（独立） | 55 / 55 | 32 / 32 |
| `packages/backend/src/native_activation.py`（独立） | 51 / 53 | 14 / 16 |
| `packages/backend/src/native_evidence.py`（独立） | 128 / 129 | 48 / 50 |
| `packages/backend/src/native_review.py`（独立） | 134 / 134 | 60 / 60 |
| `packages/backend/src/operations.py`（独立） | 153 / 154 | 62 / 64 |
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
| `packages/backend/src/schemas.py`（独立） | 124 / 125 | 17 / 18 |
| `packages/backend/src/spreadsheet.py`（独立） | 482 / 487 | 187 / 192 |
| `packages/backend/src/verification_cleanup.py`（独立） | 134 / 137 | 83 / 86 |
| `packages/backend/src/wiki.py`（独立） | 564 / 584 | 205 / 220 |
| `packages/backend/src/worker.py`（独立） | 53 / 53 | 14 / 14 |
| `packages/database/src/objects.py`（独立） | 26 / 26 | 6 / 6 |
| `packages/database/src/store.py`（独立） | 276 / 284 | 109 / 120 |
| `packages/frontend/src/web_app/actions/attachment_download.py`（独立） | 17 / 17 | 2 / 2 |
| `packages/frontend/src/web_app/actions/markdown_import.py`（独立） | 133 / 135 | 73 / 76 |
| `packages/frontend/src/web_app/components/controls.py`（独立） | 49 / 49 | 24 / 24 |
| `packages/frontend/src/web_app/editor.py`（独立） | 312 / 312 | 175 / 178 |
| `packages/frontend/src/web_app/native_grid.py`（独立） | 686 / 731 | 277 / 314 |
| `packages/frontend/src/web_app/native_tables.py`（独立） | 226 / 239 | 118 / 130 |
| `packages/frontend/src/web_app/routing/navigation.py`（独立） | 89 / 89 | 26 / 26 |
| `packages/frontend/src/web_app/runtime/articles.py`（独立） | 55 / 55 | 36 / 36 |
| `packages/frontend/src/web_app/runtime/dashboard_inputs.py`（独立） | 19 / 19 | 8 / 8 |
| `packages/frontend/src/web_app/runtime/organization_inputs.py`（独立） | 8 / 8 | 2 / 2 |
| `packages/frontend/src/web_app/runtime/reader_state.py`（独立） | 43 / 43 | 22 / 22 |
| `packages/infra/app.py` | 147 / 156 | 26 / 30 |
| `packages/infra/approval_graph_floor.py` | 167 / 171 | 97 / 102 |
| `packages/model/src/decision.py`（独立） | 12 / 12 | 4 / 4 |
| `packages/model/src/spreadsheet_chart.py`（独立） | 268 / 274 | 149 / 152 |
| `packages/model/src/spreadsheet_data_table.py`（独立） | 228 / 228 | 101 / 102 |
| `packages/model/src/spreadsheet_formula.py`（独立） | 568 / 593 | 253 / 270 |
| `packages/model/src/spreadsheet_functions.py`（独立） | 343 / 349 | 198 / 202 |
| `packages/model/src/spreadsheet_pivot.py`（独立） | 290 / 315 | 149 / 160 |
| `packages/tools/build_encoder.py`（独立） | 21 / 22 | 7 / 8 |
| `packages/tools/ci/acceptance_verdict.py`（独立） | 47 / 47 | 14 / 14 |
| `packages/tools/ci/account_capacity.py`（独立） | 74 / 74 | 20 / 20 |
| `packages/tools/ci/alias_history.py`（独立） | 128 / 128 | 68 / 68 |
| `packages/tools/ci/approval_graph_rollout.py`（独立） | 158 / 169 | 75 / 82 |
| `packages/tools/ci/architecture_matrix.py`（独立） | 102 / 103 | 41 / 42 |
| `packages/tools/ci/archive_storage.py`（独立） | 221 / 221 | 92 / 92 |
| `packages/tools/ci/artifact_source.py`（独立） | 137 / 137 | 76 / 76 |
| `packages/tools/ci/assurance.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/auth_smoke.py`（独立） | 28 / 28 | 6 / 6 |
| `packages/tools/ci/browser_coverage.py`（独立） | 191 / 202 | 64 / 66 |
| `packages/tools/ci/browser_download.py`（独立） | 246 / 246 | 107 / 108 |
| `packages/tools/ci/browser_runs.py`（独立） | 114 / 114 | 40 / 40 |
| `packages/tools/ci/browser_trace.py`（独立） | 76 / 76 | 30 / 30 |
| `packages/tools/ci/capacity.py`（独立） | 386 / 404 | 207 / 226 |
| `packages/tools/ci/capacity_estimates.py`（独立） | 57 / 57 | 40 / 40 |
| `packages/tools/ci/cognito/index.py`（独立） | 22 / 22 | 8 / 8 |
| `packages/tools/ci/conflict_schedule.py`（独立） | 131 / 131 | 64 / 64 |
| `packages/tools/ci/core_capture.py`（独立） | 266 / 268 | 96 / 98 |
| `packages/tools/ci/decision_examples.py`（独立） | 57 / 57 | 36 / 36 |
| `packages/tools/ci/decision_report.py`（独立） | 66 / 66 | 26 / 26 |
| `packages/tools/ci/decision_space.py`（独立） | 89 / 89 | 40 / 40 |
| `packages/tools/ci/dependencies.py`（独立） | 180 / 186 | 69 / 74 |
| `packages/tools/ci/design_check.py`（独立） | 56 / 56 | 14 / 14 |
| `packages/tools/ci/developer_guide.py`（独立） | 75 / 75 | 32 / 32 |
| `packages/tools/ci/development.py`（独立） | 252 / 252 | 108 / 108 |
| `packages/tools/ci/difference.py`（独立） | 117 / 118 | 35 / 36 |
| `packages/tools/ci/entrypoints.py`（独立） | 180 / 180 | 100 / 100 |
| `packages/tools/ci/evidence_inputs.py`（独立） | 147 / 147 | 88 / 90 |
| `packages/tools/ci/feature_receipt.py`（独立） | 121 / 122 | 22 / 22 |
| `packages/tools/ci/finite_check.py`（独立） | 151 / 152 | 49 / 50 |
| `packages/tools/ci/finite_traces.py`（独立） | 43 / 43 | 20 / 20 |
| `packages/tools/ci/formal_scope.py`（独立） | 19 / 19 | 12 / 12 |
| `packages/tools/ci/gates.py`（独立） | 271 / 278 | 153 / 160 |
| `packages/tools/ci/guide_images.py`（独立） | 59 / 59 | 24 / 24 |
| `packages/tools/ci/guide_pages.py`（独立） | 113 / 114 | 41 / 42 |
| `packages/tools/ci/guide_range_probe.py`（独立） | 100 / 100 | 48 / 48 |
| `packages/tools/ci/guide_stage_ranges.py`（独立） | 168 / 168 | 78 / 78 |
| `packages/tools/ci/guide_traceability.py`（独立） | 322 / 331 | 171 / 180 |
| `packages/tools/ci/history.py`（独立） | 594 / 630 | 260 / 294 |
| `packages/tools/ci/history_impact.py`（独立） | 1148 / 1192 | 792 / 864 |
| `packages/tools/ci/incident.py`（独立） | 23 / 23 | 6 / 6 |
| `packages/tools/ci/input_observations.py`（独立） | 83 / 83 | 28 / 28 |
| `packages/tools/ci/lean_proofs.py`（独立） | 134 / 135 | 47 / 48 |
| `packages/tools/ci/lifecycle.py`（独立） | 100 / 100 | 25 / 28 |
| `packages/tools/ci/manual_catalog.py`（独立） | 107 / 108 | 53 / 54 |
| `packages/tools/ci/migration_report.py`（独立） | 49 / 49 | 18 / 18 |
| `packages/tools/ci/monthly.py`（独立） | 44 / 44 | 18 / 18 |
| `packages/tools/ci/native_distribution.py`（独立） | 125 / 131 | 48 / 54 |
| `packages/tools/ci/native_guide_index.py`（独立） | 132 / 132 | 73 / 74 |
| `packages/tools/ci/native_perf_receipt.py`（独立） | 93 / 95 | 42 / 44 |
| `packages/tools/ci/native_print_evidence.py`（独立） | 29 / 30 | 21 / 22 |
| `packages/tools/ci/native_pyodide_unit.py`（独立） | 120 / 121 | 46 / 48 |
| `packages/tools/ci/native_spreadsheet_browser.py`（独立） | 298 / 306 | 78 / 82 |
| `packages/tools/ci/native_spreadsheet_coverage.py`（独立） | 577 / 606 | 304 / 340 |
| `packages/tools/ci/native_spreadsheet_floor.py`（独立） | 88 / 90 | 54 / 56 |
| `packages/tools/ci/native_travel_receipt.py`（独立） | 91 / 91 | 18 / 18 |
| `packages/tools/ci/objectives.py`（独立） | 40 / 40 | 22 / 22 |
| `packages/tools/ci/obligation_scope.py`（独立） | 182 / 183 | 74 / 76 |
| `packages/tools/ci/obligations.py`（独立） | 206 / 214 | 103 / 116 |
| `packages/tools/ci/operation_report.py`（独立） | 81 / 81 | 36 / 36 |
| `packages/tools/ci/portal_shards.py`（独立） | 208 / 208 | 74 / 74 |
| `packages/tools/ci/production_receipt.py`（独立） | 25 / 25 | 7 / 8 |
| `packages/tools/ci/python_policy.py`（独立） | 175 / 175 | 104 / 104 |
| `packages/tools/ci/quint_checks.py`（独立） | 110 / 111 | 37 / 40 |
| `packages/tools/ci/reachability.py`（独立） | 424 / 437 | 255 / 264 |
| `packages/tools/ci/recover_evidence.py`（独立） | 62 / 63 | 31 / 32 |
| `packages/tools/ci/registry.py`（独立） | 34 / 34 | 16 / 16 |
| `packages/tools/ci/release.py`（独立） | 32 / 32 | 11 / 12 |
| `packages/tools/ci/requirements.py`（独立） | 34 / 34 | 18 / 18 |
| `packages/tools/ci/review_check.py`（独立） | 68 / 69 | 21 / 22 |
| `packages/tools/ci/rollout.py`（独立） | 27 / 27 | 6 / 6 |
| `packages/tools/ci/sanitize_evidence.py`（独立） | 26 / 26 | 16 / 16 |
| `packages/tools/ci/screen_privacy.py`（独立） | 51 / 51 | 20 / 20 |
| `packages/tools/ci/source_policy.py`（独立） | 148 / 152 | 95 / 100 |
| `packages/tools/ci/spec_coverage.py`（独立） | 194 / 194 | 110 / 110 |
| `packages/tools/ci/sql_proofs.py`（独立） | 132 / 133 | 49 / 50 |
| `packages/tools/ci/static_checks.py`（独立） | 139 / 139 | 65 / 66 |
| `packages/tools/ci/static_receipt.py`（独立） | 159 / 160 | 53 / 56 |
| `packages/tools/ci/suite_layout.py`（独立） | 25 / 26 | 11 / 12 |
| `packages/tools/ci/ui_controls.py`（独立） | 123 / 123 | 76 / 76 |
| `packages/tools/ci/video.py`（独立） | 112 / 113 | 19 / 20 |
| `packages/tools/ci/video_codec.py`（独立） | 54 / 54 | 10 / 10 |
| `packages/tools/ci/video_manifest.py`（独立） | 102 / 102 | 16 / 16 |
| `packages/tools/design_docs.py`（独立） | 240 / 241 | 127 / 128 |
| `packages/tools/log_inventory.py`（独立） | 239 / 254 | 108 / 124 |
| `packages/tools/testing/access_actions99.py`（独立） | 57 / 57 | 30 / 30 |
| `packages/tools/testing/admin_actions99.py`（独立） | 78 / 78 | 38 / 38 |
| `packages/tools/testing/archive_policy96.py`（独立） | 44 / 44 | 22 / 22 |
| `packages/tools/testing/audit_scale.py`（独立） | 34 / 36 | 8 / 8 |
| `packages/tools/testing/authorization_cases.py`（独立） | 39 / 39 | 16 / 16 |
| `packages/tools/testing/body_contract.py`（独立） | 85 / 85 | 26 / 26 |
| `packages/tools/testing/browser_actions.py`（独立） | 58 / 58 | 26 / 26 |
| `packages/tools/testing/browser_contract.py`（独立） | 247 / 252 | 111 / 116 |
| `packages/tools/testing/cedar_observations.py`（独立） | 29 / 29 | 8 / 8 |
| `packages/tools/testing/compare_lean.py`（独立） | 14 / 14 | 4 / 4 |
| `packages/tools/testing/condition_results.py`（独立） | 117 / 117 | 78 / 78 |
| `packages/tools/testing/coverage_gate.py`（独立） | 539 / 552 | 274 / 286 |
| `packages/tools/testing/crypto_inventory.py`（独立） | 97 / 100 | 36 / 40 |
| `packages/tools/testing/dashboard_actions99.py`（独立） | 48 / 48 | 24 / 24 |
| `packages/tools/testing/decision_orders.py`（独立） | 13 / 13 | 4 / 4 |
| `packages/tools/testing/draft_retry99.py`（独立） | 42 / 42 | 18 / 18 |
| `packages/tools/testing/evidence.py`（独立） | 127 / 128 | 54 / 56 |
| `packages/tools/testing/frontend_build_coverage.py`（独立） | 113 / 117 | 38 / 42 |
| `packages/tools/testing/frontend_coverage_boot.py`（独立） | 50 / 50 | 10 / 10 |
| `packages/tools/testing/frontend_coverage_report.py`（独立） | 157 / 171 | 90 / 96 |
| `packages/tools/testing/frontend_pyodide_unit.py`（独立） | 240 / 242 | 84 / 86 |
| `packages/tools/testing/graph_policy96.py`（独立） | 39 / 39 | 20 / 20 |
| `packages/tools/testing/http_contracts.py`（独立） | 197 / 217 | 143 / 162 |
| `packages/tools/testing/http_trace.py`（独立） | 590 / 614 | 304 / 328 |
| `packages/tools/testing/inquiry_actions99.py`（独立） | 50 / 50 | 24 / 24 |
| `packages/tools/testing/interruptions.py`（独立） | 9 / 9 | 2 / 2 |
| `packages/tools/testing/lambda_build_coverage.py`（独立） | 183 / 186 | 62 / 66 |
| `packages/tools/testing/lifecycle_policy96.py`（独立） | 61 / 61 | 30 / 30 |
| `packages/tools/testing/local_portal.py`（独立） | 24 / 24 | 4 / 4 |
| `packages/tools/testing/manual_actions.py`（独立） | 42 / 42 | 20 / 20 |
| `packages/tools/testing/migration_lab.py`（独立） | 20 / 20 | 6 / 6 |
| `packages/tools/testing/mutation.py`（独立） | 83 / 87 | 23 / 26 |
| `packages/tools/testing/native_policy96.py`（独立） | 32 / 32 | 18 / 18 |
| `packages/tools/testing/obligation_runtime.py`（独立） | 113 / 113 | 30 / 30 |
| `packages/tools/testing/operation_contract.py`（独立） | 109 / 110 | 39 / 40 |
| `packages/tools/testing/operations_policy96.py`（独立） | 91 / 91 | 64 / 64 |
| `packages/tools/testing/paging_evidence.py`（独立） | 214 / 219 | 113 / 118 |
| `packages/tools/testing/parameter_contract.py`（独立） | 45 / 45 | 10 / 10 |
| `packages/tools/testing/permission_inventory.py`（独立） | 9 / 9 | 6 / 6 |
| `packages/tools/testing/provenance_coverage.py`（独立） | 59 / 59 | 22 / 22 |
| `packages/tools/testing/publication_replay.py`（独立） | 40 / 40 | 14 / 14 |
| `packages/tools/testing/reader_actions99.py`（独立） | 47 / 47 | 24 / 24 |
| `packages/tools/testing/reader_journey99.py`（独立） | 89 / 89 | 44 / 44 |
| `packages/tools/testing/record_fields.py`（独立） | 60 / 60 | 36 / 36 |
| `packages/tools/testing/recovery.py`（独立） | 299 / 307 | 49 / 54 |
| `packages/tools/testing/recovery_evidence.py`（独立） | 28 / 28 | 10 / 10 |
| `packages/tools/testing/regression.py`（独立） | 45 / 47 | 18 / 20 |
| `packages/tools/testing/release_drill.py`（独立） | 24 / 24 | 4 / 4 |
| `packages/tools/testing/remaining_policy96.py`（独立） | 72 / 72 | 40 / 40 |
| `packages/tools/testing/request_contract.py`（独立） | 116 / 117 | 47 / 48 |
| `packages/tools/testing/review_actions99.py`（独立） | 48 / 48 | 24 / 24 |
| `packages/tools/testing/screen_routes.py`（独立） | 495 / 501 | 287 / 296 |
| `packages/tools/testing/screen_source.py`（独立） | 185 / 189 | 78 / 82 |
| `packages/tools/testing/settings_actions99.py`（独立） | 71 / 71 | 30 / 30 |
| `packages/tools/testing/sql_meaning.py`（独立） | 108 / 108 | 50 / 50 |
| `packages/tools/testing/sql_mutations.py`（独立） | 84 / 84 | 36 / 36 |
| `packages/tools/testing/sql_replay.py`（独立） | 141 / 143 | 42 / 44 |
| `packages/tools/testing/storage_evidence.py`（独立） | 68 / 68 | 32 / 32 |
| `packages/tools/testing/storage_inventory.py`（独立） | 210 / 223 | 108 / 120 |
| `packages/tools/testing/storage_routes.py`（独立） | 92 / 94 | 45 / 48 |
| `packages/tools/testing/storage_trace.py`（独立） | 166 / 166 | 69 / 72 |
| `packages/tools/testing/tools_cli_coverage.py`（独立） | 190 / 190 | 60 / 60 |
| `packages/tools/testing/type_detection.py`（独立） | 55 / 55 | 26 / 26 |
| `packages/tools/testing/wiki_scale.py`（独立） | 87 / 87 | 26 / 26 |
| `packages/tools/testing/writer_journey99.py`（独立） | 63 / 63 | 32 / 32 |
| `packages/tools/verify.py`（独立） | 186 / 189 | 35 / 36 |

## 独立単体・分岐なしの検証

C0下限は必須です。C1は分岐がない実ソースと0/0の明細が一致したものだけ該当なしです。
- `packages/agent/src/candidates.py`: 候補の選別と順位はsimilarに委譲し、識別子の写像だけを行う。（正本SHA256 `c3a220caf0f94de79581f921493caea99d5097fe4536d96174abb34eac6ea623`）
- `packages/backend/src/apis/announcements.py`: 連絡と通知の許可確認は業務処理に委ねる。（正本SHA256 `85acc3739f32c0f3dbdfc66c208ba7d6629f63fcb1f9c92a1c0545913729f153`）
- `packages/backend/src/apis/organizations.py`: 所属・権限と事前照合は組織の処理で判定する。（正本SHA256 `c66ab47fca744930c6e9457bd89ae8afb3f7aa681a074c51bf6ea81791b4a28c`）
- `packages/backend/src/apis/publication.py`: 公開操作と個人下書きの世代は保存処理で判定する。（正本SHA256 `b8dc8184788fbba90cc47a481cc3c0ce0224641d3632540b6a1a569bbc9b8691`）
- `packages/backend/src/apis/regulations.py`: 規程の適合は判定器に委ねる。（正本SHA256 `e36bf8b6a0a7fa822675acdb8359ae0e3af2c3f0dbcf54f0510b2437b9e839f4`）
- `packages/backend/src/apis/reports.py`: 監査期間と閲覧可否は監査処理で検査する。（正本SHA256 `054885e15e7752efb628f70e4257144a6c6fc59f65482585843116a52fa0dfb9`）
- `packages/backend/src/responses/common.py`: 共通・エラー応答は宣言型であり、型と余剰項目の判定はPydanticに委譲する。（正本SHA256 `9b39b553f3b346a44cc394b2bafbfdb089f46a989fd178f97871952e3eb52c8e`）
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
通常と再ビルドの各回で空の展開先から実ハンドラーを起動し、経路数、未認証と配信元不一致の拒否を確認します。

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
| `packages/tools/testing/version_compatibility.py` | C0（行） | 96 / 96 | 100.00％ | 90％ |
| `packages/tools/testing/version_compatibility.py` | C1（分岐） | 17 / 20 | 85.00％ | 85％ |

## 合成ライフサイクル検査器の独立位置別計測

[全計測位置](synthetic-lifecycle-coverage.json)・[実合成経路と未実行境界](synthetic-lifecycle.json)

| 対象 | C0 | C1 |
| --- | ---: | ---: |
| packages/tools/testing/synthetic_lifecycle.py | 389/394 | 40/44 |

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
| packages/tools/testing/native_spreadsheet_compatibility.py | 385/388 | 42/44 |

## 画面配布・オフライン再生成CLIの専用計測

[同じ版の実CLI・拒否局面の明細](frontend-build-coverage.json)

固定資材からの実配布ビルドとオフライン再生成、隔離された不正入力の拒否を観測します。
画面の操作E2Eや各パッケージの単体・全体計測とは合算しません。

| 指標 | 実行数 / 総数 | 実測 | 合格条件 |
| --- | ---: | ---: | ---: |
| C0（行） | 174 / 179 | 97.21％ | 90％ |
| C1（分岐） | 54 / 60 | 90.00％ | 85％ |

## ブラウザー専用の行・分岐計測

[ブラウザー実測の入力と集計](browser-coverage.json)

合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。

| 指標 | 実行数 / 対象数 | 実測 |
| --- | ---: | ---: |
| C0（行） | 4893 / 14588 | 33.54％ |
| C1（分岐） | 1844 / 7561 | 24.39％ |

## 表計算有効版の独立ブラウザー計測

[実測の全位置・各局面と元データ](native-spreadsheet-coverage.json)

表計算有効・無効の実Pyodide計測と同一配布物での位置和集合。CPythonの単体・全体ゲートとは別です。
表計算専用は全 native_ モジュールと共有表計算modelを一切除かず抽出します。
計測器付き性能操作は各幅で入力30回・派生30回・再送回復を独立実行します。回復工程に時間測定値はなく、通常版p95とは合算しません。

| 範囲 | 指標 | 実行 / 対象 | 実測 | 下限 | 判定 |
| --- | --- | ---: | ---: | ---: | --- |
| 有効・全配布 | branch | 4931/7561 | 65.22％ | 85％ | 未達 |
| 有効・全配布 | line | 10854/14588 | 74.40％ | 90％ | 未達 |
| 無効・全配布 | branch | 1844/7561 | 24.39％ | 85％ | 未達 |
| 無効・全配布 | line | 4893/14588 | 33.54％ | 90％ | 未達 |
| 全配布の位置和集合 | branch | 5783/7561 | 76.48％ | 85％ | 未達 |
| 全配布の位置和集合 | line | 12305/14588 | 84.35％ | 90％ | 未達 |
| 有効・表計算専用 | branch | 3814/4745 | 80.38％ | 85％ | 未達 |
| 有効・表計算専用 | line | 8282/9338 | 88.69％ | 90％ | 未達 |

| 表計算専用ソース | C0 実行/対象 | C1 実行/対象 |
| --- | ---: | ---: |
| `native_batch.py` | 216/248 | 115/138 |
| `native_borders.py` | 122/126 | 58/62 |
| `native_chart_ui.py` | 372/385 | 157/178 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_data_ui.py` | 282/284 | 114/117 |
| `native_export_ui.py` | 400/413 | 170/189 |
| `native_format.py` | 86/95 | 53/62 |
| `native_formula.py` | 79/91 | 31/37 |
| `native_grid.py` | 626/731 | 276/387 |
| `native_grid_ui.py` | 1302/1389 | 505/575 |
| `native_import_ui.py` | 227/237 | 65/76 |
| `native_inline_ui.py` | 267/282 | 118/138 |
| `native_merges.py` | 170/188 | 93/108 |
| `native_pivot_ui.py` | 317/371 | 136/166 |
| `native_rule_ui.py` | 277/281 | 141/147 |
| `native_state.py` | 46/46 | 11/12 |
| `native_table_ui.py` | 326/365 | 135/172 |
| `native_tables.py` | 203/239 | 103/142 |
| `spreadsheet_chart.py` | 246/274 | 142/178 |
| `spreadsheet_data_table.py` | 204/228 | 92/117 |
| `spreadsheet_display.py` | 43/43 | 22/22 |
| `spreadsheet_export.py` | 507/553 | 273/312 |
| `spreadsheet_formula.py` | 497/593 | 225/301 |
| `spreadsheet_functions.py` | 277/349 | 161/220 |
| `spreadsheet_import.py` | 474/630 | 256/387 |
| `spreadsheet_layout.py` | 89/112 | 23/45 |
| `spreadsheet_limits.py` | 29/30 | 0/0 |
| `spreadsheet_pivot.py` | 265/315 | 153/193 |
| `spreadsheet_rules.py` | 206/250 | 120/155 |
| `spreadsheet_workbook.py` | 118/174 | 65/107 |

## 配布Wasm純処理の独立単体検査

[全計測位置と独立fixture証跡](native-pyodide-unit.json)
同一配布Pyodide WASMをNodeで実行した独立純処理。ブラウザーUI、CPython単体とは合算しません。
fixture 85件・期待例外 422件。

| 検査範囲 | C0 実行/総数 | C1 実行/総数 |
| --- | ---: | ---: |
| 純処理の独立分母 | 5375/5597 | 2978/3170 |
| 全配布の分母 | 5375/14588 | 2978/7561 |
| `editor.py` | 311/312 | 191/195 |
| `native_batch.py` | 229/248 | 127/138 |
| `native_borders.py` | 124/126 | 60/62 |
| `native_data_model.py` | 9/16 | 1/2 |
| `native_format.py` | 90/95 | 58/62 |
| `native_formula.py` | 88/91 | 34/37 |
| `native_grid.py` | 685/731 | 340/387 |
| `native_merges.py` | 181/188 | 98/108 |
| `native_tables.py` | 224/239 | 125/142 |
| `spreadsheet_chart.py` | 270/274 | 172/178 |
| `spreadsheet_data_table.py` | 228/228 | 116/117 |
| `spreadsheet_display.py` | 43/43 | 21/22 |
| `spreadsheet_export.py` | 534/553 | 299/312 |
| `spreadsheet_formula.py` | 569/593 | 284/301 |
| `spreadsheet_functions.py` | 343/349 | 216/220 |
| `spreadsheet_import.py` | 607/630 | 362/387 |
| `spreadsheet_layout.py` | 111/112 | 44/45 |
| `spreadsheet_limits.py` | 30/30 | 0/0 |
| `spreadsheet_pivot.py` | 294/315 | 183/193 |
| `spreadsheet_rules.py` | 238/250 | 146/155 |
| `spreadsheet_workbook.py` | 167/174 | 101/107 |

UI固有とパッケージ別の全実行率・個別分岐の未達は別掲し、純処理の合格に置き換えません。

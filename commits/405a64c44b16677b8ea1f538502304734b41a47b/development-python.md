# 配布Pythonの適用範囲と実測

[規模と責務](development-rules.md#dev-056) ・ [命名と説明](development-rules.md#dev-057) ・ [例外](development-rules.md#dev-058) ・ [通信](development-rules.md#dev-059)

ビルドから得たHTTP・業務処理、推論、認証補助、ブラウザー、構成定義を対象とする。開発ツールと試験専用コードは配布規模の対象外。試験の説明と除外理由は全受入を検査する。
モジュールはASTの最終行、関数は定義行から末尾まで。分岐は条件文・条件式・ループ・例外節・内包・パターンの件数で、内側の関数も含む。
既存の超過箇所は個別に上限を固定し、対象が標準内に収まった後の例外残存も拒否する。読取契約は別に旧版との整合を確認する。

| 配布先 | ファイル | 最終行 | 最大関数行数 | 最大分岐 | 読取契約 |
|---|---|---:|---:|---:|---|
| 業務Lambda | packages/agent/src/candidates.py | 12 | 2 | 1 | 対象外 |
| 業務Lambda | packages/agent/src/embeddings.py | 105 | 33 | 14 | 対象外 |
| 業務Lambda | packages/agent/src/retrieval.py | 128 | 35 | 13 | 対象外 |
| 業務Lambda | packages/agent/src/semantic.py | 18 | 14 | 9 | 対象外 |
| 業務Lambda | packages/backend/src/activity.py | 215 | 41 | 12 | 対象外 |
| 業務Lambda | packages/backend/src/api.py | 85 | 13 | 2 | 対象外 |
| 業務Lambda | packages/backend/src/apis/announcements.py | 49 | 15 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/apis/approvals.py | 99 | 48 | 1 | 対象外 |
| 業務Lambda | packages/backend/src/apis/documents.py | 219 | 82 | 3 | 対象外 |
| 業務Lambda | packages/backend/src/apis/inquiries.py | 84 | 31 | 1 | 対象外 |
| 業務Lambda | packages/backend/src/apis/knowledge.py | 47 | 13 | 4 | 対象外 |
| 業務Lambda | packages/backend/src/apis/organizations.py | 92 | 35 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/apis/profiles.py | 88 | 22 | 3 | 対象外 |
| 業務Lambda | packages/backend/src/apis/publication.py | 67 | 32 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/apis/regulations.py | 55 | 20 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/apis/reports.py | 60 | 13 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/approval_graph.py | 177 | 44 | 18 | 固定 |
| 業務Lambda | packages/backend/src/authentication.py | 106 | 51 | 5 | 対象外 |
| 業務Lambda | packages/backend/src/browser_session.py | 92 | 47 | 9 | 対象外 |
| 業務Lambda | packages/backend/src/catalog.py | 274 | 94 | 41 | 対象外 |
| 業務Lambda | packages/backend/src/core/citations.py | 67 | 24 | 9 | 対象外 |
| 業務Lambda | packages/backend/src/cover_image.py | 111 | 54 | 10 | 対象外 |
| 業務Lambda | packages/backend/src/directory.py | 193 | 54 | 17 | 対象外 |
| 業務Lambda | packages/backend/src/errors.py | 16 | 3 | 1 | 固定 |
| 業務Lambda | packages/backend/src/event_log.py | 133 | 21 | 3 | 対象外 |
| 業務Lambda | packages/backend/src/governance.py | 609 | 62 | 18 | 対象外 |
| 業務Lambda | packages/backend/src/insights.py | 199 | 49 | 16 | 対象外 |
| 業務Lambda | packages/backend/src/messages.py | 72 | 24 | 14 | 対象外 |
| 業務Lambda | packages/backend/src/native_activation.py | 184 | 77 | 9 | 固定 |
| 業務Lambda | packages/backend/src/native_evidence.py | 241 | 65 | 19 | 固定 |
| 業務Lambda | packages/backend/src/native_review.py | 250 | 96 | 25 | 固定 |
| 業務Lambda | packages/backend/src/office.py | 476 | 59 | 18 | 対象外 |
| 業務Lambda | packages/backend/src/office_letters.py | 87 | 23 | 2 | 対象外 |
| 業務Lambda | packages/backend/src/office_versions.py | 246 | 26 | 4 | 対象外 |
| 業務Lambda | packages/backend/src/operations.py | 217 | 51 | 19 | 対象外 |
| 業務Lambda | packages/backend/src/organization_changes.py | 218 | 136 | 40 | 対象外 |
| 業務Lambda | packages/backend/src/outbox.py | 44 | 19 | 4 | 対象外 |
| 業務Lambda | packages/backend/src/publication_review_data.py | 50 | 32 | 6 | 対象外 |
| 業務Lambda | packages/backend/src/responses/common.py | 15 | 0 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/responses/documents.py | 246 | 0 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/responses/governance.py | 196 | 4 | 1 | 対象外 |
| 業務Lambda | packages/backend/src/responses/knowledge.py | 60 | 0 | 0 | 対象外 |
| 業務Lambda | packages/backend/src/responses/permissions.py | 72 | 7 | 4 | 対象外 |
| 業務Lambda | packages/backend/src/responses/security.py | 50 | 44 | 8 | 対象外 |
| 業務Lambda | packages/backend/src/reviews.py | 85 | 44 | 3 | 対象外 |
| 業務Lambda | packages/backend/src/schemas.py | 297 | 9 | 4 | 固定 |
| 業務Lambda | packages/backend/src/spreadsheet.py | 1125 | 141 | 54 | 固定 |
| 業務Lambda | packages/backend/src/verification_cleanup.py | 224 | 118 | 37 | 対象外 |
| 業務Lambda | packages/backend/src/wiki.py | 846 | 97 | 26 | 対象外 |
| 業務Lambda | packages/backend/src/worker.py | 81 | 30 | 5 | 対象外 |
| 業務Lambda | packages/database/src/objects.py | 39 | 9 | 1 | 対象外 |
| 業務Lambda | packages/database/src/store.py | 584 | 34 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/actions/attachment_download.py | 37 | 12 | 2 | 対象外 |
| 画面 | packages/frontend/src/web_app/actions/markdown_import.py | 182 | 29 | 10 | 対象外 |
| 画面 | packages/frontend/src/web_app/actions/reader_ai.py | 270 | 69 | 19 | 対象外 |
| 画面 | packages/frontend/src/web_app/apis/session.py | 159 | 41 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/app.py | 914 | 90 | 29 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/approval_ui.py | 414 | 189 | 42 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/controls.py | 132 | 16 | 7 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_charts.py | 181 | 87 | 34 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_controls.py | 177 | 130 | 1 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_grid.py | 137 | 35 | 9 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_mail.py | 153 | 19 | 5 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_paper.py | 77 | 54 | 22 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_reader.py | 293 | 29 | 10 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_text.py | 298 | 35 | 19 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/office_view.py | 344 | 55 | 15 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/publication_review.py | 93 | 33 | 8 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/shell.py | 307 | 51 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/components/ui.py | 1073 | 315 | 95 | 対象外 |
| 画面 | packages/frontend/src/web_app/editor.py | 478 | 42 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_batch.py | 349 | 41 | 17 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_borders.py | 193 | 35 | 9 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_chart_ui.py | 609 | 87 | 13 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_data_model.py | 28 | 0 | 0 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_data_ui.py | 403 | 101 | 7 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_export_ui.py | 591 | 105 | 26 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_format.py | 176 | 36 | 13 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_formula.py | 143 | 34 | 7 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_grid.py | 1014 | 92 | 37 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_grid_ui.py | 2102 | 464 | 28 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_import_ui.py | 335 | 77 | 12 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_inline_ui.py | 428 | 163 | 40 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_merges.py | 291 | 42 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_pivot_ui.py | 541 | 90 | 15 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_rule_ui.py | 445 | 85 | 13 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_state.py | 72 | 10 | 3 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_table_ui.py | 560 | 269 | 34 | 対象外 |
| 画面 | packages/frontend/src/web_app/native_tables.py | 353 | 44 | 22 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/governance_ui.py | 216 | 40 | 7 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/intake_ui.py | 239 | 122 | 24 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/manual.py | 186 | 43 | 10 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/office_ui.py | 731 | 78 | 29 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/reader.py | 275 | 58 | 5 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/review_ui.py | 212 | 70 | 14 | 対象外 |
| 画面 | packages/frontend/src/web_app/pages/workspace.py | 1566 | 191 | 46 | 対象外 |
| 画面 | packages/frontend/src/web_app/rich_editor.py | 612 | 53 | 11 | 対象外 |
| 画面 | packages/frontend/src/web_app/routing/navigation.py | 168 | 25 | 8 | 対象外 |
| 画面 | packages/frontend/src/web_app/runtime/articles.py | 85 | 16 | 7 | 対象外 |
| 画面 | packages/frontend/src/web_app/runtime/dashboard_inputs.py | 24 | 14 | 5 | 対象外 |
| 画面 | packages/frontend/src/web_app/runtime/guide.py | 842 | 0 | 0 | 対象外 |
| 画面 | packages/frontend/src/web_app/runtime/organization_inputs.py | 18 | 7 | 2 | 対象外 |
| 画面 | packages/frontend/src/web_app/runtime/reader_state.py | 70 | 13 | 4 | 対象外 |
| 構成 | packages/infra/app.py | 537 | 314 | 25 | 対象外 |
| 構成 | packages/infra/approval_graph_floor.py | 313 | 85 | 20 | 対象外 |
| 独立推論 | packages/model/encoder/handler.py | 43 | 13 | 6 | 対象外 |
| 業務Lambda | packages/model/src/decision.py | 22 | 7 | 5 | 対象外 |
| 業務Lambda | packages/model/src/office_analysis.py | 226 | 43 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_arrays.py | 122 | 51 | 20 | 対象外 |
| 業務Lambda | packages/model/src/office_bibliography.py | 269 | 42 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_book.py | 675 | 106 | 26 | 対象外 |
| 業務Lambda | packages/model/src/office_catalog.py | 435 | 18 | 4 | 対象外 |
| 業務Lambda | packages/model/src/office_changes.py | 87 | 33 | 13 | 対象外 |
| 業務Lambda | packages/model/src/office_chart.py | 510 | 56 | 16 | 対象外 |
| 業務Lambda | packages/model/src/office_chartx.py | 224 | 47 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_clipboard.py | 235 | 34 | 19 | 対象外 |
| 業務Lambda | packages/model/src/office_comparison.py | 160 | 65 | 18 | 対象外 |
| 業務Lambda | packages/model/src/office_compatibility.py | 108 | 43 | 16 | 対象外 |
| 業務Lambda | packages/model/src/office_create.py | 257 | 33 | 12 | 対象外 |
| 業務Lambda | packages/model/src/office_document.py | 440 | 101 | 33 | 対象外 |
| 業務Lambda | packages/model/src/office_drawing.py | 265 | 26 | 9 | 対象外 |
| 業務Lambda | packages/model/src/office_elements.py | 92 | 14 | 3 | 対象外 |
| 業務Lambda | packages/model/src/office_embedded.py | 120 | 45 | 16 | 対象外 |
| 業務Lambda | packages/model/src/office_equation.py | 216 | 54 | 16 | 対象外 |
| 業務Lambda | packages/model/src/office_external.py | 157 | 47 | 23 | 対象外 |
| 業務Lambda | packages/model/src/office_field_update.py | 163 | 45 | 13 | 対象外 |
| 業務Lambda | packages/model/src/office_fields.py | 16 | 5 | 1 | 対象外 |
| 業務Lambda | packages/model/src/office_filter.py | 215 | 42 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_footnotes.py | 286 | 67 | 25 | 対象外 |
| 業務Lambda | packages/model/src/office_form.py | 418 | 56 | 17 | 対象外 |
| 業務Lambda | packages/model/src/office_formula.py | 705 | 61 | 23 | 対象外 |
| 業務Lambda | packages/model/src/office_functions.py | 544 | 62 | 31 | 対象外 |
| 業務Lambda | packages/model/src/office_index.py | 148 | 43 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_japanese.py | 269 | 43 | 13 | 対象外 |
| 業務Lambda | packages/model/src/office_local.py | 200 | 52 | 20 | 対象外 |
| 業務Lambda | packages/model/src/office_lookup.py | 149 | 30 | 10 | 対象外 |
| 業務Lambda | packages/model/src/office_markdown.py | 181 | 40 | 18 | 対象外 |
| 業務Lambda | packages/model/src/office_math_picture.py | 79 | 72 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_media.py | 410 | 34 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_merge.py | 297 | 58 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_notes.py | 356 | 52 | 22 | 対象外 |
| 業務Lambda | packages/model/src/office_opc.py | 65 | 5 | 1 | 対象外 |
| 業務Lambda | packages/model/src/office_outline.py | 335 | 48 | 17 | 対象外 |
| 業務Lambda | packages/model/src/office_package.py | 789 | 100 | 25 | 対象外 |
| 業務Lambda | packages/model/src/office_paper.py | 364 | 59 | 24 | 対象外 |
| 業務Lambda | packages/model/src/office_paste.py | 89 | 30 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_pdf.py | 146 | 60 | 23 | 対象外 |
| 業務Lambda | packages/model/src/office_pdf_page.py | 229 | 32 | 9 | 対象外 |
| 業務Lambda | packages/model/src/office_pivot.py | 497 | 93 | 30 | 対象外 |
| 業務Lambda | packages/model/src/office_pivot_fields.py | 317 | 49 | 22 | 対象外 |
| 業務Lambda | packages/model/src/office_print.py | 371 | 53 | 25 | 対象外 |
| 業務Lambda | packages/model/src/office_proof.py | 179 | 28 | 8 | 対象外 |
| 業務Lambda | packages/model/src/office_protection.py | 150 | 29 | 10 | 対象外 |
| 業務Lambda | packages/model/src/office_raster.py | 139 | 31 | 6 | 対象外 |
| 業務Lambda | packages/model/src/office_recipients.py | 212 | 35 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_references.py | 302 | 46 | 18 | 対象外 |
| 業務Lambda | packages/model/src/office_review.py | 254 | 66 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_rules.py | 372 | 43 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_search.py | 288 | 76 | 21 | 対象外 |
| 業務Lambda | packages/model/src/office_sections.py | 357 | 78 | 26 | 対象外 |
| 業務Lambda | packages/model/src/office_sensitivity.py | 74 | 20 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_shapes.py | 212 | 48 | 12 | 対象外 |
| 業務Lambda | packages/model/src/office_sheet.py | 234 | 59 | 25 | 対象外 |
| 業務Lambda | packages/model/src/office_slicer.py | 259 | 51 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_sources.py | 81 | 22 | 4 | 対象外 |
| 業務Lambda | packages/model/src/office_styles.py | 325 | 39 | 12 | 対象外 |
| 業務Lambda | packages/model/src/office_table_paper.py | 275 | 96 | 25 | 対象外 |
| 業務Lambda | packages/model/src/office_table_style.py | 129 | 41 | 13 | 対象外 |
| 業務Lambda | packages/model/src/office_table_text.py | 216 | 86 | 19 | 対象外 |
| 業務Lambda | packages/model/src/office_tables.py | 406 | 45 | 19 | 対象外 |
| 業務Lambda | packages/model/src/office_template.py | 219 | 38 | 19 | 対象外 |
| 業務Lambda | packages/model/src/office_tracking.py | 231 | 26 | 11 | 対象外 |
| 業務Lambda | packages/model/src/office_typography.py | 356 | 47 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_word.py | 308 | 46 | 15 | 対象外 |
| 業務Lambda | packages/model/src/office_word_catalog.py | 618 | 33 | 2 | 対象外 |
| 業務Lambda | packages/model/src/office_word_chart.py | 167 | 43 | 7 | 対象外 |
| 業務Lambda | packages/model/src/office_word_paste.py | 136 | 51 | 19 | 対象外 |
| 業務Lambda | packages/model/src/office_word_table.py | 454 | 41 | 14 | 対象外 |
| 業務Lambda | packages/model/src/office_workspace.py | 467 | 125 | 59 | 対象外 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_chart.py | 460 | 251 | 50 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_data_table.py | 326 | 47 | 17 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_display.py | 59 | 40 | 15 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_export.py | 791 | 161 | 46 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_formula.py | 796 | 85 | 37 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_functions.py | 533 | 79 | 30 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_import.py | 902 | 172 | 53 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_layout.py | 169 | 25 | 11 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_limits.py | 60 | 25 | 0 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_pivot.py | 477 | 92 | 29 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_rules.py | 350 | 49 | 25 | 固定 |
| 業務Lambda、画面 | packages/model/src/spreadsheet_workbook.py | 250 | 33 | 10 | 固定 |
| 認証補助 | packages/tools/ci/cognito/index.py | 32 | 23 | 4 | 対象外 |

## 個別の上限

- packages/backend/src/spreadsheet.py 　module 1125　表計算の集約と正規化は配備済みの読取契約に固定されている。
- packages/model/src/spreadsheet_import.py 　module 902　取込形式の検証・変換境界が旧版読取契約に含まれる。
- packages/frontend/src/web_app/pages/workspace.py 　module 1566　編集・添付・下書きで画面状態を共有する。配置変更は実ブラウザーと同時に行う。
- packages/frontend/src/web_app/app.py 　module 914　ログイン復帰と画面の起動順序を保つ。役割ごとに画面を分割するまでの範囲。
- packages/frontend/src/web_app/native_grid.py 　module 1014　セル範囲の編集と元に戻す操作で同じ境界・選択規則を使う。
- packages/frontend/src/web_app/native_grid_ui.py 　module 2102　セルのキーボード操作とフォーカス制御が同じ状態を参照する。
- packages/frontend/src/web_app/native_grid_ui.py controls　function 464　表固有の操作群を所有する。イベント登録を分ける際に実操作と復帰先を照合する。
- packages/frontend/src/web_app/components/ui.py 　module 1073　画面遷移と通信結果の反映順を維持し、遷移を分離するまでに限る。
- packages/frontend/src/web_app/components/ui.py visit　branch 95　画面ごとの読込・失効時の復帰を担う。独立した入口に分けるまで増加を認めない。

## 旧版に固定した数式の診断継続

- packages/model/src/spreadsheet_formula.py L601　FormulaProblem　式の診断はセルごとに収集済みで、次のセルの診断を続ける。
- packages/model/src/spreadsheet_pivot.py L354　formula.FormulaProblem　同一シートの参照探索で式の構文診断を再発行しない。
- packages/model/src/spreadsheet_pivot.py L375　formula.FormulaProblem　他シートからの参照探索も元の式の診断を保持する。

# 画面入力の観測結果

配備元候補 `405a64c44b16677b8ea1f538502304734b41a47b`、試行 1。

入力宣言と試験の対応は静的に照合し、受入条件は全ケースの合格、ブラウザーは成功した工程でのNode実行範囲を確認します。
個々の表明の真偽や実機・本番での操作を実行範囲からは判定しません。外部の認証画面は対象外です。

[宣言・根拠・ソースの照合結果](input-observations.json)

| 画面 | 宣言数 | 通常の観測点 | 表計算の観測点 | 受入条件 | 追加の確認事項 |
| --- | ---: | ---: | ---: | --- | --- |
| 操作ガイドの条件別記事 | 1 | 2 | 0 | — | — |
| タスク・問い合わせ | 1 | 8 | 0 | — | — |
| 閲覧状況・監査 | 1 | 3 | 0 | — | — |
| 所属組織の監査検索・同一検索の出力 | 1 | 3 | 0 | — | — |
| 所属組織の監査期間 | 1 | 2 | 0 | — | — |
| 周知 | 2 | 4 | 0 | — | — |
| 文書一覧検索 | 2 | 6 | 0 | — | — |
| 公開文書への質問 | 1 | 3 | 0 | — | — |
| 閲覧承認 | 1 | 2 | 0 | — | — |
| 属性の定義 | 3 | 8 | 0 | — | — |
| 全体承認経路 | 2 | 6 | 0 | — | — |
| Markdown取り込み | 2 | 8 | 0 | [QA-134](items/tests-architecture-test_portal-py--test_document_create_recovery_contract-812d172c11.md) | — |
| 文書内の質問 | 2 | 6 | 0 | — | — |
| 規程判定 | 3 | 9 | 0 | — | — |
| 規程の提案 | 3 | 8 | 0 | — | — |
| 過去判定の再生 | 1 | 7 | 0 | — | — |
| リッチエディター | 2 | 9 | 0 | — | — |
| ヘッダー検索 | 1 | 2 | 0 | — | — |
| 表示モード | 1 | 1 | 0 | — | — |
| 共通入力部品 | 3 | 3 | 0 | — | — |
| 承認経路選択部品 | 2 | 6 | 0 | — | — |
| 閲覧承認省略の選択 | 1 | 5 | 0 | — | — |
| カバー・添付 | 3 | 6 | 0 | [QA-232](items/tests-test_native_capacity-py--test_personal_draft_response_consistency-212d8e4ed9.md) [UI-087](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md) | — |
| 閲覧範囲・文書公開設定 | 4 | 8 | 0 | — | — |
| 公開承認の差戻し | 1 | 9 | 0 | — | — |
| 直接編集・個人下書き | 4 | 11 | 0 | [QA-232](items/tests-test_native_capacity-py--test_personal_draft_response_consistency-212d8e4ed9.md) [UI-087](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md) | — |
| 文書作成 | 1 | 14 | 0 | — | — |
| 組織管理変更 | 3 | 6 | 0 | [ACCESS-027](items/tests-test_governance-py--test_move_and_remove_group-f0da98076b.md) [ACCESS-028](items/tests-test_governance-py--test_admin_role_change-f5796e4993.md) | — |
| 本人プロフィール | 2 | 8 | 0 | — | — |
| 利用者招待 | 3 | 6 | 0 | [ACCESS-025](items/tests-test_governance-py--test_directory_invitation-4194404dd0.md) | — |
| 組織作成・変更 | 5 | 11 | 0 | — | — |
| 属性値の辞書 | 1 | 7 | 0 | — | — |
| 文書承認経路の試行 | 1 | 5 | 0 | [ACCESS-044](items/tests-test_approval_preview-py--test_approval_preview-647f759ad6.md) | — |
| 全体・組織・文書の並列承認経路 | 4 | 25 | 0 | [ACCESS-045](items/tests-test_approval_graph-py--test_parallel_access_graph-a--deb420cedd.md) [ACCESS-048](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-a--0f4335acc3.md) [UI-090](items/tests-architecture-test_input_inventory-py--test_input_inventory_matches_declarations-a6b55c3862.md) | — |
| 承認実行段階の選択 | 1 | 3 | 0 | [ACCESS-045](items/tests-test_approval_graph-py--test_parallel_access_graph-a--deb420cedd.md) | — |
| 本文へのネイティブ表計算挿入・変換 | 8 | 0 | 14 | [PUB-187](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_revision_roundtrip-22e24eb79f.md) [QA-232](items/tests-test_native_capacity-py--test_personal_draft_response_consistency-212d8e4ed9.md) [QA-298](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md) [UI-087](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md) [UI-189](items/tests-test_native_table_editor-py--test_native_table_conversion_guards-3c555f6a30.md) | — |
| 表計算セル・行列・固定範囲編集 | 5 | 0 | 18 | [QA-330](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md) [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-191](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md) | 5,000非空セルの保存は500KB契約を満たせないため合格と扱わない。 / 実OSのIMEは未確認。 |
| 本文内の表計算セル編集 | 2 | 0 | 7 | [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) | 実OSのIMEは未確認。 |
| 表計算の罫線・ガイド・描画モード | 6 | 0 | 4 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-195](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md) [UI-196](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md) | 全固定選択の組合せは未確認。 |
| 表計算の結合・解除 | 2 | 0 | 7 | [UI-197](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md) | — |
| 表計算の文字・表示書式 | 2 | 0 | 5 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-198](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md) | 全固定書式の組合せは未確認。 |
| 表計算のコピー・貼付・消去・連続入力 | 6 | 0 | 13 | [QA-137](items/tests-test_native_grid-py--test_native_grid_paste_limits-52c990b185.md) [QA-316](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-199](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md) | 合法な追加件数の幾何学最大値と全型の組合せ、実OSのクリップボード/IMEは未確認。 |
| 表計算の検索・置換 | 5 | 0 | 8 | [QA-316](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-200](items/tests-test_native_grid-py--test_native_batch_search_replace_clear_history-b6b861347f.md) | 確定セルちょうど8,000/8,001は純モデルで確認、実UIのその確定境界・最大検索結果・全組合せは未確認。 |
| 表計算の明示数式入力・参照 | 1 | 0 | 5 | [QA-316](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) [UI-202](items/tests-test_spreadsheet_formula-py--test_formula_dependencies_and_reference_operations-4b6dce2d4e.md) [UI-203](items/tests-test_spreadsheet_formula-py--test_formula_resource_and_boundary_limits-7e5a0e98dc.md) [UI-204](items/tests-test_native_spreadsheets-py--test_native_managed_formula_authoritative_http-735ab3c659.md) | 実OSのIME・全計算資源上限の実UI入力は未確認。 |
| 表計算の関数検索・入力例の挿入 | 2 | 0 | 7 | [UI-209](items/tests-test_native_spreadsheets-py--test_native_clock_formula_revision_snapshot_http-44870b55b1.md) [UI-210](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md) | 実OSのIMEは未確認。 |
| 名前付き表の作成・選択 | 4 | 0 | 12 | [QA-184](items/tests-test_spreadsheet_data_table-py--test_native_named_table_name_contract-b848fe9786.md) [UI-215](items/tests-test_spreadsheet_data_table-py--test_named_table_model_rejects_invalid_layout_and_types-d79d9fdab7.md) [UI-230](items/tests-test_native_spreadsheets-py--test_native_review_same_amount_approval_rejection_and_archive-d88d922121.md) | 全閲覧端末は未確認。 |
| 表の複数キー並べ替え | 3 | 0 | 4 | [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-211](items/tests-test_spreadsheet_data_table-py--test_named_table_sort_filters_and_subtotal-d1a7fd9e39.md) [UI-213](items/tests-test_spreadsheet_data_table-py--test_reader_named_view_is_temporary_and_typed-8b742b5d18.md) | 3キー全組合せと全型の実UI個別試験は未確認。 |
| 表の条件フィルター | 6 | 0 | 5 | [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-212](items/tests-test_spreadsheet_data_table-py--test_named_table_append_and_atomic_guards-de0cfb8045.md) [UI-214](items/tests-test_native_spreadsheets-py--test_native_named_data_table_http-cf37a3cb74.md) [UI-215](items/tests-test_spreadsheet_data_table-py--test_named_table_model_rejects_invalid_layout_and_types-d79d9fdab7.md) | 全モード・境界値の実UI個別試験は未確認。 |
| ピボットの既存定義・集計元・出力位置 | 4 | 0 | 4 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [UI-218](items/tests-test_spreadsheet_pivot-py--test_pivot_collision_refusal_and_immutable_cells-811338350f.md) [UI-221](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md) | 全範囲・最大出力・全異常の実UI個別試験は未確認。 |
| ピボットの行列軸と展開階層 | 4 | 0 | 3 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-216](items/tests-test_spreadsheet_pivot-py--test_pivot_typed_hierarchy_totals_and_ratios-b122af8264.md) [UI-219](items/tests-test_spreadsheet_pivot-py--test_pivot_validation_resource_and_reference_boundaries-5d874d4517.md) | 全3階層と方向・グループの組合せは未確認。 |
| ピボットの集計値・集計方法・比率 | 3 | 0 | 5 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-216](items/tests-test_spreadsheet_pivot-py--test_pivot_typed_hierarchy_totals_and_ratios-b122af8264.md) [UI-221](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md) | 全最大6値・組合せは未確認。 |
| ピボットの抽出範囲と条件 | 4 | 0 | 3 | [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-217](items/tests-test_spreadsheet_pivot-py--test_pivot_visible_scope_updates_and_zero_rows-8322e34052.md) [UI-219](items/tests-test_spreadsheet_pivot-py--test_pivot_validation_resource_and_reference_boundaries-5d874d4517.md) [UI-221](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md) | 集計内全条件モード・最大3条件の実UI個別試験は未確認。 |
| グラフの元表・シート・参照範囲 | 10 | 0 | 5 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [UI-222](items/tests-test_spreadsheet_chart-py--test_chart_pivot_filter_updates_exact_series_and_drawn_points-5c0f081c7f.md) [UI-226](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md) | 全元選択・縦横向きと最大1000点を個別の実UIで追試は未確認。 |
| グラフの系列・系列表示 | 5 | 0 | 3 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-223](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md) [UI-225](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md) [UI-226](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md) | 各固定表示の全組合せと6系列最大は未確認。 |
| グラフ種別・タイトル・説明・軸の表示 | 7 | 0 | 6 | [QA-298](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md) [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-223](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md) [UI-225](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md) | 全グラフ種類とチェック表示の組合せは未確認。 |
| グラフ軸範囲・寸法 | 3 | 0 | 5 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-225](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md) [UI-226](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md) [UI-227](items/tests-test_spreadsheet_chart-py--test_chart_sparse_axis_and_invalid_pivot_output-acb722c82d.md) | 非有限その他の組合せは未確認。 |
| 規則・保護の対象範囲と既存選択 | 5 | 0 | 3 | [UI-239](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md) [UI-240](items/tests-test_native_rules-py--test_native_rules_http_reject_warn_and_explicit_unlock-22f90d53c7.md) [UI-242](items/tests-test_native_rules-py--test_native_rule_scope_comparison_and_transition_boundaries-4d9ce82dcd.md) | 全最大値・各端末の個別実UI試験、実OS IMEは未確認。 |
| 入力規則・型・選択肢・上下限 | 8 | 0 | 9 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [QA-336](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) [UI-238](items/tests-test_native_rules-py--test_native_validation_boundaries_and_atomicity-e93ccbeb92.md) [UI-241](items/tests-test_native_rules-py--test_native_rule_invalid_combinations_and_formula_fail_closed-fbe22a15cd.md) | 全選択肢型・実OS IMEは未確認。 / 実OS IMEは未確認。 |
| 条件書式の条件・比較値・表示 | 9 | 0 | 7 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-239](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md) [UI-241](items/tests-test_native_rules-py--test_native_rule_invalid_combinations_and_formula_fail_closed-fbe22a15cd.md) | 全比較型・全組合せは未確認。 |
| 表計算のシート追加・改名・複製 | 3 | 0 | 20 | [QA-330](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md) [UI-244](items/tests-test_native_sheets-py--test_native_sheet_layout_stable_selection-4b1e2abb15.md) [UI-248](items/tests-test_native_sheets-py--test_native_sheet_http_version_and_refusal-3f9980ec90.md) | 合法最大行列・シート10/11の最大個数・各境界の全実機・実OS IMEは未確認。 |
| 同一表の別シート参照式の入力 | 3 | 0 | 4 | [QA-316](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) [UI-245](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_references-81ac48c3f3.md) [UI-246](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_cycles_and_old_format-9da1b0021b.md) | 全式上限組合せ・実OS IMEは未確認。 |
| 別シート集計元の指定 | 2 | 0 | 6 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [UI-247](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart_and_hidden_evidence-f263eff0c7.md) | 全範囲・権限組合せの実機、実OSのIMEは未確認。 |
| Excel・CSVの取込元と新規表名 | 3 | 0 | 6 | [QA-298](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md) [QA-316](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) [UI-255](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_security_bounds_and_no_unknown_cache-560d73505e.md) | 実端末のファイルピッカー・各OS差・全境界の実UIは未確認。 |
| Excelの対象シート・セル範囲 | 2 | 0 | 3 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [UI-254](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_xlsx_styles_formula_and_loss-1f1559208b.md) [UI-255](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_security_bounds_and_no_unknown_cache-560d73505e.md) | 全型・範囲最大値の個別実UI、実OS IMEは未確認。 |
| CSVの文字コード・区切り・見出し・各列の型 | 4 | 0 | 7 | [UI-253](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_csv_encodings_typed_literals-a90c71ebde.md) | 全組合せ・最大値の実UI、実ファイルピッカー・OS差は未確認。 |
| 読者の公開版・表・シート・範囲・出力列 | 4 | 0 | 8 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-259](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md) | 全選択組合せと実OS保存先は未確認。 |
| ExcelとCSV・ピボット・グラフ出力条件 | 4 | 0 | 5 | [UI-260](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_excel_roundtrip_csv_injection-4ba6e9a20f.md) [UI-261](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_pivot_chart_scope_and_image-ef540ce4e7.md) | 全書式・可能式組合せの実機確認、実OSダウンロードは未確認。 |
| 印刷・PDFページ条件 | 5 | 0 | 9 | [QA-358](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) [UI-262](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md) | 実物理プリンタ・OS印刷ダイアログ・全用紙組合せは未確認。 |
| 出力変換・除外の同意 | 1 | 0 | 8 | [QA-306](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) | 各条件変更の組合せ・実端末は未確認。 |
| 編集・承認のExcel ブック・Word 文書 | 29 | 5 | 0 | — | OSごとの日本語IMEとOffice固有の貼り付け形式 |

# 文書内の表計算（#186）

子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。
画像は合成データを使った隔離環境で撮影しました。タッチ操作はChromiumで再現しています。本番は配備後に同じコミットの本番E2EとG6で確認します。
隔離画面の登録 65/65条件、381画面。条件単位の意味的な全実証を示すものではありません。
画像のない条件や未撮影の組合せは不足として表示し、通常ガイドの合格数に含めません。
検証元：a9adc5b16eff2f78e887af492a141dac7e17e40d／実行ID：52336272337。隔離工程の記録と画像のバイトを照合。

## 基本機能と公開・品質

| Issue | 条件 | 受入テストの期待値 | 操作・画像 | 検査と実測結果 |
| --- | --- | --- | --- | --- |
| [#187](https://github.com/tsuji-tomonori/fumitsugi/issues/187) | AC-01 | 表なしの文書を保ちつつ二つの同名表と本文を同一版として保存し、承認前後で読者へ正しい版を返す。 | [PUB-187](#pub-187) | [PUB-187 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_revision_roundtrip-22e24eb79f.md)、[UI-210 合格](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md)、[QA-186 合格](items/tests-architecture-test_expanded_unit88-py--test_spreadsheet_storage_contract_unit-151651ee68.md) |
| [#187](https://github.com/tsuji-tomonori/fumitsugi/issues/187) | AC-02 | 本文・表のオブジェクト保存または版・文書の確定途中に停止しても、旧版を保持し再送で版を増やさない。 | [PUB-189](#pub-189)、[PUB-187](#pub-187) | [PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-doc--020e625b86.md)、[PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-object--6dce801ba5.md)、[PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-rev--6c259f596e.md)、[PUB-187 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_revision_roundtrip-22e24eb79f.md)、[QA-212 合格](items/tests-test_storage-py--test_native_storage_replay_boundaries-f9891d2f8a.md) |
| [#187](https://github.com/tsuji-tomonori/fumitsugi/issues/187) | AC-03 | 不明な形式、重複したID、別文書、セルと範囲・集計の不正参照は公開・保存の前に拒否する。 | [PUB-188](#pub-188)、[PUB-190](#pub-190) | [PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-chart-two-sources--cf7dc7e483.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-analytic--5338323aad.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-cell--33cbcc2472.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-column--5019c040c5.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-placement--cc12b975d8.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-row--7b6b90c63e.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-sheet--d84e2f2689.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-table--24c5ff9a8b.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-foreign-id--0e03975cd8.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-cell--590b475657.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-chart--5d25266be7.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-date--c991d5d3bd.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-formula--e920b7d702.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-number--871f3981d9.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-pivot--734c385796.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-range--ffc9b26721.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-type--3191eabea9.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-overlap--c46e95658e.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-value--cc2f28afe4.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-workbook--d9970265fc.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-reverse-range--c82ee94a10.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-section--d0265f7c3f.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-unknown-placement--314bc1378c.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-bool--588966f1e9.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-float--54d2551098.md)、[PUB-188 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version--137a54ea34.md)、[PUB-190 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_draft_and_recovery-e419092965.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-8466c641ec.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-b414e388b6.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-7ced1a5939.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-340b057e3d.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-0584eb04cb.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-45862f2e0f.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-7224d9ea36.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-c0496c2448.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-091b5dc10c.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-4a08d0969b.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-aeb36dd627.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-c2799bf2b2.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-6ffedf83c5.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-0cbb406163.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-514d936b5f.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-16b3c56d6f.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-pendi-efacd515b5.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-pendi-79605c7eb2.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-publi-75ceab622a.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-publi-26fffda3e6.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--f379bbdb40.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--d6cd2d60f1.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--9c644fe7f1.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--39d67a6ce9.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pe-aa2c2d5be5.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pe-d17de84435.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pu-2d981acbcf.md)、[QA-328 合格](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pu-a5ec013b89.md)、[QA-340 合格](items/tests-test_native_spreadsheets-py--test_native_incomplete_revision_read_boundary-missing-heading--1f8eb30918.md)、[QA-340 合格](items/tests-test_native_spreadsheets-py--test_native_incomplete_revision_read_boundary-missing-sections--bb53051937.md) |
| [#187](https://github.com/tsuji-tomonori/fumitsugi/issues/187) | AC-04 | 本人の表付き下書きを世代で保護し、旧クライアント・無効化時・破損時の空表上書きを防ぐ。 | [PUB-190](#pub-190)、[UI-272](#ui-272) | [PUB-190 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_draft_and_recovery-e419092965.md)、[QA-216 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-personal--01b3113702.md)、[QA-216 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-publication--7b113a9130.md)、[UI-272 合格](items/tests-test_native_capacity-py--test_native_capacity_idempotent_personal_retry-e41d70bed0.md) |
| [#188](https://github.com/tsuji-tomonori/fumitsugi/issues/188) | AC-01 | 表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。 | [UI-188](#ui-188)、[UI-187](#ui-187) | [UI-188 合格](items/tests-test_native_table_editor-py--test_native_table_placement_operations-e452043eba.md)、[UI-187 合格](items/tests-test_native_table_editor-py--test_native_table_conversion-d40a2257be.md)、[QA-298 合格](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md) |
| [#188](https://github.com/tsuji-tomonori/fumitsugi/issues/188) | AC-02 | 選択した表だけを変換し、列揃え、文字列001・式に見える文字、強調、空欄とエスケープを保つ。 | [UI-187](#ui-187)、[UI-189](#ui-189) | [UI-187 合格](items/tests-test_native_table_editor-py--test_native_table_conversion-d40a2257be.md)、[UI-189 合格](items/tests-test_native_table_editor-py--test_native_table_conversion_guards-3c555f6a30.md)、[QA-242 合格](items/tests-test_native_table_editor-py--test_native_markdown_emphasis_contract-db8e89e9ec.md)、[QA-252 合格](items/tests-test_native_spreadsheets-py--test_native_markdown_emphasis_http_contract-9524e2864b.md)、[QA-350 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_markdown_line_break_roundtrip-3553b676e1.md) |
| [#188](https://github.com/tsuji-tomonori/fumitsugi/issues/188) | AC-03 | 表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。 | [UI-188](#ui-188) | [UI-188 合格](items/tests-test_native_table_editor-py--test_native_table_placement_operations-e452043eba.md)、[UI-035 合格](items/tests-architecture-test_portal-py--test_editor_table_contract-23f811473b.md)、[QA-352 合格](items/tests-test_native_spreadsheets-py--test_native_managed_table_explicit_removal-personal--f10694e4cd.md)、[QA-352 合格](items/tests-test_native_spreadsheets-py--test_native_managed_table_explicit_removal-publication--e87e7d9232.md)、[QA-409 合格](items/tests-architecture-test_guide_associations_unit-py--test_managed_removal_guide_unit-a27567c2ca.md) |
| [#188](https://github.com/tsuji-tomonori/fumitsugi/issues/188) | AC-04 | 数式は表示値としてMarkdownに書き出し、ネイティブ表のデータは変更しない。 | [UI-190](#ui-190) | [UI-190 合格](items/tests-test_native_table_editor-py--test_native_table_export_preserves_original-d5f8371bc0.md)、[QA-228 合格](items/tests-test_native_table_editor-py--test_native_table_export_display_contract-bf8514a56a.md) |
| [#189](https://github.com/tsuji-tomonori/fumitsugi/issues/189) | AC-01 | 選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。 | [UI-191](#ui-191)、[UI-281](#ui-281) | [UI-191 合格](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)、[UI-281 合格](items/tests-test_native_capacity-py--test_native_capacity_page_selection-ed8122bbd4.md)、[QA-250 合格](items/tests-test_native_grid-py--test_native_grid189_keyboard_axis_acceptance-e80e9fcd53.md) |
| [#189](https://github.com/tsuji-tomonori/fumitsugi/issues/189) | AC-02 | 選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。 | [UI-191](#ui-191)、[UI-278](#ui-278) | [UI-191 合格](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)、[QA-250 合格](items/tests-test_native_grid-py--test_native_grid189_keyboard_axis_acceptance-e80e9fcd53.md)、[UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md) |
| [#189](https://github.com/tsuji-tomonori/fumitsugi/issues/189) | AC-03 | 行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。 | [UI-192](#ui-192)、[UI-193](#ui-193) | [UI-192 合格](items/tests-test_native_grid-py--test_native_grid_axis_and_dimensions-6202614d8f.md)、[UI-193 合格](items/tests-test_native_grid-py--test_native_grid_protects_references_and_format-08901c1bfc.md)、[QA-330 合格](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md) |
| [#189](https://github.com/tsuji-tomonori/fumitsugi/issues/189) | AC-04 | 選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。 | [UI-191](#ui-191)、[UI-281](#ui-281) | [UI-191 合格](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)、[QA-326 合格](items/tests-test_native_grid-py--test_native_grid189_accessibility_scroll_acceptance-a40d38a551.md)、[UI-281 合格](items/tests-test_native_capacity-py--test_native_capacity_page_selection-ed8122bbd4.md) |
| [#190](https://github.com/tsuji-tomonori/fumitsugi/issues/190) | AC-01 | 共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。 | [UI-195](#ui-195) | [UI-195 合格](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md)、[QA-260 合格](items/tests-test_native_grid-py--test_native_border190_complete_edge_acceptance-3c5ed034d5.md) |
| [#190](https://github.com/tsuji-tomonori/fumitsugi/issues/190) | AC-02 | 共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。 | [UI-195](#ui-195) | [UI-195 合格](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md)、[QA-260 合格](items/tests-test_native_grid-py--test_native_border190_complete_edge_acceptance-3c5ed034d5.md)、[QA-358 合格](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) |
| [#190](https://github.com/tsuji-tomonori/fumitsugi/issues/190) | AC-03 | 線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。 | [UI-196](#ui-196)、[UI-195](#ui-195) | [UI-196 合格](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md)、[UI-195 合格](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md)、[QA-260 合格](items/tests-test_native_grid-py--test_native_border190_complete_edge_acceptance-3c5ed034d5.md) |
| [#190](https://github.com/tsuji-tomonori/fumitsugi/issues/190) | AC-04 | 線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。 | [UI-196](#ui-196)、[UI-278](#ui-278)、[UI-262](#ui-262) | [UI-196 合格](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md)、[UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)、[UI-262 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md) |
| [#191](https://github.com/tsuji-tomonori/fumitsugi/issues/191) | AC-01 | 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。 | [UI-197](#ui-197) | [UI-197 合格](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)、[QA-280 合格](items/tests-test_native_grid-py--test_native_merge191_managed_formula-999067bcb9.md) |
| [#191](https://github.com/tsuji-tomonori/fumitsugi/issues/191) | AC-02 | 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。 | [UI-197](#ui-197) | [UI-197 合格](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)、[QA-280 合格](items/tests-test_native_grid-py--test_native_merge191_managed_formula-999067bcb9.md) |
| [#191](https://github.com/tsuji-tomonori/fumitsugi/issues/191) | AC-03 | 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。 | [UI-197](#ui-197)、[UI-196](#ui-196)、[UI-278](#ui-278) | [UI-197 合格](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)、[UI-196 合格](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md)、[UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md) |
| [#191](https://github.com/tsuji-tomonori/fumitsugi/issues/191) | AC-04 | 長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。 | [UI-197](#ui-197)、[UI-199](#ui-199) | [UI-197 合格](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)、[UI-199 合格](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)、[QA-280 合格](items/tests-test_native_grid-py--test_native_merge191_managed_formula-999067bcb9.md) |
| [#192](https://github.com/tsuji-tomonori/fumitsugi/issues/192) | AC-01 | 丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。 | [UI-198](#ui-198) | [UI-198 合格](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)、[QA-358 合格](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) |
| [#192](https://github.com/tsuji-tomonori/fumitsugi/issues/192) | AC-02 | 丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。 | [UI-198](#ui-198) | [UI-198 合格](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)、[UI-210 合格](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md) |
| [#192](https://github.com/tsuji-tomonori/fumitsugi/issues/192) | AC-03 | 丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。 | [UI-198](#ui-198)、[UI-191](#ui-191) | [UI-198 合格](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)、[UI-191 合格](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)、[UI-210 合格](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md) |
| [#192](https://github.com/tsuji-tomonori/fumitsugi/issues/192) | AC-04 | 丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。 | [UI-198](#ui-198)、[UI-199](#ui-199)、[UI-262](#ui-262) | [UI-198 合格](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)、[UI-199 合格](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)、[UI-262 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md) |
| [#193](https://github.com/tsuji-tomonori/fumitsugi/issues/193) | AC-01 | 型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。 | [UI-199](#ui-199) | [UI-199 合格](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)、[QA-137 合格](items/tests-test_native_grid-py--test_native_grid_paste_limits-52c990b185.md) |
| [#193](https://github.com/tsuji-tomonori/fumitsugi/issues/193) | AC-02 | 型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。 | [UI-199](#ui-199) | [UI-199 合格](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)、[QA-316 合格](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) |
| [#193](https://github.com/tsuji-tomonori/fumitsugi/issues/193) | AC-03 | 置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。 | [UI-200](#ui-200) | [UI-200 合格](items/tests-test_native_grid-py--test_native_batch_search_replace_clear_history-b6b861347f.md)、[QA-316 合格](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md) |
| [#193](https://github.com/tsuji-tomonori/fumitsugi/issues/193) | AC-04 | 置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。 | [UI-200](#ui-200)、[UI-199](#ui-199) | [UI-200 合格](items/tests-test_native_grid-py--test_native_batch_search_replace_clear_history-b6b861347f.md)、[UI-199 合格](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)、[QA-137 合格](items/tests-test_native_grid-py--test_native_grid_paste_limits-52c990b185.md) |
| [#194](https://github.com/tsuji-tomonori/fumitsugi/issues/194) | AC-01 | 許可演算・型・独立エラー・構文・資源上限・結合参照の評価を確認する。 | [UI-201](#ui-201) | [UI-201 合格](items/tests-test_spreadsheet_formula-py--test_formula_evaluation_types_errors_resources-5319882d9c.md)、[UI-210 合格](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md) |
| [#194](https://github.com/tsuji-tomonori/fumitsugi/issues/194) | AC-02 | 循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。 | [UI-202](#ui-202) | [UI-202 合格](items/tests-test_spreadsheet_formula-py--test_formula_dependencies_and_reference_operations-4b6dce2d4e.md)、[UI-250 合格](items/tests-test_native_sheets-py--test_native_sheet_relative_cut_and_structural_references-d395142199.md) |
| [#194](https://github.com/tsuji-tomonori/fumitsugi/issues/194) | AC-03 | 循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。 | [UI-202](#ui-202)、[UI-204](#ui-204) | [UI-202 合格](items/tests-test_spreadsheet_formula-py--test_formula_dependencies_and_reference_operations-4b6dce2d4e.md)、[UI-204 合格](items/tests-test_native_spreadsheets-py--test_native_managed_formula_authoritative_http-735ab3c659.md)、[QA-411 合格](items/tests-test_native_capacity-py--test_native_capacity_incremental_edits-96e11f7385.md) |
| [#194](https://github.com/tsuji-tomonori/fumitsugi/issues/194) | AC-04 | 時間・演算・参照・依存・式数の上限で確定停止し、計算前の結果と入力を保持する。 | [UI-203](#ui-203)、[UI-204](#ui-204) | [UI-203 合格](items/tests-test_spreadsheet_formula-py--test_formula_resource_and_boundary_limits-7e5a0e98dc.md)、[UI-204 合格](items/tests-test_native_spreadsheets-py--test_native_managed_formula_authoritative_http-735ab3c659.md)、[UI-268 合格](items/tests-test_native_capacity-py--test_native_capacity_cells_text_and_formula_boundaries-93ad867733.md)、[UI-273 合格](items/tests-test_native_capacity-py--test_native_capacity_real_reference_pivot_chart_limits-be6606b7fc.md) |
| [#195](https://github.com/tsuji-tomonori/fumitsugi/issues/195) | AC-01 | 41件それぞれの正常・境界・異常を独立の期待値で照合する。 | [UI-206](#ui-206)、[UI-207](#ui-207) | [UI-206 合格](items/tests-test_spreadsheet_functions-py--test_function_catalog_complete_normal_boundary_invalid-03a7350795.md)、[UI-207 合格](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md) |
| [#195](https://github.com/tsuji-tomonori/fumitsugi/issues/195) | AC-02 | 41件それぞれの正常・境界・異常を独立の期待値で照合する。 | [UI-206](#ui-206)、[UI-207](#ui-207) | [UI-206 合格](items/tests-test_spreadsheet_functions-py--test_function_catalog_complete_normal_boundary_invalid-03a7350795.md)、[UI-207 合格](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md) |
| [#195](https://github.com/tsuji-tomonori/fumitsugi/issues/195) | AC-03 | 照合方式、行列形状、ワイルドカード、型・小計・計算時点を追加検査する。 | [UI-207](#ui-207)、[UI-208](#ui-208)、[UI-209](#ui-209) | [UI-207 合格](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md)、[UI-208 合格](items/tests-test_spreadsheet_functions-py--test_function_clock_and_cycle_are_fixed_at_revision-3ed915597f.md)、[UI-209 合格](items/tests-test_native_spreadsheets-py--test_native_clock_formula_revision_snapshot_http-44870b55b1.md) |
| [#195](https://github.com/tsuji-tomonori/fumitsugi/issues/195) | AC-04 | 41件それぞれの正常・境界・異常を独立の期待値で照合する。 | [UI-206](#ui-206)、[UI-208](#ui-208) | [UI-206 合格](items/tests-test_spreadsheet_functions-py--test_function_catalog_complete_normal_boundary_invalid-03a7350795.md)、[UI-208 合格](items/tests-test_spreadsheet_functions-py--test_function_clock_and_cycle_are_fixed_at_revision-3ed915597f.md)、[QA-306 合格](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md) |
| [#196](https://github.com/tsuji-tomonori/fumitsugi/issues/196) | AC-01 | 追記時の列式・書式、列名/結合/型/範囲の拒否と履歴を検証する。 | [UI-212](#ui-212)、[UI-214](#ui-214) | [UI-212 合格](items/tests-test_spreadsheet_data_table-py--test_named_table_append_and_atomic_guards-de0cfb8045.md)、[UI-214 合格](items/tests-test_native_spreadsheets-py--test_native_named_data_table_http-cf37a3cb74.md)、[QA-184 合格](items/tests-test_spreadsheet_data_table-py--test_native_named_table_name_contract-b848fe9786.md)、[QA-194 合格](items/tests-test_spreadsheet_data_table-py--test_native_named_table_name_pure_contract-4dc9f7e723.md) |
| [#196](https://github.com/tsuji-tomonori/fumitsugi/issues/196) | AC-02 | 型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。 | [UI-211](#ui-211) | [UI-211 合格](items/tests-test_spreadsheet_data_table-py--test_named_table_sort_filters_and_subtotal-d1a7fd9e39.md)、[QA-336 合格](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) |
| [#196](https://github.com/tsuji-tomonori/fumitsugi/issues/196) | AC-03 | 型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。 | [UI-211](#ui-211)、[UI-207](#ui-207) | [UI-211 合格](items/tests-test_spreadsheet_data_table-py--test_named_table_sort_filters_and_subtotal-d1a7fd9e39.md)、[UI-207 合格](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md)、[QA-336 合格](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md) |
| [#196](https://github.com/tsuji-tomonori/fumitsugi/issues/196) | AC-04 | 読者操作は公開版・時刻・原本を変更せず、型付き条件と定義異常を拒む。 | [UI-213](#ui-213)、[UI-214](#ui-214) | [UI-213 合格](items/tests-test_spreadsheet_data_table-py--test_reader_named_view_is_temporary_and_typed-8b742b5d18.md)、[UI-214 合格](items/tests-test_native_spreadsheets-py--test_native_named_data_table_http-cf37a3cb74.md) |
| [#197](https://github.com/tsuji-tomonori/fumitsugi/issues/197) | AC-01 | 出力位置の衝突や直接編集を拒否し、既存値と集計定義を保持する。 | [UI-218](#ui-218)、[UI-221](#ui-221) | [UI-218 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_collision_refusal_and_immutable_cells-811338350f.md)、[UI-221 合格](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md) |
| [#197](https://github.com/tsuji-tomonori/fumitsugi/issues/197) | AC-02 | ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。 | [UI-216](#ui-216)、[UI-220](#ui-220) | [UI-216 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_typed_hierarchy_totals_and_ratios-b122af8264.md)、[UI-220 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_preserves_deleted_source_and_typed_group_distinctions-983eef9944.md) |
| [#197](https://github.com/tsuji-tomonori/fumitsugi/issues/197) | AC-03 | 表示行だけの集計と該当なし、明細追記後の再集計を確認する。 | [UI-217](#ui-217)、[UI-220](#ui-220) | [UI-217 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_visible_scope_updates_and_zero_rows-8322e34052.md)、[UI-220 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_preserves_deleted_source_and_typed_group_distinctions-983eef9944.md) |
| [#197](https://github.com/tsuji-tomonori/fumitsugi/issues/197) | AC-04 | 表示行だけの集計と該当なし、明細追記後の再集計を確認する。 | [UI-217](#ui-217)、[UI-218](#ui-218)、[UI-221](#ui-221) | [UI-217 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_visible_scope_updates_and_zero_rows-8322e34052.md)、[UI-218 合格](items/tests-test_spreadsheet_pivot-py--test_pivot_collision_refusal_and_immutable_cells-811338350f.md)、[UI-221 合格](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md)、[QA-411 合格](items/tests-test_native_capacity-py--test_native_capacity_incremental_edits-96e11f7385.md) |
| [#198](https://github.com/tsuji-tomonori/fumitsugi/issues/198) | AC-01 | 七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。 | [UI-223](#ui-223)、[UI-224](#ui-224)、[UI-227](#ui-227) | [UI-223 合格](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md)、[UI-224 合格](items/tests-test_spreadsheet_chart-py--test_chart_body_reference_move_duplicate_delete_preserves_table-491ac3ec55.md)、[UI-227 合格](items/tests-test_spreadsheet_chart-py--test_chart_sparse_axis_and_invalid_pivot_output-acb722c82d.md) |
| [#198](https://github.com/tsuji-tomonori/fumitsugi/issues/198) | AC-02 | 色・軸・サイズ・参照・系列数・データなしを検証し、誤った値を図形として表示しない。 | [UI-225](#ui-225)、[UI-226](#ui-226) | [UI-225 合格](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md)、[UI-226 合格](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md)、[QA-358 合格](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md) |
| [#198](https://github.com/tsuji-tomonori/fumitsugi/issues/198) | AC-03 | 部署別の棒は3,500円・3,000円から4,000円・3,000円に更新される。部署名をそのまま表示し、保存済みの系列も開ける。 | [UI-222](#ui-222)、[UI-227](#ui-227) | [UI-222 合格](items/tests-test_spreadsheet_chart-py--test_chart_pivot_filter_updates_exact_series_and_drawn_points-5c0f081c7f.md)、[UI-227 合格](items/tests-test_spreadsheet_chart-py--test_chart_sparse_axis_and_invalid_pivot_output-acb722c82d.md)、[QA-411 合格](items/tests-test_native_capacity-py--test_native_capacity_incremental_edits-96e11f7385.md) |
| [#198](https://github.com/tsuji-tomonori/fumitsugi/issues/198) | AC-04 | 七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。 | [UI-223](#ui-223)、[UI-222](#ui-222) | [UI-223 合格](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md)、[UI-222 合格](items/tests-test_spreadsheet_chart-py--test_chart_pivot_filter_updates_exact_series_and_drawn_points-5c0f081c7f.md)、[QA-382 合格](items/tests-test_spreadsheet_chart-py--test_horizontal_chart_long_category_layout_and_export-77908cd541.md) |
| [#199](https://github.com/tsuji-tomonori/fumitsugi/issues/199) | AC-01 | 同額の式だけの変更、セルの罫線、版配置、ピボット設定とグラフ系列変化を列挙する。 | [UI-228](#ui-228)、[UI-230](#ui-230) | [UI-228 合格](items/tests-test_native_review-py--test_native_review_cell_formula_style_and_graph_diff-86eb1549ad.md)、[UI-230 合格](items/tests-test_native_spreadsheets-py--test_native_review_same_amount_approval_rejection_and_archive-d88d922121.md)、[QA-179 合格](items/tests-test_native_review-py--test_native_review_independent_boundaries-a9e7e4a00a.md) |
| [#199](https://github.com/tsuji-tomonori/fumitsugi/issues/199) | AC-02 | 計算エラーと未計算を新規公開で拒否する一方、同じ下書きと確定版・保存行を保持する。 | [UI-229](#ui-229) | [UI-229 合格](items/tests-test_native_spreadsheets-py--test_native_publish_blocks_unmanaged_errors_and_draft_kept-1e1ebc8e12.md)、[UI-231 合格](items/tests-test_native_spreadsheets-py--test_native_legacy_publication_read_is_not_recomputed-61adbff703.md)、[UI-232 合格](items/tests-test_native_review-py--test_native_review_publish_boundary_and_missing_cells-13d0359870.md)、[UI-233 合格](items/tests-test_native_spreadsheets-py--test_native_derivation_digest_fixed_and_tamper_rejected-174a0ac67e.md)、[QA-284 合格](items/tests-test_native_spreadsheets-py--test_native_each_approval_checks_fixed_submission-final--2c038036d1.md)、[QA-284 合格](items/tests-test_native_spreadsheets-py--test_native_each_approval_checks_fixed_submission-intermediate--c2fcaed806.md) |
| [#199](https://github.com/tsuji-tomonori/fumitsugi/issues/199) | AC-03 | 同額の式変更、差戻し、再承認、固定履歴、現在の権限と読取監査を実HTTPで照合する。 | [UI-230](#ui-230)、[UI-280](#ui-280) | [UI-230 合格](items/tests-test_native_spreadsheets-py--test_native_review_same_amount_approval_rejection_and_archive-d88d922121.md)、[UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)、[QA-216 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-personal--01b3113702.md)、[QA-216 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-publication--7b113a9130.md) |
| [#199](https://github.com/tsuji-tomonori/fumitsugi/issues/199) | AC-04 | 確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。 | [UI-280](#ui-280)、[UI-235](#ui-235)、[UI-259](#ui-259) | [UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)、[UI-235 合格](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)、[UI-259 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md)、[PUB-194 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_production_flag_denied-31f2c93665.md) |
| [#200](https://github.com/tsuji-tomonori/fumitsugi/issues/200) | AC-01 | 表の見える値・型・位置、集計結果、チャート系列のみを返し、非表示・内部式を根拠へ流さない。 | [UI-234](#ui-234)、[UI-235](#ui-235) | [UI-234 合格](items/tests-test_native_evidence-py--test_native_evidence_exact_display_and_hidden-8f7174f867.md)、[UI-235 合格](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)、[UI-237 合格](items/tests-test_native_evidence-py--test_native_evidence_named_merge_missing_and_legacy-00c60e20cd.md) |
| [#200](https://github.com/tsuji-tomonori/fumitsugi/issues/200) | AC-02 | 同名二文書と承認待ち・新版・旧版・権限取消を実HTTPと索引の確定状態で照合する。 | [UI-235](#ui-235)、[UI-280](#ui-280) | [UI-235 合格](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)、[UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)、[QA-156 合格](items/tests-test_http_contracts-py--test_native_citation_response_contract-3bc6f40782.md) |
| [#200](https://github.com/tsuji-tomonori/fumitsugi/issues/200) | AC-03 | 同名二文書と承認待ち・新版・旧版・権限取消を実HTTPと索引の確定状態で照合する。 | [UI-235](#ui-235) | [UI-235 合格](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-replace--09331ae707.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-revoke--4ad060e862.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-tamper--929c605e79.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-unchanged--ddbde17132.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-replace--5e646a7021.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-revoke--74e7f2fc38.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-tamper--0c8d7ea87b.md)、[UI-236 合格](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-unchanged--afeec0f9be.md)、[QA-294 合格](items/tests-test_native_evidence-py--test_native_citation_publication_binding-ca0ebff676.md) |
| [#205](https://github.com/tsuji-tomonori/fumitsugi/issues/205) | AC-01 | 式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。 | [UI-266](#ui-266) | [UI-266 合格](items/tests-test_native_capacity-py--test_native_capacity_shared_contract_and_candidate-aab4d7568f.md)、[UI-267 合格](items/tests-test_native_capacity-py--test_native_capacity_backend_schema_and_storage-da4df5a6d0.md)、[UI-268 合格](items/tests-test_native_capacity-py--test_native_capacity_cells_text_and_formula_boundaries-93ad867733.md)、[UI-269 合格](items/tests-test_native_capacity-py--test_native_capacity_backend_cells_unicode_limit-4f5ea490be.md)、[UI-270 合格](items/tests-test_native_capacity-py--test_native_capacity_pivot_chart_and_import_boundaries-d591fe5650.md)、[UI-273 合格](items/tests-test_native_capacity-py--test_native_capacity_real_reference_pivot_chart_limits-be6606b7fc.md)、[QA-127 合格](items/tests-test_http_contracts-py--test_native_workbook_http_boundaries-6c151eb05f.md)、[QA-137 合格](items/tests-test_native_grid-py--test_native_grid_paste_limits-52c990b185.md) |
| [#205](https://github.com/tsuji-tomonori/fumitsugi/issues/205) | AC-02 | 式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。 | [UI-266](#ui-266)、[UI-281](#ui-281) | [UI-266 合格](items/tests-test_native_capacity-py--test_native_capacity_shared_contract_and_candidate-aab4d7568f.md)、[UI-271 合格](items/tests-test_native_capacity-py--test_native_capacity_browser_fixture_exact-0d2085cfb2.md)、[UI-274 合格](items/tests-test_native_capacity-py--test_native_capacity_syntax_cache_equivalence-92dfcad77e.md)、[UI-281 合格](items/tests-test_native_capacity-py--test_native_capacity_page_selection-ed8122bbd4.md)、[QA-411 合格](items/tests-test_native_capacity-py--test_native_capacity_incremental_edits-96e11f7385.md) |
| [#205](https://github.com/tsuji-tomonori/fumitsugi/issues/205) | AC-03 | 応答消失後の同一ID・同一内容を読取で再送し、確定行/世代不変、別要求・旧版を拒否する。 | [UI-272](#ui-272)、[PUB-189](#pub-189) | [UI-272 合格](items/tests-test_native_capacity-py--test_native_capacity_idempotent_personal_retry-e41d70bed0.md)、[PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-doc--020e625b86.md)、[PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-object--6dce801ba5.md)、[PUB-189 合格](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-rev--6c259f596e.md)、[QA-362 合格](items/tests-architecture-test_pyodide_runner_unit-py--test_native_cell_calculation_timer_contract-cf3fbe9a87.md) |
| [#205](https://github.com/tsuji-tomonori/fumitsugi/issues/205) | AC-04 | 式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。 | [UI-266](#ui-266) | [UI-266 合格](items/tests-test_native_capacity-py--test_native_capacity_shared_contract_and_candidate-aab4d7568f.md)、[QA-180 合格](items/tests-architecture-test_expanded_unit88-py--test_native_perf_receipt_boundaries-9ed50603b0.md)、[OPS-052 合格](items/tests-test_operations-py--test_lifecycle_http_receipt-bb41604c40.md) |
| [#206](https://github.com/tsuji-tomonori/fumitsugi/issues/206) | AC-01 | 確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。 | [UI-280](#ui-280)、[UI-278](#ui-278) | [UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)、[UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)、[OPS-041 合格](items/tests-test_operations-py--test_production_receipt-d875f1c604.md)、[OPS-190 合格](items/tests-test_native_spreadsheet_floor-py--test_native_release_and_continuation-e25a147091.md)、[QA-213 合格](items/tests-architecture-test_expanded_unit88-py--test_lifecycle_rollout_types_unit-ace5285b1f.md) |
| [#206](https://github.com/tsuji-tomonori/fumitsugi/issues/206) | AC-02 | 実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。 | [UI-278](#ui-278) | [UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)、[UI-275 合格](items/tests-test_native_travel_journey-py--test_native_travel_independent_expectations-b464c7e1fd.md)、[UI-276 合格](items/tests-test_native_travel_journey-py--test_native_travel_receipt_mutants-5d2f389428.md)、[UI-279 合格](items/tests-test_native_travel_journey-py--test_native_travel_actual_defect_observation-4be0e7203b.md) |
| [#206](https://github.com/tsuji-tomonori/fumitsugi/issues/206) | AC-03 | 実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。 | [UI-278](#ui-278) | [UI-278 合格](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)、[UI-277 合格](items/tests-test_native_travel_journey-py--test_native_travel_receipt_missing_and_device-1300f174ee.md)、[UI-035 合格](items/tests-architecture-test_portal-py--test_editor_table_contract-23f811473b.md)、[QA-250 合格](items/tests-test_native_grid-py--test_native_grid189_keyboard_axis_acceptance-e80e9fcd53.md)、[QA-326 合格](items/tests-test_native_grid-py--test_native_grid189_accessibility_scroll_acceptance-a40d38a551.md) |
| [#206](https://github.com/tsuji-tomonori/fumitsugi/issues/206) | AC-04 | 確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。 | [UI-280](#ui-280)、[ACCESS-048](#access-048) | [UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)、[ACCESS-048 合格](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-a--0f4335acc3.md)、[ACCESS-048 合格](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-b--3dd9de6585.md)、[QA-211 合格](items/tests-architecture-test_expanded_unit88-py--test_native_distribution_guide_unit-785939e403.md)、[QA-231 合格](items/tests-architecture-test_expanded_unit88-py--test_native_browser_runner_independent_unit-ba8267048b.md)、[OPS-187 合格](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_stages-b8002da665.md)、[OPS-188 合格](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_rejects_unsafe-403b4ba282.md)、[OPS-189 合格](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_evidence_identity-815f2e5b5b.md) |

## 拡張機能

| Issue | 条件 | 受入テストの期待値 | 操作・画像 | 検査と実測結果 |
| --- | --- | --- | --- | --- |
| [#201](https://github.com/tsuji-tomonori/fumitsugi/issues/201) | AC-01 | 上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。 | [UI-238](#ui-238)、[UI-240](#ui-240) | [UI-238 合格](items/tests-test_native_rules-py--test_native_validation_boundaries_and_atomicity-e93ccbeb92.md)、[UI-240 合格](items/tests-test_native_rules-py--test_native_rules_http_reject_warn_and_explicit_unlock-22f90d53c7.md)、[UI-241 合格](items/tests-test_native_rules-py--test_native_rule_invalid_combinations_and_formula_fail_closed-fbe22a15cd.md)、[QA-158 合格](items/tests-test_http_contracts-py--test_native_rule_http_boundaries-28a30ebda0.md) |
| [#201](https://github.com/tsuji-tomonori/fumitsugi/issues/201) | AC-02 | 値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。 | [UI-239](#ui-239) | [UI-239 合格](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md)、[UI-242 合格](items/tests-test_native_rules-py--test_native_rule_scope_comparison_and_transition_boundaries-4d9ce82dcd.md)、[UI-243 合格](items/tests-test_native_rules-py--test_native_rule_workbook_schema_roundtrip-0c9ee9d1d4.md) |
| [#201](https://github.com/tsuji-tomonori/fumitsugi/issues/201) | AC-03 | サーバーでも未解除の式改変・規則欠落・範囲違反を拒否し、編集権限による解除と警告の新版を保存する。 | [UI-240](#ui-240)、[UI-239](#ui-239) | [UI-240 合格](items/tests-test_native_rules-py--test_native_rules_http_reject_warn_and_explicit_unlock-22f90d53c7.md)、[UI-239 合格](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md)、[UI-242 合格](items/tests-test_native_rules-py--test_native_rule_scope_comparison_and_transition_boundaries-4d9ce82dcd.md) |
| [#202](https://github.com/tsuji-tomonori/fumitsugi/issues/202) | AC-01 | 追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。 | [UI-244](#ui-244)、[UI-248](#ui-248) | [UI-244 合格](items/tests-test_native_sheets-py--test_native_sheet_layout_stable_selection-4b1e2abb15.md)、[UI-248 合格](items/tests-test_native_sheets-py--test_native_sheet_http_version_and_refusal-3f9980ec90.md)、[QA-330 合格](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md) |
| [#202](https://github.com/tsuji-tomonori/fumitsugi/issues/202) | AC-02 | 日本語・空白・引用符付き名、範囲参照、参照元改名・書換・複製・削除を独立期待値で確認する。 | [UI-245](#ui-245)、[UI-247](#ui-247) | [UI-245 合格](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_references-81ac48c3f3.md)、[UI-247 合格](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart_and_hidden_evidence-f263eff0c7.md)、[UI-250 合格](items/tests-test_native_sheets-py--test_native_sheet_relative_cut_and_structural_references-d395142199.md)、[UI-252 合格](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart-052e04bf5a.md) |
| [#202](https://github.com/tsuji-tomonori/fumitsugi/issues/202) | AC-03 | 実保存・承認では同じ版の全シートを保持し、古いクライアント・キャッシュ改変・権限を拒否する。 | [UI-248](#ui-248) | [UI-248 合格](items/tests-test_native_sheets-py--test_native_sheet_http_version_and_refusal-3f9980ec90.md)、[UI-246 合格](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_cycles_and_old_format-9da1b0021b.md)、[UI-249 合格](items/tests-test_native_sheets-py--test_native_sheet_layout_contract_negatives-9ed2b7ea79.md)、[UI-251 合格](items/tests-test_native_sheets-py--test_native_sheet_calculation_limits_and_unmanaged-2083999fb9.md)、[QA-162 合格](items/tests-test_http_contracts-py--test_native_layout_http_boundaries-8968d7c62e.md) |
| [#203](https://github.com/tsuji-tomonori/fumitsugi/issues/203) | AC-01 | UTF-8 BOMとCP932で同じ値を保ち、式に見える文字を評価せず、デコード不一致と構文不正を区別する。 | [UI-253](#ui-253) | [UI-253 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_csv_encodings_typed_literals-a90c71ebde.md)、[UI-256 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_typed_and_package_boundaries-b33e07c76d.md)、[QA-168 合格](items/tests-test_tabular_import_contract-py--test_tabular_import_contract-72c0228309.md) |
| [#203](https://github.com/tsuji-tomonori/fumitsugi/issues/203) | AC-02 | 実xlsxのシート選択・範囲、値・日付・書式・結合・罫線・寸法と対応式を復元し、未対応は明示する。 | [UI-254](#ui-254) | [UI-254 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_xlsx_styles_formula_and_loss-1f1559208b.md)、[UI-257 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_styles_dates_objects_and_formula_boundarie-bde3f72a0f.md)、[UI-258 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_fixture_exact-65fe7860bd.md) |
| [#203](https://github.com/tsuji-tomonori/fumitsugi/issues/203) | AC-03 | 破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。 | [UI-255](#ui-255) | [UI-255 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_security_bounds_and_no_unknown_cache-560d73505e.md)、[UI-256 合格](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_typed_and_package_boundaries-b33e07c76d.md)、[QA-274 合格](items/tests-test_tabular_import_contract-py--test_tabular_import_declared_parts_and_preservation-6ab1bc0d90.md) |
| [#204](https://github.com/tsuji-tomonori/fumitsugi/issues/204) | AC-01 | 非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。 | [UI-259](#ui-259)、[UI-260](#ui-260) | [UI-259 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md)、[UI-260 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_excel_roundtrip_csv_injection-4ba6e9a20f.md)、[UI-263 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_styles_values_and_boundaries-d3a4eecda5.md) |
| [#204](https://github.com/tsuji-tomonori/fumitsugi/issues/204) | AC-02 | 集計・画像を実データから生成し、選択外や非表示参照のデータを含めない。 | [UI-261](#ui-261)、[UI-260](#ui-260) | [UI-261 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_pivot_chart_scope_and_image-ef540ce4e7.md)、[UI-260 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_excel_roundtrip_csv_injection-4ba6e9a20f.md)、[UI-264 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_chart_scope_boundaries-eebb83c20b.md)、[QA-278 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_preflight_independent_formats-b767920ae1.md) |
| [#204](https://github.com/tsuji-tomonori/fumitsugi/issues/204) | AC-03 | 用紙実寸・余白・見出しの繰り返し・結合分断拒否と表示値を保持する。 | [UI-262](#ui-262) | [UI-262 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md)、[UI-265 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_browser_fixture_exact-83fe7e4fdf.md)、[QA-292 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_physical_page_partition-c10608fb17.md) |
| [#204](https://github.com/tsuji-tomonori/fumitsugi/issues/204) | AC-04 | 非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。 | [UI-259](#ui-259)、[UI-261](#ui-261)、[UI-280](#ui-280) | [UI-259 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md)、[UI-261 合格](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_pivot_chart_scope_and_image-ef540ce4e7.md)、[UI-280 合格](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md) |

## [ACCESS-048](guide-traceability.md#access-048)

対象：閲覧する人・執筆する人・承認する人
両機能を停止しても公開済みの表を読み、承認中の原本を保持します。旧版で表や承認段階を省略して書き換えられません。
隔離試験の観測点：joint-off-reads-old、joint-off-rejects-legacy、joint-off-finishes-existing-stages
- light：[実画面](native-guides/native-joint-off-reader-light-original.png)・[操作箇所](native-guides/native-joint-off-reader-light-marked.png)
- dark：[実画面](native-guides/native-joint-off-reader-dark-original.png)・[操作箇所](native-guides/native-joint-off-reader-dark-marked.png)
- light：[実画面](native-guides/native-joint-off-work-light-original.png)・[操作箇所](native-guides/native-joint-off-work-light-marked.png)
- dark：[実画面](native-guides/native-joint-off-work-dark-original.png)・[操作箇所](native-guides/native-joint-off-work-dark-marked.png)
- light：[実画面](native-guides/native-joint-off-final-light-original.png)・[操作箇所](native-guides/native-joint-off-final-light-marked.png)
- dark：[実画面](native-guides/native-joint-off-final-dark-original.png)・[操作箇所](native-guides/native-joint-off-final-dark-marked.png)
残存事項：両機能ONで作った専用合成DBを別プロセスの両機能OFFから参照し、旧公開版の表示・承認中原本の保持・既存段階完了後の新版切替を確認。旧クライアントの段階省略・暗黙削除を実HTTPで拒否。

## [PUB-187](guide-traceability.md#pub-187)

対象：閲覧する人・執筆する人
表を含む公開文書を開くと、本文と同じ版の表が表示されます。保存・公開前の入力は読者の版に混ぜません。
隔離試験の観測点：reader-native-table、publication-conflict-keeps-input
- light：[実画面](native-guides/native-reader-table-light-original.png)・[操作箇所](native-guides/native-reader-table-light-marked.png)
- dark：[実画面](native-guides/native-reader-table-dark-original.png)・[操作箇所](native-guides/native-reader-table-dark-marked.png)
残存事項：隔離画面は公開と競合時の同版保持。2同名表、承認前後の組合せは受入試験test_native_spreadsheet_revision_roundtripで別検査。

## [PUB-188](guide-traceability.md#pub-188)

対象：執筆する人
表の位置・セル・範囲・参照と本文の対応を確認して保存します。不明な形式や別文書の表は公開できません。
隔離試験の観測点：foreign-reference-before-save
- light：[実画面](native-guides/native-foreign-reference-light-original.png)・[操作箇所](native-guides/native-foreign-reference-light-marked.png)
- dark：[実画面](native-guides/native-foreign-reference-dark-original.png)・[操作箇所](native-guides/native-foreign-reference-dark-marked.png)
残存事項：隔離画面は別文書参照の保存前拒否と公開版不変。全不正形式・ID範囲は受入試験で別検証。

## [PUB-189](guide-traceability.md#pub-189)

対象：執筆する人・閲覧する人
部分保存の障害時は旧公開版を維持し、再試行しても同じ版を重複して公開しません。
隔離試験の観測点：atomic-object-write-retry
- light：[実画面](native-guides/native-atomic-failure-light-original.png)・[操作箇所](native-guides/native-atomic-failure-light-marked.png)
- dark：[実画面](native-guides/native-atomic-failure-dark-original.png)・[操作箇所](native-guides/native-atomic-failure-dark-marked.png)
- light：[実画面](native-guides/native-atomic-retry-light-original.png)・[操作箇所](native-guides/native-atomic-retry-light-marked.png)
- dark：[実画面](native-guides/native-atomic-retry-dark-original.png)・[操作箇所](native-guides/native-atomic-retry-dark-marked.png)
残存事項：隔離画面は実オブジェクト保存直後の中断から旧公開を維持し、同じ入力で再送して一版だけ公開。版・文書DB確定時の中断は独立の受入試験で別検証。

## [PUB-190](guide-traceability.md#pub-190)

対象：執筆する人
表付き下書きを保存し、競合したときは手元の入力を失わず最新版を別タブで確認します。
隔離試験の観測点：personal-save、personal-conflict-keeps-input
- light：[実画面](native-guides/native-draft-conflict-light-original.png)・[操作箇所](native-guides/native-draft-conflict-light-marked.png)
- dark：[実画面](native-guides/native-draft-conflict-dark-original.png)・[操作箇所](native-guides/native-draft-conflict-dark-marked.png)
残存事項：隔離画面は本人の保存と競合の拒否。旧クライアント、機能OFF、破損時の上書き拒否はtest_native_spreadsheet_draft_and_recoveryで別検査。

## [UI-187](guide-traceability.md#ui-187)

対象：執筆する人
Markdown本文から変換候補を更新し、対象の表を選びます。変換前の表示で文字列と数値を照合して確定するか取り消します。 強調のあるMarkdownを変換すると、元の文字列を保ったまま本文・拡大グリッド・公開版で部分強調を表示します。
隔離試験の観測点：select-convert、cancel、undo、source-visual、emphasis-1280、emphasis-320
- light：[実画面](native-guides/native-convert-preview-light-original.png)・[操作箇所](native-guides/native-convert-preview-light-marked.png)
- dark：[実画面](native-guides/native-convert-preview-dark-original.png)・[操作箇所](native-guides/native-convert-preview-dark-marked.png)
- light：[実画面](native-guides/emphasis-convert-1280-light-original.png)・[操作箇所](native-guides/emphasis-convert-1280-light-marked.png)
- dark：[実画面](native-guides/emphasis-convert-1280-dark-original.png)・[操作箇所](native-guides/emphasis-convert-1280-dark-marked.png)
- light：[実画面](native-guides/emphasis-inline-1280-light-original.png)・[操作箇所](native-guides/emphasis-inline-1280-light-marked.png)
- dark：[実画面](native-guides/emphasis-inline-1280-dark-original.png)・[操作箇所](native-guides/emphasis-inline-1280-dark-marked.png)
- light：[実画面](native-guides/emphasis-grid-1280-light-original.png)・[操作箇所](native-guides/emphasis-grid-1280-light-marked.png)
- dark：[実画面](native-guides/emphasis-grid-1280-dark-original.png)・[操作箇所](native-guides/emphasis-grid-1280-dark-marked.png)
- light：[実画面](native-guides/emphasis-reader-1280-light-original.png)・[操作箇所](native-guides/emphasis-reader-1280-light-marked.png)
- dark：[実画面](native-guides/emphasis-reader-1280-dark-original.png)・[操作箇所](native-guides/emphasis-reader-1280-dark-marked.png)
- light：[実画面](native-guides/emphasis-convert-320-light-original.png)・[操作箇所](native-guides/emphasis-convert-320-light-marked.png)
- dark：[実画面](native-guides/emphasis-convert-320-dark-original.png)・[操作箇所](native-guides/emphasis-convert-320-dark-marked.png)
- light：[実画面](native-guides/emphasis-inline-320-light-original.png)・[操作箇所](native-guides/emphasis-inline-320-light-marked.png)
- dark：[実画面](native-guides/emphasis-inline-320-dark-original.png)・[操作箇所](native-guides/emphasis-inline-320-dark-marked.png)
- light：[実画面](native-guides/emphasis-grid-320-light-original.png)・[操作箇所](native-guides/emphasis-grid-320-light-marked.png)
- dark：[実画面](native-guides/emphasis-grid-320-dark-original.png)・[操作箇所](native-guides/emphasis-grid-320-dark-marked.png)
- light：[実画面](native-guides/emphasis-reader-320-light-original.png)・[操作箇所](native-guides/emphasis-reader-320-light-marked.png)
- dark：[実画面](native-guides/emphasis-reader-320-dark-original.png)・[操作箇所](native-guides/emphasis-reader-320-dark-marked.png)

## [UI-188](guide-traceability.md#ui-188)

対象：執筆する人
表の位置とIDを確認して移動・複製・削除します。複製先と元表は別々に管理します。対象表を参照するグラフがある場合は「グラフを削除」から「グラフ削除を確定」を選びます。対象の表を選んで「表を削除」から「削除を確定」へ進みます。即時公開できる文書の場合は「公開へ」「即時公開する」と進み、保持対象の表が表示されることを確認します。
隔離試験の観測点：placement-duplicate-move-delete、managed-table-removal-readback
- light：[実画面](native-guides/native-placement-duplicate-light-original.png)・[操作箇所](native-guides/native-placement-duplicate-light-marked.png)
- dark：[実画面](native-guides/native-placement-duplicate-dark-original.png)・[操作箇所](native-guides/native-placement-duplicate-dark-marked.png)
- light：[実画面](native-guides/native-placement-move-light-original.png)・[操作箇所](native-guides/native-placement-move-light-marked.png)
- dark：[実画面](native-guides/native-placement-move-dark-original.png)・[操作箇所](native-guides/native-placement-move-dark-marked.png)
- light：[実画面](native-guides/native-placement-delete-light-original.png)・[操作箇所](native-guides/native-placement-delete-light-marked.png)
- dark：[実画面](native-guides/native-placement-delete-dark-original.png)・[操作箇所](native-guides/native-placement-delete-dark-marked.png)
- light：[実画面](native-guides/native-managed-delete-blocked-light-original.png)・[操作箇所](native-guides/native-managed-delete-blocked-light-marked.png)
- dark：[実画面](native-guides/native-managed-delete-blocked-dark-original.png)・[操作箇所](native-guides/native-managed-delete-blocked-dark-marked.png)
- light：[実画面](native-guides/native-managed-delete-graph-light-original.png)・[操作箇所](native-guides/native-managed-delete-graph-light-marked.png)
- dark：[実画面](native-guides/native-managed-delete-graph-dark-original.png)・[操作箇所](native-guides/native-managed-delete-graph-dark-marked.png)
- light：[実画面](native-guides/native-managed-delete-confirm-light-original.png)・[操作箇所](native-guides/native-managed-delete-confirm-light-marked.png)
- dark：[実画面](native-guides/native-managed-delete-confirm-dark-original.png)・[操作箇所](native-guides/native-managed-delete-confirm-dark-marked.png)
- light：[実画面](native-guides/native-managed-delete-saved-light-original.png)・[操作箇所](native-guides/native-managed-delete-saved-light-marked.png)
- dark：[実画面](native-guides/native-managed-delete-saved-dark-original.png)・[操作箇所](native-guides/native-managed-delete-saved-dark-marked.png)
残存事項：隔離画面は複製先の別ID・移動・削除の取消と確定・公開版不変。公開済み管理表はグラフ参照中の拒否、グラフ確定削除、対象表の確定削除、公開後の保持表と旧版原本の実HTTP照合を専用画面で検査。再送・権限境界と原本バイト保持はQA-352の実HTTPで独立検証。

## [UI-189](guide-traceability.md#ui-189)

対象：執筆する人
コードブロックや不正な形式、選択後に変更した表は変換しません。現在の本文から候補を取り直します。 表名は200文字以内、行数と列数は許容範囲内にしてください。超過した入力はそのまま訂正できます。
隔離試験の観測点：grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-input-name-light-original.png)・[操作箇所](native-guides/native-grid-input-name-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-name-dark-original.png)・[操作箇所](native-guides/native-grid-input-name-dark-marked.png)
残存事項：表名の200文字境界と行列の範囲外入力は隔離画面で検証。コードブロック・壊れた表・異文書・不明な参照の個別画面は未登録、受入試験で別に検査。

## [UI-190](guide-traceability.md#ui-190)

対象：執筆する人
Markdownを書き出すと、表の表示値で原文を確認できます。書き出しによって保存済みのネイティブ表は変更しません。
隔離試験の観測点：markdown-export
- light：[実画面](native-guides/native-markdown-export-light-original.png)・[操作箇所](native-guides/native-markdown-export-light-marked.png)
- dark：[実画面](native-guides/native-markdown-export-dark-original.png)・[操作箇所](native-guides/native-markdown-export-dark-marked.png)
残存事項：隔離画面では書き出しと元表不変を確認。数式表示値の詳細はtest_native_table_export_preserves_originalで別検査。

## [UI-191](guide-traceability.md#ui-191)

対象：執筆する人
本文内のセルを選び、「表を拡大表示」で選択位置を引き継ぎます。PCではセルをドラッグするかShift＋矢印、タッチ画面では範囲の始点・終点ハンドルで範囲を選びます。F2または「セルを編集」で入力を始めます。日本語変換中のEnterではセルは移動しません。変換の確定後、EnterやTabで入力を確定して移動し、Escで入力を取り消します。編集中の矢印は文字の入力位置を移動します。Alt＋Enterでセル内に改行できます。文字列001や数式に似た文字列は文字のまま保持できます。 セルの文字数上限は8,000文字です。数値型で許容範囲外の値を入力すると確定せず、その値を保ったまま訂正できます。
隔離試験の観測点：grid-1280、grid-390、grid-320、grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-edit-light-original.png)・[操作箇所](native-guides/native-grid-edit-light-marked.png)
- dark：[実画面](native-guides/native-grid-edit-dark-original.png)・[操作箇所](native-guides/native-grid-edit-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-cell-light-original.png)・[操作箇所](native-guides/native-grid-input-cell-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-cell-dark-original.png)・[操作箇所](native-guides/native-grid-input-cell-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-number-light-original.png)・[操作箇所](native-guides/native-grid-input-number-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-number-dark-original.png)・[操作箇所](native-guides/native-grid-input-number-dark-marked.png)

## [UI-192](guide-traceability.md#ui-192)

対象：執筆する人
行・列の操作欄で挿入、移動、削除、非表示、再表示を行います。削除確認で取り消すと値と寸法は変わりません。PCでは見出しの寸法調整ハンドルをドラッグできます。数値による行列の寸法は1〜2,000px、自動調整も選べます。固定範囲は現在の行列数以下で設定し、0で解除します。横に大きな表は表の中だけをスクロールします。「本文へ反映して戻る」で本文の入力位置に戻り、下書きを保存します。表を開き直すと選択位置を引き継ぎます。
隔離試験の観測点：grid-1280、grid-390、grid-320、grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-axis-light-original.png)・[操作箇所](native-guides/native-grid-axis-light-marked.png)
- dark：[実画面](native-guides/native-grid-axis-dark-original.png)・[操作箇所](native-guides/native-grid-axis-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-dimension-light-original.png)・[操作箇所](native-guides/native-grid-input-dimension-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-dimension-dark-original.png)・[操作箇所](native-guides/native-grid-input-dimension-dark-marked.png)

## [UI-193](guide-traceability.md#ui-193)

対象：執筆する人
計算契約を持たない旧版の未対応数式など既存の参照を壊す操作は受け付けません。式と表示結果を保持し、対応済みの式・結合は専用の編集操作を使います。
隔離試験の観測点：formula-structure-protected
- light：[実画面](native-guides/native-protected-formula-light-original.png)・[操作箇所](native-guides/native-protected-formula-light-marked.png)
- dark：[実画面](native-guides/native-protected-formula-dark-original.png)・[操作箇所](native-guides/native-protected-formula-dark-marked.png)
残存事項：隔離画面は数式参照を持つ行列の変更拒否、本文と原本不変。その他の参照、形式などの負例は個別受入試験。

## [UI-195](guide-traceability.md#ui-195)

対象：執筆する人
表の拡大表示で罫線を開きます。範囲の内側・外周・縦横の境界を選び、線種・色・太さを設定します。ペンや消しゴムは隣接セルの同じ境界に作用します。取消・やり直しで元の境界を確認します。
隔離試験の観測点：border-1280、border-320
- light：[実画面](native-guides/native-border-pen-light-original.png)・[操作箇所](native-guides/native-border-pen-light-marked.png)
- dark：[実画面](native-guides/native-border-pen-dark-original.png)・[操作箇所](native-guides/native-border-pen-dark-marked.png)
- light：[実画面](native-guides/native-border-pen-320-light-original.png)・[操作箇所](native-guides/native-border-pen-320-light-marked.png)
- dark：[実画面](native-guides/native-border-pen-320-dark-original.png)・[操作箇所](native-guides/native-border-pen-320-dark-marked.png)
残存事項：共有辺の一意性・塗り・取消は隔離試験の実値と描画で照合。

## [UI-196](guide-traceability.md#ui-196)

対象：執筆する人・閲覧する人
斜線や外周の設定後、本文・プレビュー・公開版で同じ罫線が表示されることを確認します。編集を取り消すと保存前の変更は反映されません。元の版を復元しても過去の版は変更しません。
隔離試験の観測点：border-1280、border-320
- light：[実画面](native-guides/native-border-diagonal-light-original.png)・[操作箇所](native-guides/native-border-diagonal-light-marked.png)
- dark：[実画面](native-guides/native-border-diagonal-dark-original.png)・[操作箇所](native-guides/native-border-diagonal-dark-marked.png)
- light：[実画面](native-guides/native-border-diagonal-320-light-original.png)・[操作箇所](native-guides/native-border-diagonal-320-light-marked.png)
- dark：[実画面](native-guides/native-border-diagonal-320-dark-original.png)・[操作箇所](native-guides/native-border-diagonal-320-dark-marked.png)
- light：[実画面](native-guides/native-border-reader-light-original.png)・[操作箇所](native-guides/native-border-reader-light-marked.png)
- dark：[実画面](native-guides/native-border-reader-dark-original.png)・[操作箇所](native-guides/native-border-reader-dark-marked.png)
残存事項：拡大率、印刷、保存競合・権限失効の組合せは隔離試験で別計測。画像は代表3場面。

## [UI-197](guide-traceability.md#ui-197)

対象：執筆する人・閲覧する人
結合する範囲と結合方法（長方形・行ごと・列ごと）を選びます。左上以外に値や管理数式がある場合は、消えるセルの番地と内容を確認します。残す必要がある場合は「結合を取消」を押します。「左上だけ残して結合」を押すと確定します。管理数式は再計算され、参照範囲の結合セルは一度だけ集計されます。新しい計算エラーが生じる結合・解除は中止されます。「行列・セルの操作を元に戻す」で元の値・数式・結果・罫線を確認できます。通常の解除では左上の現在値を残し、内部は空欄に戻します。結合を分断する複数セル操作は対象番地を表示して中止します。旧未管理式や未対応の集計・グラフがある表は保護します。
隔離試験の観測点：merge-1280、merge-320
- light：[実画面](native-guides/native-merge-confirm-light-original.png)・[操作箇所](native-guides/native-merge-confirm-light-marked.png)
- dark：[実画面](native-guides/native-merge-confirm-dark-original.png)・[操作箇所](native-guides/native-merge-confirm-dark-marked.png)
- light：[実画面](native-guides/native-merge-confirm-320-light-original.png)・[操作箇所](native-guides/native-merge-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-merge-confirm-320-dark-original.png)・[操作箇所](native-guides/native-merge-confirm-320-dark-marked.png)
- light：[実画面](native-guides/native-merged-grid-light-original.png)・[操作箇所](native-guides/native-merged-grid-light-marked.png)
- dark：[実画面](native-guides/native-merged-grid-dark-original.png)・[操作箇所](native-guides/native-merged-grid-dark-marked.png)
- light：[実画面](native-guides/native-merged-grid-320-light-original.png)・[操作箇所](native-guides/native-merged-grid-320-light-marked.png)
- dark：[実画面](native-guides/native-merged-grid-320-dark-original.png)・[操作箇所](native-guides/native-merged-grid-320-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-confirm-light-original.png)・[操作箇所](native-guides/native-merge-formula-confirm-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-confirm-dark-original.png)・[操作箇所](native-guides/native-merge-formula-confirm-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-confirm-320-light-original.png)・[操作箇所](native-guides/native-merge-formula-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-confirm-320-dark-original.png)・[操作箇所](native-guides/native-merge-formula-confirm-320-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-cancel-light-original.png)・[操作箇所](native-guides/native-merge-formula-cancel-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-cancel-dark-original.png)・[操作箇所](native-guides/native-merge-formula-cancel-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-cancel-320-light-original.png)・[操作箇所](native-guides/native-merge-formula-cancel-320-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-cancel-320-dark-original.png)・[操作箇所](native-guides/native-merge-formula-cancel-320-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-recalculated-light-original.png)・[操作箇所](native-guides/native-merge-formula-recalculated-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-recalculated-dark-original.png)・[操作箇所](native-guides/native-merge-formula-recalculated-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-recalculated-320-light-original.png)・[操作箇所](native-guides/native-merge-formula-recalculated-320-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-recalculated-320-dark-original.png)・[操作箇所](native-guides/native-merge-formula-recalculated-320-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-undo-light-original.png)・[操作箇所](native-guides/native-merge-formula-undo-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-undo-dark-original.png)・[操作箇所](native-guides/native-merge-formula-undo-dark-marked.png)
- light：[実画面](native-guides/native-merge-formula-undo-320-light-original.png)・[操作箇所](native-guides/native-merge-formula-undo-320-light-marked.png)
- dark：[実画面](native-guides/native-merge-formula-undo-320-dark-original.png)・[操作箇所](native-guides/native-merge-formula-undo-320-dark-marked.png)
残存事項：文字列を含む結合に加え、管理数式の明示確認・取消後の集計値22・確定後の集計値10・元に戻した数式をPC/320両幅で撮影。公開版・印刷・旧版復元、権限失効は隔離実試験の値/HTTPで照合。

## [UI-198](guide-traceability.md#ui-198)

対象：執筆する人・閲覧する人
セルを選び、文字・表示書式でパーセント・通貨・数値・日付などを設定します。表示例を確認し、セル編集では元の入力値も確認できます。文字列001などの型と値は書式で変更しません。
隔離試験の観測点：format-1280、format-320
- light：[実画面](native-guides/native-format-example-light-original.png)・[操作箇所](native-guides/native-format-example-light-marked.png)
- dark：[実画面](native-guides/native-format-example-dark-original.png)・[操作箇所](native-guides/native-format-example-dark-marked.png)
- light：[実画面](native-guides/native-format-example-320-light-original.png)・[操作箇所](native-guides/native-format-example-320-light-marked.png)
- dark：[実画面](native-guides/native-format-example-320-dark-original.png)・[操作箇所](native-guides/native-format-example-320-dark-marked.png)
- light：[実画面](native-guides/native-format-raw-value-light-original.png)・[操作箇所](native-guides/native-format-raw-value-light-marked.png)
- dark：[実画面](native-guides/native-format-raw-value-dark-original.png)・[操作箇所](native-guides/native-format-raw-value-dark-marked.png)
- light：[実画面](native-guides/native-format-raw-value-320-light-original.png)・[操作箇所](native-guides/native-format-raw-value-320-light-marked.png)
- dark：[実画面](native-guides/native-format-raw-value-320-dark-original.png)・[操作箇所](native-guides/native-format-raw-value-320-dark-marked.png)
残存事項：各書式の組合せ、印刷、公開・権限失効は隔離試験で確認する。

## [UI-199](guide-traceability.md#ui-199)

対象：執筆する人・閲覧する人
コピー・連続入力・検索置換を開き、TSV貼付や範囲のコピー・切り取りを実行します。文字列001や=1+2は値として保持されます。連続入力は適用範囲を指定し、範囲外・上限超過で部分反映しません。
隔離試験の観測点：batch-1280、batch-320
- light：[実画面](native-guides/native-batch-tsv-light-original.png)・[操作箇所](native-guides/native-batch-tsv-light-marked.png)
- dark：[実画面](native-guides/native-batch-tsv-dark-original.png)・[操作箇所](native-guides/native-batch-tsv-dark-marked.png)
- light：[実画面](native-guides/native-batch-tsv-320-light-original.png)・[操作箇所](native-guides/native-batch-tsv-320-light-marked.png)
- dark：[実画面](native-guides/native-batch-tsv-320-dark-original.png)・[操作箇所](native-guides/native-batch-tsv-320-dark-marked.png)
- light：[実画面](native-guides/native-batch-fill-light-original.png)・[操作箇所](native-guides/native-batch-fill-light-marked.png)
- dark：[実画面](native-guides/native-batch-fill-dark-original.png)・[操作箇所](native-guides/native-batch-fill-dark-marked.png)
- light：[実画面](native-guides/native-batch-fill-320-light-original.png)・[操作箇所](native-guides/native-batch-fill-320-light-marked.png)
- dark：[実画面](native-guides/native-batch-fill-320-dark-original.png)・[操作箇所](native-guides/native-batch-fill-320-dark-marked.png)
残存事項：転置、書式だけの貼付、範囲外、上限、保存・公開の正負は隔離試験で別検証する。

## [UI-200](guide-traceability.md#ui-200)

対象：執筆する人・閲覧する人
対象語でセルを検索し、一括置換の対象を確認します。取消では元の値を保持します。値だけ・書式だけの消去を選び、元に戻す操作で復元できます。
隔離試験の観測点：batch-1280、batch-320
- light：[実画面](native-guides/native-replace-confirm-light-original.png)・[操作箇所](native-guides/native-replace-confirm-light-marked.png)
- dark：[実画面](native-guides/native-replace-confirm-dark-original.png)・[操作箇所](native-guides/native-replace-confirm-dark-marked.png)
- light：[実画面](native-guides/native-replace-confirm-320-light-original.png)・[操作箇所](native-guides/native-replace-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-replace-confirm-320-dark-original.png)・[操作箇所](native-guides/native-replace-confirm-320-dark-marked.png)
- light：[実画面](native-guides/native-clear-undo-light-original.png)・[操作箇所](native-guides/native-clear-undo-light-marked.png)
- dark：[実画面](native-guides/native-clear-undo-dark-original.png)・[操作箇所](native-guides/native-clear-undo-dark-marked.png)
- light：[実画面](native-guides/native-clear-undo-320-light-original.png)・[操作箇所](native-guides/native-clear-undo-320-light-marked.png)
- dark：[実画面](native-guides/native-clear-undo-320-dark-original.png)・[操作箇所](native-guides/native-clear-undo-320-dark-marked.png)
残存事項：検索置換・消去・履歴・保存・公開・権限失効は隔離試験の実値で別検証する。

## [UI-201](guide-traceability.md#ui-201)

対象：執筆する人
数式バーに式を入力して確定します。計算結果と参照範囲を確認し、ゼロ除算などのエラーを区別します。式の種類・構文・評価上限を独立検査します。
隔離試験の観測点：formula-1280、formula-320
- light：[実画面](native-guides/native-formula-eval-light-original.png)・[操作箇所](native-guides/native-formula-eval-light-marked.png)
- dark：[実画面](native-guides/native-formula-eval-dark-original.png)・[操作箇所](native-guides/native-formula-eval-dark-marked.png)
- light：[実画面](native-guides/native-formula-eval-320-light-original.png)・[操作箇所](native-guides/native-formula-eval-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-eval-320-dark-original.png)・[操作箇所](native-guides/native-formula-eval-320-dark-marked.png)
- light：[実画面](native-guides/native-formula-divzero-light-original.png)・[操作箇所](native-guides/native-formula-divzero-light-marked.png)
- dark：[実画面](native-guides/native-formula-divzero-dark-original.png)・[操作箇所](native-guides/native-formula-divzero-dark-marked.png)
- light：[実画面](native-guides/native-formula-divzero-320-light-original.png)・[操作箇所](native-guides/native-formula-divzero-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-divzero-320-dark-original.png)・[操作箇所](native-guides/native-formula-divzero-320-dark-marked.png)
残存事項：画像は正常計算とゼロ除算。許可演算・型・構文・資源上限・結合参照の全種類は正本の独立受入試験で検査。

## [UI-202](guide-traceability.md#ui-202)

対象：執筆する人
参照範囲と依存先を表示し、相対参照と絶対参照を使ってコピーします。参照元の値を変更すると依存先の値が更新されます。循環、部分切取り、参照先の削除を区別し、元に戻すことができます。
隔離試験の観測点：formula-1280、formula-320
- light：[実画面](native-guides/native-formula-dependency-light-original.png)・[操作箇所](native-guides/native-formula-dependency-light-marked.png)
- dark：[実画面](native-guides/native-formula-dependency-dark-original.png)・[操作箇所](native-guides/native-formula-dependency-dark-marked.png)
- light：[実画面](native-guides/native-formula-dependency-320-light-original.png)・[操作箇所](native-guides/native-formula-dependency-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-dependency-320-dark-original.png)・[操作箇所](native-guides/native-formula-dependency-320-dark-marked.png)
- light：[実画面](native-guides/native-formula-cycle-light-original.png)・[操作箇所](native-guides/native-formula-cycle-light-marked.png)
- dark：[実画面](native-guides/native-formula-cycle-dark-original.png)・[操作箇所](native-guides/native-formula-cycle-dark-marked.png)
- light：[実画面](native-guides/native-formula-cycle-320-light-original.png)・[操作箇所](native-guides/native-formula-cycle-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-cycle-320-dark-original.png)・[操作箇所](native-guides/native-formula-cycle-320-dark-marked.png)
- light：[実画面](native-guides/native-formula-ref-light-original.png)・[操作箇所](native-guides/native-formula-ref-light-marked.png)
- dark：[実画面](native-guides/native-formula-ref-dark-original.png)・[操作箇所](native-guides/native-formula-ref-dark-marked.png)
- light：[実画面](native-guides/native-formula-ref-320-light-original.png)・[操作箇所](native-guides/native-formula-ref-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-ref-320-dark-original.png)・[操作箇所](native-guides/native-formula-ref-320-dark-marked.png)
残存事項：範囲の相対絶対移動、部分切取りの拒否、回復まで隔離試験で照合。画像は代表操作。

## [UI-203](guide-traceability.md#ui-203)

対象：執筆する人
式の上限を超えると確定できません。未確定の式は取り消すか訂正します。許容範囲内の式だけ元の表に反映されます。
隔離試験の観測点：formula-1280、formula-320
- light：[実画面](native-guides/native-formula-limit-light-original.png)・[操作箇所](native-guides/native-formula-limit-light-marked.png)
- dark：[実画面](native-guides/native-formula-limit-dark-original.png)・[操作箇所](native-guides/native-formula-limit-dark-marked.png)
- light：[実画面](native-guides/native-formula-limit-320-light-original.png)・[操作箇所](native-guides/native-formula-limit-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-limit-320-dark-original.png)・[操作箇所](native-guides/native-formula-limit-320-dark-marked.png)
残存事項：隔離画面は2000文字超の拒否。5秒の協調計算期限、演算数・参照数・依存・式数の上限は独立受入試験で確認し、時間切れ時は確定しない。

## [UI-204](guide-traceability.md#ui-204)

対象：執筆する人・閲覧する人
数式の入力と結果を区別して下書きに保存します。公開すると同じ版の計算結果を参照できます。虚偽の計算結果・旧形式への降格・失効した権限での保存は受け付けません。
隔離試験の観測点：formula-1280、formula-320
- light：[実画面](native-guides/native-formula-draft-light-original.png)・[操作箇所](native-guides/native-formula-draft-light-marked.png)
- dark：[実画面](native-guides/native-formula-draft-dark-original.png)・[操作箇所](native-guides/native-formula-draft-dark-marked.png)
- light：[実画面](native-guides/native-formula-draft-320-light-original.png)・[操作箇所](native-guides/native-formula-draft-320-light-marked.png)
- dark：[実画面](native-guides/native-formula-draft-320-dark-original.png)・[操作箇所](native-guides/native-formula-draft-320-dark-marked.png)
- light：[実画面](native-guides/native-formula-reader-light-original.png)・[操作箇所](native-guides/native-formula-reader-light-marked.png)
- dark：[実画面](native-guides/native-formula-reader-dark-original.png)・[操作箇所](native-guides/native-formula-reader-dark-marked.png)
残存事項：画像は保存された下書き・公開版の結果。虚偽キャッシュ422、降格409、失効403、確定行不変は実HTTP/受入試験で別確認。

## [UI-206](guide-traceability.md#ui-206)

対象：執筆する人
数式バーの関数検索に用途を入力し、候補の日本語の説明・引数・例を確認します。例を挿入して数式を確定すると、条件に合う営業の金額3500が表示されます。検索語に一致しなければ候補がないことを表示します。
隔離試験の観測点：functions-1280、functions-320
- light：[実画面](native-guides/native-functions-catalog-light-original.png)・[操作箇所](native-guides/native-functions-catalog-light-marked.png)
- dark：[実画面](native-guides/native-functions-catalog-dark-original.png)・[操作箇所](native-guides/native-functions-catalog-dark-marked.png)
- light：[実画面](native-guides/native-functions-catalog-320-light-original.png)・[操作箇所](native-guides/native-functions-catalog-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-catalog-320-dark-original.png)・[操作箇所](native-guides/native-functions-catalog-320-dark-marked.png)
- light：[実画面](native-guides/native-functions-sumifs-light-original.png)・[操作箇所](native-guides/native-functions-sumifs-light-marked.png)
- dark：[実画面](native-guides/native-functions-sumifs-dark-original.png)・[操作箇所](native-guides/native-functions-sumifs-dark-marked.png)
- light：[実画面](native-guides/native-functions-sumifs-320-light-original.png)・[操作箇所](native-guides/native-functions-sumifs-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-sumifs-320-dark-original.png)・[操作箇所](native-guides/native-functions-sumifs-320-dark-marked.png)
- light：[実画面](native-guides/native-functions-no-result-light-original.png)・[操作箇所](native-guides/native-functions-no-result-light-marked.png)
- dark：[実画面](native-guides/native-functions-no-result-dark-original.png)・[操作箇所](native-guides/native-functions-no-result-dark-marked.png)
- light：[実画面](native-guides/native-functions-no-result-320-light-original.png)・[操作箇所](native-guides/native-functions-no-result-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-no-result-320-dark-original.png)・[操作箇所](native-guides/native-functions-no-result-320-dark-marked.png)
残存事項：全41関数の個別の正常・境界・異常値は独立受入試験で照合。画像は候補の絞込、実計算結果、不存在の案内。

## [UI-207](guide-traceability.md#ui-207)

対象：執筆する人
検索用途からXLOOKUPを選択すると一致しない場合の代替値が表示されます。集計範囲と条件範囲の行列数が異なる式では #VALUE! と理由が表示されます。範囲を直して正しい計算結果へ戻します。
隔離試験の観測点：functions-1280、functions-320
- light：[実画面](native-guides/native-functions-lookup-light-original.png)・[操作箇所](native-guides/native-functions-lookup-light-marked.png)
- dark：[実画面](native-guides/native-functions-lookup-dark-original.png)・[操作箇所](native-guides/native-functions-lookup-dark-marked.png)
- light：[実画面](native-guides/native-functions-lookup-320-light-original.png)・[操作箇所](native-guides/native-functions-lookup-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-lookup-320-dark-original.png)・[操作箇所](native-guides/native-functions-lookup-320-dark-marked.png)
- light：[実画面](native-guides/native-functions-shape-error-light-original.png)・[操作箇所](native-guides/native-functions-shape-error-light-marked.png)
- dark：[実画面](native-guides/native-functions-shape-error-dark-original.png)・[操作箇所](native-guides/native-functions-shape-error-dark-marked.png)
- light：[実画面](native-guides/native-functions-shape-error-320-light-original.png)・[操作箇所](native-guides/native-functions-shape-error-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-shape-error-320-dark-original.png)・[操作箇所](native-guides/native-functions-shape-error-320-dark-marked.png)
残存事項：検索方式・ワイルドカード・型・小計・評価上限と短絡評価は独立試験で照合。画像は代表正常・異常。

## [UI-208](guide-traceability.md#ui-208)

対象：執筆する人
TODAY と NOW を式として確定し、シートの計算時点（UTC）と日本時間帯 Asia/Tokyo を確認します。確定値と計算時点を同じ版に保持します。
隔離試験の観測点：functions-1280、functions-320
- light：[実画面](native-guides/native-functions-clock-light-original.png)・[操作箇所](native-guides/native-functions-clock-light-marked.png)
- dark：[実画面](native-guides/native-functions-clock-dark-original.png)・[操作箇所](native-guides/native-functions-clock-dark-marked.png)
- light：[実画面](native-guides/native-functions-clock-320-light-original.png)・[操作箇所](native-guides/native-functions-clock-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-clock-320-dark-original.png)・[操作箇所](native-guides/native-functions-clock-320-dark-marked.png)
残存事項：時刻の再計算照合と循環参照・短絡評価は独立受入試験で検査。

## [UI-209](guide-traceability.md#ui-209)

対象：執筆する人・閲覧する人
下書きを保存して読み込み直し、変更時の計算時点とNOWの同じ値を確認します。公開後に閲覧し直しても同じ版の値・計算時点を表示します。
隔離試験の観測点：functions-1280、functions-320
- light：[実画面](native-guides/native-functions-reopened-clock-light-original.png)・[操作箇所](native-guides/native-functions-reopened-clock-light-marked.png)
- dark：[実画面](native-guides/native-functions-reopened-clock-dark-original.png)・[操作箇所](native-guides/native-functions-reopened-clock-dark-marked.png)
- light：[実画面](native-guides/native-functions-reopened-clock-320-light-original.png)・[操作箇所](native-guides/native-functions-reopened-clock-320-light-marked.png)
- dark：[実画面](native-guides/native-functions-reopened-clock-320-dark-original.png)・[操作箇所](native-guides/native-functions-reopened-clock-320-dark-marked.png)
- light：[実画面](native-guides/native-functions-reader-clock-light-original.png)・[操作箇所](native-guides/native-functions-reader-clock-light-marked.png)
- dark：[実画面](native-guides/native-functions-reader-clock-dark-original.png)・[操作箇所](native-guides/native-functions-reader-clock-dark-marked.png)
残存事項：欠落・不正タイムゾーン・未来・偽結果の422、確定行不変、失効時の403は別の実HTTPで照合する。

## [UI-211](guide-traceability.md#ui-211)

対象：執筆する人
見出しを含めて明細の範囲を選び、テーブル化します。列の条件に営業を指定し、全3件中2件と集計結果を確認します。非表示行を除く小計と全件合計は区別されます。部署、日付の順に複数キーで並べ替え、行と式の対応を保持します。
隔離試験の観測点：data-table-1280、data-table-320
- light：[実画面](native-guides/native-data-filter-count-light-original.png)・[操作箇所](native-guides/native-data-filter-count-light-marked.png)
- dark：[実画面](native-guides/native-data-filter-count-dark-original.png)・[操作箇所](native-guides/native-data-filter-count-dark-marked.png)
- light：[実画面](native-guides/native-data-filter-count-320-light-original.png)・[操作箇所](native-guides/native-data-filter-count-320-light-marked.png)
- dark：[実画面](native-guides/native-data-filter-count-320-dark-original.png)・[操作箇所](native-guides/native-data-filter-count-320-dark-marked.png)
- light：[実画面](native-guides/native-data-subtotal-hidden-light-original.png)・[操作箇所](native-guides/native-data-subtotal-hidden-light-marked.png)
- dark：[実画面](native-guides/native-data-subtotal-hidden-dark-original.png)・[操作箇所](native-guides/native-data-subtotal-hidden-dark-marked.png)
- light：[実画面](native-guides/native-data-subtotal-hidden-320-light-original.png)・[操作箇所](native-guides/native-data-subtotal-hidden-320-light-marked.png)
- dark：[実画面](native-guides/native-data-subtotal-hidden-320-dark-original.png)・[操作箇所](native-guides/native-data-subtotal-hidden-320-dark-marked.png)
- light：[実画面](native-guides/native-data-multisort-light-original.png)・[操作箇所](native-guides/native-data-multisort-light-marked.png)
- dark：[実画面](native-guides/native-data-multisort-dark-original.png)・[操作箇所](native-guides/native-data-multisort-dark-marked.png)
- light：[実画面](native-guides/native-data-multisort-320-light-original.png)・[操作箇所](native-guides/native-data-multisort-320-light-marked.png)
- dark：[実画面](native-guides/native-data-multisort-320-dark-original.png)・[操作箇所](native-guides/native-data-multisort-320-dark-marked.png)
残存事項：条件の組合せ、型別ソート、ID・参照の対応・全件集計と小計は独立モデル試験でも照合。

## [UI-212](guide-traceability.md#ui-212)

対象：執筆する人
明細行を追記すると既存の列式と書式が引き継がれます。単価を入力して計算結果を確認します。同じ名前の列見出しは確定できず、入力を取り消すと元の見出しを保持します。
隔離試験の観測点：data-table-1280、data-table-320
- light：[実画面](native-guides/native-data-append-formula-light-original.png)・[操作箇所](native-guides/native-data-append-formula-light-marked.png)
- dark：[実画面](native-guides/native-data-append-formula-dark-original.png)・[操作箇所](native-guides/native-data-append-formula-dark-marked.png)
- light：[実画面](native-guides/native-data-append-formula-320-light-original.png)・[操作箇所](native-guides/native-data-append-formula-320-light-marked.png)
- dark：[実画面](native-guides/native-data-append-formula-320-dark-original.png)・[操作箇所](native-guides/native-data-append-formula-320-dark-marked.png)
- light：[実画面](native-guides/native-data-duplicate-header-light-original.png)・[操作箇所](native-guides/native-data-duplicate-header-light-marked.png)
- dark：[実画面](native-guides/native-data-duplicate-header-dark-original.png)・[操作箇所](native-guides/native-data-duplicate-header-dark-marked.png)
- light：[実画面](native-guides/native-data-duplicate-header-320-light-original.png)・[操作箇所](native-guides/native-data-duplicate-header-320-light-marked.png)
- dark：[実画面](native-guides/native-data-duplicate-header-320-dark-original.png)・[操作箇所](native-guides/native-data-duplicate-header-320-dark-marked.png)
残存事項：結合・範囲・列名・型・履歴の全拒否条件は独立モデル試験で検査。

## [UI-213](guide-traceability.md#ui-213)

対象：閲覧する人
公開済み文書を開き、明細テーブルの絞り込みを解除して小計を確認します。金額で降順に並べ替え、最上段の値を確認します。閲覧者の一時操作は保存されず、文書原本を変更しません。
隔離試験の観測点：data-table-1280、data-table-320
- light：[実画面](native-guides/native-data-reader-clear-filter-light-original.png)・[操作箇所](native-guides/native-data-reader-clear-filter-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-clear-filter-dark-original.png)・[操作箇所](native-guides/native-data-reader-clear-filter-dark-marked.png)
- light：[実画面](native-guides/native-data-reader-clear-filter-320-light-original.png)・[操作箇所](native-guides/native-data-reader-clear-filter-320-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-clear-filter-320-dark-original.png)・[操作箇所](native-guides/native-data-reader-clear-filter-320-dark-marked.png)
- light：[実画面](native-guides/native-data-reader-sort-light-original.png)・[操作箇所](native-guides/native-data-reader-sort-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-sort-dark-original.png)・[操作箇所](native-guides/native-data-reader-sort-dark-marked.png)
- light：[実画面](native-guides/native-data-reader-sort-320-light-original.png)・[操作箇所](native-guides/native-data-reader-sort-320-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-sort-320-dark-original.png)・[操作箇所](native-guides/native-data-reader-sort-320-dark-marked.png)
残存事項：読者の元の版・時刻・原本不変、型付き条件の検査は独立モデル試験でも照合。

## [UI-214](guide-traceability.md#ui-214)

対象：執筆する人・閲覧する人
明細の定義と式・条件を本文へ反映して下書きを保存します。読み込み直して同じ小計を確認します。公開後の閲覧者の一時操作は再読込すると消え、保存された公開版の条件と小計に戻ります。
隔離試験の観測点：data-table-1280、data-table-320
- light：[実画面](native-guides/native-data-reopened-draft-light-original.png)・[操作箇所](native-guides/native-data-reopened-draft-light-marked.png)
- dark：[実画面](native-guides/native-data-reopened-draft-dark-original.png)・[操作箇所](native-guides/native-data-reopened-draft-dark-marked.png)
- light：[実画面](native-guides/native-data-reopened-draft-320-light-original.png)・[操作箇所](native-guides/native-data-reopened-draft-320-light-marked.png)
- dark：[実画面](native-guides/native-data-reopened-draft-320-dark-original.png)・[操作箇所](native-guides/native-data-reopened-draft-320-dark-marked.png)
- light：[実画面](native-guides/native-data-reader-restored-light-original.png)・[操作箇所](native-guides/native-data-reader-restored-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-restored-dark-original.png)・[操作箇所](native-guides/native-data-reader-restored-dark-marked.png)
- light：[実画面](native-guides/native-data-reader-restored-320-light-original.png)・[操作箇所](native-guides/native-data-reader-restored-320-light-marked.png)
- dark：[実画面](native-guides/native-data-reader-restored-320-dark-original.png)・[操作箇所](native-guides/native-data-reader-restored-320-dark-marked.png)
残存事項：不正見出し、偽の計算cache、式列の絞り込み422、定義降格409、確定行不変は別の実HTTPで確認。

## [UI-216](guide-traceability.md#ui-216)

対象：執筆する人
ピボットテーブルから集計元を指定し、部署を行、金額を合計・件数・平均に設定します。営業の3500・2・1750と根拠明細2件を確認します。日付を列に追加し、年月別の集計を表示します。
隔離試験の観測点：pivot-1280、pivot-320
- light：[実画面](native-guides/native-pivot-basis-light-original.png)・[操作箇所](native-guides/native-pivot-basis-light-marked.png)
- dark：[実画面](native-guides/native-pivot-basis-dark-original.png)・[操作箇所](native-guides/native-pivot-basis-dark-marked.png)
- light：[実画面](native-guides/native-pivot-basis-320-light-original.png)・[操作箇所](native-guides/native-pivot-basis-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-basis-320-dark-original.png)・[操作箇所](native-guides/native-pivot-basis-320-dark-marked.png)
- light：[実画面](native-guides/native-pivot-month-light-original.png)・[操作箇所](native-guides/native-pivot-month-light-marked.png)
- dark：[実画面](native-guides/native-pivot-month-dark-original.png)・[操作箇所](native-guides/native-pivot-month-dark-marked.png)
- light：[実画面](native-guides/native-pivot-month-320-light-original.png)・[操作箇所](native-guides/native-pivot-month-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-month-320-dark-original.png)・[操作箇所](native-guides/native-pivot-month-320-dark-marked.png)
残存事項：階層展開、小計・総計比、型別の集計と根拠の全組合せは独立モデル試験でも照合。

## [UI-217](guide-traceability.md#ui-217)

対象：執筆する人
集計内の日付条件を指定し、該当する明細が0件なら0/全3件と表示します。抽出範囲を表示行のみにして明細の営業条件を反映すると、集計2/全3件に更新されます。
隔離試験の観測点：pivot-1280、pivot-320
- light：[実画面](native-guides/native-pivot-empty-light-original.png)・[操作箇所](native-guides/native-pivot-empty-light-marked.png)
- dark：[実画面](native-guides/native-pivot-empty-dark-original.png)・[操作箇所](native-guides/native-pivot-empty-dark-marked.png)
- light：[実画面](native-guides/native-pivot-empty-320-light-original.png)・[操作箇所](native-guides/native-pivot-empty-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-empty-320-dark-original.png)・[操作箇所](native-guides/native-pivot-empty-320-dark-marked.png)
- light：[実画面](native-guides/native-pivot-visible-light-original.png)・[操作箇所](native-guides/native-pivot-visible-light-marked.png)
- dark：[実画面](native-guides/native-pivot-visible-dark-original.png)・[操作箇所](native-guides/native-pivot-visible-dark-marked.png)
- light：[実画面](native-guides/native-pivot-visible-320-light-original.png)・[操作箇所](native-guides/native-pivot-visible-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-visible-320-dark-original.png)・[操作箇所](native-guides/native-pivot-visible-320-dark-marked.png)
残存事項：明細追記と読者の一時条件解除の再集計も独立モデル試験で照合。

## [UI-218](guide-traceability.md#ui-218)

対象：執筆する人
集計結果を反映すると結果セルは読み取り専用です。明細と重なる出力場所を指定した場合はエラーとなり、既存の明細と集計定義を保持します。
隔離試験の観測点：pivot-1280、pivot-320
- light：[実画面](native-guides/native-pivot-readonly-light-original.png)・[操作箇所](native-guides/native-pivot-readonly-light-marked.png)
- dark：[実画面](native-guides/native-pivot-readonly-dark-original.png)・[操作箇所](native-guides/native-pivot-readonly-dark-marked.png)
- light：[実画面](native-guides/native-pivot-readonly-320-light-original.png)・[操作箇所](native-guides/native-pivot-readonly-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-readonly-320-dark-original.png)・[操作箇所](native-guides/native-pivot-readonly-320-dark-marked.png)
- light：[実画面](native-guides/native-pivot-collision-light-original.png)・[操作箇所](native-guides/native-pivot-collision-light-marked.png)
- dark：[実画面](native-guides/native-pivot-collision-dark-original.png)・[操作箇所](native-guides/native-pivot-collision-dark-marked.png)
- light：[実画面](native-guides/native-pivot-collision-320-light-original.png)・[操作箇所](native-guides/native-pivot-collision-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-collision-320-dark-original.png)・[操作箇所](native-guides/native-pivot-collision-320-dark-marked.png)
残存事項：結合・既存セル・参照への衝突、型・零・空値、比率の異常は独立試験で別検査。

## [UI-220](guide-traceability.md#ui-220)

対象：執筆する人
選択範囲を集計元として集計を定義します。集計元の列を削除すると、集計定義は消えずエラーを表示します。行列操作を元に戻すと、元の集計結果に復帰します。
隔離試験の観測点：pivot-1280、pivot-320
- light：[実画面](native-guides/native-pivot-source-deleted-light-original.png)・[操作箇所](native-guides/native-pivot-source-deleted-light-marked.png)
- dark：[実画面](native-guides/native-pivot-source-deleted-dark-original.png)・[操作箇所](native-guides/native-pivot-source-deleted-dark-marked.png)
- light：[実画面](native-guides/native-pivot-source-deleted-320-light-original.png)・[操作箇所](native-guides/native-pivot-source-deleted-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-source-deleted-320-dark-original.png)・[操作箇所](native-guides/native-pivot-source-deleted-320-dark-marked.png)
- light：[実画面](native-guides/native-pivot-source-restored-light-original.png)・[操作箇所](native-guides/native-pivot-source-restored-light-marked.png)
- dark：[実画面](native-guides/native-pivot-source-restored-dark-original.png)・[操作箇所](native-guides/native-pivot-source-restored-dark-marked.png)
- light：[実画面](native-guides/native-pivot-source-restored-320-light-original.png)・[操作箇所](native-guides/native-pivot-source-restored-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-source-restored-320-dark-original.png)・[操作箇所](native-guides/native-pivot-source-restored-320-dark-marked.png)
残存事項：異なる型・値のグループを同一視しないことは独立モデル試験で検査。

## [UI-221](guide-traceability.md#ui-221)

対象：執筆する人・閲覧する人
集計を反映して下書きを保存・再度開き、同じ結果を確認します。公開後の閲覧者は明細の絞り込みを一時解除できます。再読込では同じ公開版に戻り、原本を変更しません。
隔離試験の観測点：pivot-1280、pivot-320
- light：[実画面](native-guides/native-pivot-draft-light-original.png)・[操作箇所](native-guides/native-pivot-draft-light-marked.png)
- dark：[実画面](native-guides/native-pivot-draft-dark-original.png)・[操作箇所](native-guides/native-pivot-draft-dark-marked.png)
- light：[実画面](native-guides/native-pivot-draft-320-light-original.png)・[操作箇所](native-guides/native-pivot-draft-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-draft-320-dark-original.png)・[操作箇所](native-guides/native-pivot-draft-320-dark-marked.png)
- light：[実画面](native-guides/native-pivot-reader-clear-light-original.png)・[操作箇所](native-guides/native-pivot-reader-clear-light-marked.png)
- dark：[実画面](native-guides/native-pivot-reader-clear-dark-original.png)・[操作箇所](native-guides/native-pivot-reader-clear-dark-marked.png)
- light：[実画面](native-guides/native-pivot-reader-clear-320-light-original.png)・[操作箇所](native-guides/native-pivot-reader-clear-320-light-marked.png)
- dark：[実画面](native-guides/native-pivot-reader-clear-320-dark-original.png)・[操作箇所](native-guides/native-pivot-reader-clear-320-dark-marked.png)
残存事項：不正出力先・直接編集・不明参照422、定義降格409、権限不足403、既存版不変は実HTTP試験で照合。

## [UI-222](guide-traceability.md#ui-222)

対象：執筆する人・閲覧する人
ピボットを元にしたグラフを本文へ反映します。明細の単価を変更すると、営業の3500が4000になり、棒と数値表が同時に変わります。閲覧者は一時条件によって営業だけのグラフを表示できます。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-updated-light-original.png)・[操作箇所](native-guides/native-chart-updated-light-marked.png)
- dark：[実画面](native-guides/native-chart-updated-dark-original.png)・[操作箇所](native-guides/native-chart-updated-dark-marked.png)
- light：[実画面](native-guides/native-chart-updated-320-light-original.png)・[操作箇所](native-guides/native-chart-updated-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-updated-320-dark-original.png)・[操作箇所](native-guides/native-chart-updated-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-reader-filter-light-original.png)・[操作箇所](native-guides/native-chart-reader-filter-light-marked.png)
- dark：[実画面](native-guides/native-chart-reader-filter-dark-original.png)・[操作箇所](native-guides/native-chart-reader-filter-dark-marked.png)
- light：[実画面](native-guides/native-chart-reader-filter-320-light-original.png)・[操作箇所](native-guides/native-chart-reader-filter-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-reader-filter-320-dark-original.png)・[操作箇所](native-guides/native-chart-reader-filter-320-dark-marked.png)
残存事項：元値と図形の厳密対応、旧版保持、絞込0件と警告はモデル/実HTTPでも照合。

## [UI-223](guide-traceability.md#ui-223)

対象：執筆する人
種別を縦棒・横棒・積み上げ棒・折れ線・円・面・散布図から選んでプレビューします。散布図は数値XとYの列を指定します。図形の数値は数値表でも参照できます。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-bar-light-original.png)・[操作箇所](native-guides/native-chart-bar-light-marked.png)
- dark：[実画面](native-guides/native-chart-bar-dark-original.png)・[操作箇所](native-guides/native-chart-bar-dark-marked.png)
- light：[実画面](native-guides/native-chart-bar-320-light-original.png)・[操作箇所](native-guides/native-chart-bar-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-bar-320-dark-original.png)・[操作箇所](native-guides/native-chart-bar-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-horizontal-light-original.png)・[操作箇所](native-guides/native-chart-horizontal-light-marked.png)
- dark：[実画面](native-guides/native-chart-horizontal-dark-original.png)・[操作箇所](native-guides/native-chart-horizontal-dark-marked.png)
- light：[実画面](native-guides/native-chart-horizontal-320-light-original.png)・[操作箇所](native-guides/native-chart-horizontal-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-horizontal-320-dark-original.png)・[操作箇所](native-guides/native-chart-horizontal-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-long-category-light-original.png)・[操作箇所](native-guides/native-chart-long-category-light-marked.png)
- dark：[実画面](native-guides/native-chart-long-category-dark-original.png)・[操作箇所](native-guides/native-chart-long-category-dark-marked.png)
- light：[実画面](native-guides/native-chart-long-category-320-light-original.png)・[操作箇所](native-guides/native-chart-long-category-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-long-category-320-dark-original.png)・[操作箇所](native-guides/native-chart-long-category-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-stacked-light-original.png)・[操作箇所](native-guides/native-chart-stacked-light-marked.png)
- dark：[実画面](native-guides/native-chart-stacked-dark-original.png)・[操作箇所](native-guides/native-chart-stacked-dark-marked.png)
- light：[実画面](native-guides/native-chart-stacked-320-light-original.png)・[操作箇所](native-guides/native-chart-stacked-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-stacked-320-dark-original.png)・[操作箇所](native-guides/native-chart-stacked-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-line-light-original.png)・[操作箇所](native-guides/native-chart-line-light-marked.png)
- dark：[実画面](native-guides/native-chart-line-dark-original.png)・[操作箇所](native-guides/native-chart-line-dark-marked.png)
- light：[実画面](native-guides/native-chart-line-320-light-original.png)・[操作箇所](native-guides/native-chart-line-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-line-320-dark-original.png)・[操作箇所](native-guides/native-chart-line-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-pie-light-original.png)・[操作箇所](native-guides/native-chart-pie-light-marked.png)
- dark：[実画面](native-guides/native-chart-pie-dark-original.png)・[操作箇所](native-guides/native-chart-pie-dark-marked.png)
- light：[実画面](native-guides/native-chart-pie-320-light-original.png)・[操作箇所](native-guides/native-chart-pie-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-pie-320-dark-original.png)・[操作箇所](native-guides/native-chart-pie-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-area-light-original.png)・[操作箇所](native-guides/native-chart-area-light-marked.png)
- dark：[実画面](native-guides/native-chart-area-dark-original.png)・[操作箇所](native-guides/native-chart-area-dark-marked.png)
- light：[実画面](native-guides/native-chart-area-320-light-original.png)・[操作箇所](native-guides/native-chart-area-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-area-320-dark-original.png)・[操作箇所](native-guides/native-chart-area-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-scatter-light-original.png)・[操作箇所](native-guides/native-chart-scatter-light-marked.png)
- dark：[実画面](native-guides/native-chart-scatter-dark-original.png)・[操作箇所](native-guides/native-chart-scatter-dark-marked.png)
- light：[実画面](native-guides/native-chart-scatter-320-light-original.png)・[操作箇所](native-guides/native-chart-scatter-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-scatter-320-dark-original.png)・[操作箇所](native-guides/native-chart-scatter-320-dark-marked.png)
残存事項：欠測と零、向き、複数系列、負値などの全型・異常値は独立モデルの検査。画像は7種類の実描画。

## [UI-224](guide-traceability.md#ui-224)

対象：執筆する人
グラフだけをMarkdownのカーソル位置へ移動します。複製すると参照が増え、削除確認でグラフだけを削除します。表の参照と内容は保持します。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-move-light-original.png)・[操作箇所](native-guides/native-chart-move-light-marked.png)
- dark：[実画面](native-guides/native-chart-move-dark-original.png)・[操作箇所](native-guides/native-chart-move-dark-marked.png)
- light：[実画面](native-guides/native-chart-move-320-light-original.png)・[操作箇所](native-guides/native-chart-move-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-move-320-dark-original.png)・[操作箇所](native-guides/native-chart-move-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-copy-light-original.png)・[操作箇所](native-guides/native-chart-copy-light-marked.png)
- dark：[実画面](native-guides/native-chart-copy-dark-original.png)・[操作箇所](native-guides/native-chart-copy-dark-marked.png)
- light：[実画面](native-guides/native-chart-copy-320-light-original.png)・[操作箇所](native-guides/native-chart-copy-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-copy-320-dark-original.png)・[操作箇所](native-guides/native-chart-copy-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-delete-confirm-light-original.png)・[操作箇所](native-guides/native-chart-delete-confirm-light-marked.png)
- dark：[実画面](native-guides/native-chart-delete-confirm-dark-original.png)・[操作箇所](native-guides/native-chart-delete-confirm-dark-marked.png)
- light：[実画面](native-guides/native-chart-delete-confirm-320-light-original.png)・[操作箇所](native-guides/native-chart-delete-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-delete-confirm-320-dark-original.png)・[操作箇所](native-guides/native-chart-delete-confirm-320-dark-marked.png)
残存事項：参照と版・表の不変、未知参照や重複参照の拒否は実値・モデルで照合。

## [UI-225](guide-traceability.md#ui-225)

対象：執筆する人
既存グラフの幅を変更します。上限・下限の範囲外の幅を指定すると反映されず、元の本文とグラフ定義が残ります。有効な480へ訂正すると反映されます。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-width-error-light-original.png)・[操作箇所](native-guides/native-chart-width-error-light-marked.png)
- dark：[実画面](native-guides/native-chart-width-error-dark-original.png)・[操作箇所](native-guides/native-chart-width-error-dark-marked.png)
- light：[実画面](native-guides/native-chart-width-error-320-light-original.png)・[操作箇所](native-guides/native-chart-width-error-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-width-error-320-dark-original.png)・[操作箇所](native-guides/native-chart-width-error-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-resize-light-original.png)・[操作箇所](native-guides/native-chart-resize-light-marked.png)
- dark：[実画面](native-guides/native-chart-resize-dark-original.png)・[操作箇所](native-guides/native-chart-resize-dark-marked.png)
- light：[実画面](native-guides/native-chart-resize-320-light-original.png)・[操作箇所](native-guides/native-chart-resize-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-resize-320-dark-original.png)・[操作箇所](native-guides/native-chart-resize-320-dark-marked.png)
残存事項：色、代替説明、軸、系列数、データなしなどの全境界を独立モデルでも検査。

## [UI-226](guide-traceability.md#ui-226)

対象：執筆する人・閲覧する人
グラフを含む本文を下書き保存し、読み込み直して同じ数値を確認します。公開版は印刷でも同じ図形の値を保持し、一時条件を変更しても再読み込みで公開版の数値表へ戻ります。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-reopened-draft-light-original.png)・[操作箇所](native-guides/native-chart-reopened-draft-light-marked.png)
- dark：[実画面](native-guides/native-chart-reopened-draft-dark-original.png)・[操作箇所](native-guides/native-chart-reopened-draft-dark-marked.png)
- light：[実画面](native-guides/native-chart-reopened-draft-320-light-original.png)・[操作箇所](native-guides/native-chart-reopened-draft-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-reopened-draft-320-dark-original.png)・[操作箇所](native-guides/native-chart-reopened-draft-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-print-light-original.png)・[操作箇所](native-guides/native-chart-print-light-marked.png)
- dark：[実画面](native-guides/native-chart-print-dark-original.png)・[操作箇所](native-guides/native-chart-print-dark-marked.png)
- light：[実画面](native-guides/native-chart-print-320-light-original.png)・[操作箇所](native-guides/native-chart-print-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-print-320-dark-original.png)・[操作箇所](native-guides/native-chart-print-320-dark-marked.png)
- light：[実画面](native-guides/native-chart-reader-restored-light-original.png)・[操作箇所](native-guides/native-chart-reader-restored-light-marked.png)
- dark：[実画面](native-guides/native-chart-reader-restored-dark-original.png)・[操作箇所](native-guides/native-chart-reader-restored-dark-marked.png)
- light：[実画面](native-guides/native-chart-reader-restored-320-light-original.png)・[操作箇所](native-guides/native-chart-reader-restored-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-reader-restored-320-dark-original.png)・[操作箇所](native-guides/native-chart-reader-restored-320-dark-marked.png)
残存事項：同じ版・配置、明示削除・旧形式等の拒否と確定行は実HTTPで別照合。

## [UI-227](guide-traceability.md#ui-227)

対象：執筆する人
散布図のX軸の上限を元データの数値より小さく設定すると、グラフを描画せずエラーが表示されます。上限を解除してプレビューし直すと元の点が戻ります。
隔離試験の観測点：chart-1280、chart-320
- light：[実画面](native-guides/native-chart-axis-error-light-original.png)・[操作箇所](native-guides/native-chart-axis-error-light-marked.png)
- dark：[実画面](native-guides/native-chart-axis-error-dark-original.png)・[操作箇所](native-guides/native-chart-axis-error-dark-marked.png)
- light：[実画面](native-guides/native-chart-axis-error-320-light-original.png)・[操作箇所](native-guides/native-chart-axis-error-320-light-marked.png)
- dark：[実画面](native-guides/native-chart-axis-error-320-dark-original.png)・[操作箇所](native-guides/native-chart-axis-error-320-dark-marked.png)
残存事項：軸の欠測や合計0、無効ピボット、マーカーの型は独立モデルでも検査。画面は実際の軸範囲外入力と復帰。

## [UI-228](guide-traceability.md#ui-228)

対象：承認者
申請中の文書を開き、公開承認の差分を展開します。計算結果が同じでも、変更前後の数式や計算時点を別々に確認できます。
隔離試験の観測点：review-1280、review-320
- light：[実画面](native-guides/native-review-formula-difference-light-original.png)・[操作箇所](native-guides/native-review-formula-difference-light-marked.png)
- dark：[実画面](native-guides/native-review-formula-difference-dark-original.png)・[操作箇所](native-guides/native-review-formula-difference-dark-marked.png)
- light：[実画面](native-guides/native-review-formula-difference-320-light-original.png)・[操作箇所](native-guides/native-review-formula-difference-320-light-marked.png)
- dark：[実画面](native-guides/native-review-formula-difference-320-dark-original.png)・[操作箇所](native-guides/native-review-formula-difference-320-dark-marked.png)
- light：[実画面](native-guides/native-review-clock-light-original.png)・[操作箇所](native-guides/native-review-clock-light-marked.png)
- dark：[実画面](native-guides/native-review-clock-dark-original.png)・[操作箇所](native-guides/native-review-clock-dark-marked.png)
- light：[実画面](native-guides/native-review-clock-320-light-original.png)・[操作箇所](native-guides/native-review-clock-320-light-marked.png)
- dark：[実画面](native-guides/native-review-clock-320-dark-original.png)・[操作箇所](native-guides/native-review-clock-320-dark-marked.png)
残存事項：実画像は同額の式差分と計算時点。セル書式・罫線・行・版配置・ピボット/グラフ差分の完全な列挙は純受入test_native_review_cell_formula_style_and_graph_diffで検証。

## [UI-229](guide-traceability.md#ui-229)

対象：執筆する人
数式エラーのある表を下書きへ保存できますが、公開申請時は拒否されます。エラーを確認し、表の数式を訂正してから再申請します。
隔離試験の観測点：review-1280、review-320
- light：[実画面](native-guides/native-review-cell-error-light-original.png)・[操作箇所](native-guides/native-review-cell-error-light-marked.png)
- dark：[実画面](native-guides/native-review-cell-error-dark-original.png)・[操作箇所](native-guides/native-review-cell-error-dark-marked.png)
- light：[実画面](native-guides/native-review-cell-error-320-light-original.png)・[操作箇所](native-guides/native-review-cell-error-320-light-marked.png)
- dark：[実画面](native-guides/native-review-cell-error-320-dark-original.png)・[操作箇所](native-guides/native-review-cell-error-320-dark-marked.png)
- light：[実画面](native-guides/native-review-publish-refused-light-original.png)・[操作箇所](native-guides/native-review-publish-refused-light-marked.png)
- dark：[実画面](native-guides/native-review-publish-refused-dark-original.png)・[操作箇所](native-guides/native-review-publish-refused-dark-marked.png)
- light：[実画面](native-guides/native-review-publish-refused-320-light-original.png)・[操作箇所](native-guides/native-review-publish-refused-320-light-marked.png)
- dark：[実画面](native-guides/native-review-publish-refused-320-dark-original.png)・[操作箇所](native-guides/native-review-publish-refused-320-dark-marked.png)
- light：[実画面](native-guides/native-review-corrected-light-original.png)・[操作箇所](native-guides/native-review-corrected-light-marked.png)
- dark：[実画面](native-guides/native-review-corrected-dark-original.png)・[操作箇所](native-guides/native-review-corrected-dark-marked.png)
- light：[実画面](native-guides/native-review-corrected-320-light-original.png)・[操作箇所](native-guides/native-review-corrected-320-light-marked.png)
- dark：[実画面](native-guides/native-review-corrected-320-dark-original.png)・[操作箇所](native-guides/native-review-corrected-320-dark-marked.png)
残存事項：隔離画面で計算誤り、公開422、下書き・現行公開の保持、入力訂正後201を実HTTP照合。旧式・未計算の全境界は受入試験。

## [UI-230](guide-traceability.md#ui-230)

対象：執筆する人・承認者
変更前後を確認して差戻し理由を記入し、再申請後に承認します。公開履歴から権限のある固定公開版を開いて保存時の値を確認します。
隔離試験の観測点：review-1280、review-320
- light：[実画面](native-guides/native-review-reject-light-original.png)・[操作箇所](native-guides/native-review-reject-light-marked.png)
- dark：[実画面](native-guides/native-review-reject-dark-original.png)・[操作箇所](native-guides/native-review-reject-dark-marked.png)
- light：[実画面](native-guides/native-review-reject-320-light-original.png)・[操作箇所](native-guides/native-review-reject-320-light-marked.png)
- dark：[実画面](native-guides/native-review-reject-320-dark-original.png)・[操作箇所](native-guides/native-review-reject-320-dark-marked.png)
- light：[実画面](native-guides/native-review-approve-light-original.png)・[操作箇所](native-guides/native-review-approve-light-marked.png)
- dark：[実画面](native-guides/native-review-approve-dark-original.png)・[操作箇所](native-guides/native-review-approve-dark-marked.png)
- light：[実画面](native-guides/native-review-approve-320-light-original.png)・[操作箇所](native-guides/native-review-approve-320-light-marked.png)
- dark：[実画面](native-guides/native-review-approve-320-dark-original.png)・[操作箇所](native-guides/native-review-approve-320-dark-marked.png)
- light：[実画面](native-guides/native-review-archive-light-original.png)・[操作箇所](native-guides/native-review-archive-light-marked.png)
- dark：[実画面](native-guides/native-review-archive-dark-original.png)・[操作箇所](native-guides/native-review-archive-dark-marked.png)
- light：[実画面](native-guides/native-review-archive-320-light-original.png)・[操作箇所](native-guides/native-review-archive-320-light-marked.png)
- dark：[実画面](native-guides/native-review-archive-320-dark-original.png)・[操作箇所](native-guides/native-review-archive-320-dark-marked.png)
残存事項：差戻し前後の現行読取・再承認後の固定版・履歴の直接403/404・権限喪失を実HTTPで確認。旧形式データ互換はUI-231の実HTTP検証。

## [UI-234](guide-traceability.md#ui-234)

対象：閲覧する人
公開版の表でAIに支給額を尋ね、回答から同じ版のセルを開いて表示値を確認します。非表示列の値を尋ねても根拠不足となります。
隔離試験の観測点：evidence-1280、evidence-320
- light：[実画面](native-guides/native-evidence-cell-light-original.png)・[操作箇所](native-guides/native-evidence-cell-light-marked.png)
- dark：[実画面](native-guides/native-evidence-cell-dark-original.png)・[操作箇所](native-guides/native-evidence-cell-dark-marked.png)
- light：[実画面](native-guides/native-evidence-cell-320-light-original.png)・[操作箇所](native-guides/native-evidence-cell-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-cell-320-dark-original.png)・[操作箇所](native-guides/native-evidence-cell-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-hidden-light-original.png)・[操作箇所](native-guides/native-evidence-hidden-light-marked.png)
- dark：[実画面](native-guides/native-evidence-hidden-dark-original.png)・[操作箇所](native-guides/native-evidence-hidden-dark-marked.png)
- light：[実画面](native-guides/native-evidence-hidden-320-light-original.png)・[操作箇所](native-guides/native-evidence-hidden-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-hidden-320-dark-original.png)・[操作箇所](native-guides/native-evidence-hidden-320-dark-marked.png)
残存事項：隔離実画面で同版セルの¥3,500と非表示列への根拠不足を確認。非表示行・内部式・型・可視集計の全組合せは純受入試験。

## [UI-235](guide-traceability.md#ui-235)

対象：閲覧する人
公開文書内のAIでグラフと集計を質問し、引用先からその系列・計算結果を確認できます。会話は継続します。公開版が切り替わった旧引用は別版へ自動変更しません。 新版に対する質問から新しい値を確認できます。閲覧権を失った引用は表示を消し、別版へ移りません。
隔離試験の観測点：evidence-1280、evidence-320
- light：[実画面](native-guides/native-evidence-chart-light-original.png)・[操作箇所](native-guides/native-evidence-chart-light-marked.png)
- dark：[実画面](native-guides/native-evidence-chart-dark-original.png)・[操作箇所](native-guides/native-evidence-chart-dark-marked.png)
- light：[実画面](native-guides/native-evidence-chart-320-light-original.png)・[操作箇所](native-guides/native-evidence-chart-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-chart-320-dark-original.png)・[操作箇所](native-guides/native-evidence-chart-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-pivot-light-original.png)・[操作箇所](native-guides/native-evidence-pivot-light-marked.png)
- dark：[実画面](native-guides/native-evidence-pivot-dark-original.png)・[操作箇所](native-guides/native-evidence-pivot-dark-marked.png)
- light：[実画面](native-guides/native-evidence-pivot-320-light-original.png)・[操作箇所](native-guides/native-evidence-pivot-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-pivot-320-dark-original.png)・[操作箇所](native-guides/native-evidence-pivot-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-conversation-light-original.png)・[操作箇所](native-guides/native-evidence-conversation-light-marked.png)
- dark：[実画面](native-guides/native-evidence-conversation-dark-original.png)・[操作箇所](native-guides/native-evidence-conversation-dark-marked.png)
- light：[実画面](native-guides/native-evidence-conversation-320-light-original.png)・[操作箇所](native-guides/native-evidence-conversation-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-conversation-320-dark-original.png)・[操作箇所](native-guides/native-evidence-conversation-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-stale-light-original.png)・[操作箇所](native-guides/native-evidence-stale-light-marked.png)
- dark：[実画面](native-guides/native-evidence-stale-dark-original.png)・[操作箇所](native-guides/native-evidence-stale-dark-marked.png)
- light：[実画面](native-guides/native-evidence-stale-320-light-original.png)・[操作箇所](native-guides/native-evidence-stale-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-stale-320-dark-original.png)・[操作箇所](native-guides/native-evidence-stale-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-latest-light-original.png)・[操作箇所](native-guides/native-evidence-latest-light-marked.png)
- dark：[実画面](native-guides/native-evidence-latest-dark-original.png)・[操作箇所](native-guides/native-evidence-latest-dark-marked.png)
- light：[実画面](native-guides/native-evidence-latest-320-light-original.png)・[操作箇所](native-guides/native-evidence-latest-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-latest-320-dark-original.png)・[操作箇所](native-guides/native-evidence-latest-320-dark-marked.png)
- light：[実画面](native-guides/native-evidence-revoked-light-original.png)・[操作箇所](native-guides/native-evidence-revoked-light-marked.png)
- dark：[実画面](native-guides/native-evidence-revoked-dark-original.png)・[操作箇所](native-guides/native-evidence-revoked-dark-marked.png)
- light：[実画面](native-guides/native-evidence-revoked-320-light-original.png)・[操作箇所](native-guides/native-evidence-revoked-320-light-marked.png)
- dark：[実画面](native-guides/native-evidence-revoked-320-dark-original.png)・[操作箇所](native-guides/native-evidence-revoked-320-dark-marked.png)
残存事項：隔離実画面でグラフ/ピボットの正確な位置・会話保持・旧引用404・新版回答・権限喪失後404と値消去を確認。同名文書の根拠選択と承認状態も実HTTP照合。

## [UI-238](guide-traceability.md#ui-238)

対象：執筆する人
表を拡大表示し、選択範囲の入力規則を設定します。整数や数値、日付、文字数、数式、選択肢を指定できます。拒否の場合は入力値を訂正し、警告の場合は内容を確認して保存へ進みます。
隔離試験の観測点：rules-1280、rules-320
- light：[実画面](native-guides/native-rules-integer-light-original.png)・[操作箇所](native-guides/native-rules-integer-light-marked.png)
- dark：[実画面](native-guides/native-rules-integer-dark-original.png)・[操作箇所](native-guides/native-rules-integer-dark-marked.png)
- light：[実画面](native-guides/native-rules-integer-320-light-original.png)・[操作箇所](native-guides/native-rules-integer-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-integer-320-dark-original.png)・[操作箇所](native-guides/native-rules-integer-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-reject-light-original.png)・[操作箇所](native-guides/native-rules-reject-light-marked.png)
- dark：[実画面](native-guides/native-rules-reject-dark-original.png)・[操作箇所](native-guides/native-rules-reject-dark-marked.png)
- light：[実画面](native-guides/native-rules-reject-320-light-original.png)・[操作箇所](native-guides/native-rules-reject-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-reject-320-dark-original.png)・[操作箇所](native-guides/native-rules-reject-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-warn-light-original.png)・[操作箇所](native-guides/native-rules-warn-light-marked.png)
- dark：[実画面](native-guides/native-rules-warn-dark-original.png)・[操作箇所](native-guides/native-rules-warn-dark-marked.png)
- light：[実画面](native-guides/native-rules-warn-320-light-original.png)・[操作箇所](native-guides/native-rules-warn-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-warn-320-dark-original.png)・[操作箇所](native-guides/native-rules-warn-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-number-light-original.png)・[操作箇所](native-guides/native-rules-number-light-marked.png)
- dark：[実画面](native-guides/native-rules-number-dark-original.png)・[操作箇所](native-guides/native-rules-number-dark-marked.png)
- light：[実画面](native-guides/native-rules-number-320-light-original.png)・[操作箇所](native-guides/native-rules-number-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-number-320-dark-original.png)・[操作箇所](native-guides/native-rules-number-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-date-light-original.png)・[操作箇所](native-guides/native-rules-date-light-marked.png)
- dark：[実画面](native-guides/native-rules-date-dark-original.png)・[操作箇所](native-guides/native-rules-date-dark-marked.png)
- light：[実画面](native-guides/native-rules-date-320-light-original.png)・[操作箇所](native-guides/native-rules-date-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-date-320-dark-original.png)・[操作箇所](native-guides/native-rules-date-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-length-light-original.png)・[操作箇所](native-guides/native-rules-length-light-marked.png)
- dark：[実画面](native-guides/native-rules-length-dark-original.png)・[操作箇所](native-guides/native-rules-length-dark-marked.png)
- light：[実画面](native-guides/native-rules-length-320-light-original.png)・[操作箇所](native-guides/native-rules-length-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-length-320-dark-original.png)・[操作箇所](native-guides/native-rules-length-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-formula-light-original.png)・[操作箇所](native-guides/native-rules-formula-light-marked.png)
- dark：[実画面](native-guides/native-rules-formula-dark-original.png)・[操作箇所](native-guides/native-rules-formula-dark-marked.png)
- light：[実画面](native-guides/native-rules-formula-320-light-original.png)・[操作箇所](native-guides/native-rules-formula-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-formula-320-dark-original.png)・[操作箇所](native-guides/native-rules-formula-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-list-light-original.png)・[操作箇所](native-guides/native-rules-list-light-marked.png)
- dark：[実画面](native-guides/native-rules-list-dark-original.png)・[操作箇所](native-guides/native-rules-list-dark-marked.png)
- light：[実画面](native-guides/native-rules-list-320-light-original.png)・[操作箇所](native-guides/native-rules-list-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-list-320-dark-original.png)・[操作箇所](native-guides/native-rules-list-320-dark-marked.png)
残存事項：両画面幅で全6種の一組ずつ成功/拒否、整数0/1/99/100/空欄、警告100、入力保持を確認。型・境界・原子性の全組合せは独立純試験。

## [UI-239](guide-traceability.md#ui-239)

対象：執筆する人
条件書式で値・重複・空欄・数式に応じた色、アイコン、データバーを確認できます。条件を外れると元書式へ戻ります。規則の順序を変更すると優先する表示も変わります。
隔離試験の観測点：rules-1280、rules-320
- light：[実画面](native-guides/native-rules-format-value-light-original.png)・[操作箇所](native-guides/native-rules-format-value-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-value-dark-original.png)・[操作箇所](native-guides/native-rules-format-value-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-value-320-light-original.png)・[操作箇所](native-guides/native-rules-format-value-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-value-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-value-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-base-light-original.png)・[操作箇所](native-guides/native-rules-format-base-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-base-dark-original.png)・[操作箇所](native-guides/native-rules-format-base-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-base-320-light-original.png)・[操作箇所](native-guides/native-rules-format-base-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-base-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-base-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-duplicate-light-original.png)・[操作箇所](native-guides/native-rules-format-duplicate-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-duplicate-dark-original.png)・[操作箇所](native-guides/native-rules-format-duplicate-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-duplicate-320-light-original.png)・[操作箇所](native-guides/native-rules-format-duplicate-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-duplicate-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-duplicate-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-blank-light-original.png)・[操作箇所](native-guides/native-rules-format-blank-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-blank-dark-original.png)・[操作箇所](native-guides/native-rules-format-blank-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-blank-320-light-original.png)・[操作箇所](native-guides/native-rules-format-blank-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-blank-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-blank-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-formula-light-original.png)・[操作箇所](native-guides/native-rules-format-formula-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-formula-dark-original.png)・[操作箇所](native-guides/native-rules-format-formula-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-formula-320-light-original.png)・[操作箇所](native-guides/native-rules-format-formula-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-formula-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-formula-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-order-light-original.png)・[操作箇所](native-guides/native-rules-format-order-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-order-dark-original.png)・[操作箇所](native-guides/native-rules-format-order-dark-marked.png)
- light：[実画面](native-guides/native-rules-format-order-320-light-original.png)・[操作箇所](native-guides/native-rules-format-order-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-format-order-320-dark-original.png)・[操作箇所](native-guides/native-rules-format-order-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-locked-light-original.png)・[操作箇所](native-guides/native-rules-locked-light-marked.png)
- dark：[実画面](native-guides/native-rules-locked-dark-original.png)・[操作箇所](native-guides/native-rules-locked-dark-marked.png)
- light：[実画面](native-guides/native-rules-locked-320-light-original.png)・[操作箇所](native-guides/native-rules-locked-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-locked-320-dark-original.png)・[操作箇所](native-guides/native-rules-locked-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-protected-paste-light-original.png)・[操作箇所](native-guides/native-rules-protected-paste-light-marked.png)
- dark：[実画面](native-guides/native-rules-protected-paste-dark-original.png)・[操作箇所](native-guides/native-rules-protected-paste-dark-marked.png)
- light：[実画面](native-guides/native-rules-protected-paste-320-light-original.png)・[操作箇所](native-guides/native-rules-protected-paste-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-protected-paste-320-dark-original.png)・[操作箇所](native-guides/native-rules-protected-paste-320-dark-marked.png)
残存事項：両画面幅で元色復帰、4種の条件書式、順序、保護中の編集・跨ぎ貼付・消去・置換の拒否と値保持を確認。

## [UI-240](guide-traceability.md#ui-240)

対象：執筆する人・閲覧する人
保護したセルを変更するときは解除対象を確認し、明示的に解除します。必要な編集後は再保護します。保存できないときは入力規則を訂正し、再読込・承認後の公開版を確認できます。
隔離試験の観測点：rules-1280、rules-320
- light：[実画面](native-guides/native-rules-unlock-confirm-light-original.png)・[操作箇所](native-guides/native-rules-unlock-confirm-light-marked.png)
- dark：[実画面](native-guides/native-rules-unlock-confirm-dark-original.png)・[操作箇所](native-guides/native-rules-unlock-confirm-dark-marked.png)
- light：[実画面](native-guides/native-rules-unlock-confirm-320-light-original.png)・[操作箇所](native-guides/native-rules-unlock-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-unlock-confirm-320-dark-original.png)・[操作箇所](native-guides/native-rules-unlock-confirm-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-unlocked-light-original.png)・[操作箇所](native-guides/native-rules-unlocked-light-marked.png)
- dark：[実画面](native-guides/native-rules-unlocked-dark-original.png)・[操作箇所](native-guides/native-rules-unlocked-dark-marked.png)
- light：[実画面](native-guides/native-rules-unlocked-320-light-original.png)・[操作箇所](native-guides/native-rules-unlocked-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-unlocked-320-dark-original.png)・[操作箇所](native-guides/native-rules-unlocked-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-relocked-light-original.png)・[操作箇所](native-guides/native-rules-relocked-light-marked.png)
- dark：[実画面](native-guides/native-rules-relocked-dark-original.png)・[操作箇所](native-guides/native-rules-relocked-dark-marked.png)
- light：[実画面](native-guides/native-rules-relocked-320-light-original.png)・[操作箇所](native-guides/native-rules-relocked-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-relocked-320-dark-original.png)・[操作箇所](native-guides/native-rules-relocked-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-save-refused-light-original.png)・[操作箇所](native-guides/native-rules-save-refused-light-marked.png)
- dark：[実画面](native-guides/native-rules-save-refused-dark-original.png)・[操作箇所](native-guides/native-rules-save-refused-dark-marked.png)
- light：[実画面](native-guides/native-rules-save-refused-320-light-original.png)・[操作箇所](native-guides/native-rules-save-refused-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-save-refused-320-dark-original.png)・[操作箇所](native-guides/native-rules-save-refused-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-reopened-light-original.png)・[操作箇所](native-guides/native-rules-reopened-light-marked.png)
- dark：[実画面](native-guides/native-rules-reopened-dark-original.png)・[操作箇所](native-guides/native-rules-reopened-dark-marked.png)
- light：[実画面](native-guides/native-rules-reopened-320-light-original.png)・[操作箇所](native-guides/native-rules-reopened-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-reopened-320-dark-original.png)・[操作箇所](native-guides/native-rules-reopened-320-dark-marked.png)
- light：[実画面](native-guides/native-rules-published-light-original.png)・[操作箇所](native-guides/native-rules-published-light-marked.png)
- dark：[実画面](native-guides/native-rules-published-dark-original.png)・[操作箇所](native-guides/native-rules-published-dark-marked.png)
- light：[実画面](native-guides/native-rules-published-320-light-original.png)・[操作箇所](native-guides/native-rules-published-320-light-marked.png)
- dark：[実画面](native-guides/native-rules-published-320-dark-original.png)・[操作箇所](native-guides/native-rules-published-320-dark-marked.png)
残存事項：両画面幅で解除確認の取消/確定、値297へ訂正・再保護、保存422の入力と旧版保持、警告へ訂正して保存/申請201、承認後の公開値と権限失効403を実HTTP照合。

## [UI-244](guide-traceability.md#ui-244)

対象：執筆する人
シート管理で追加・改名・複製・並べ替え・非表示・再表示・削除確認を行い、初期表示にするシートを指定します。
隔離試験の観測点：sheets-1280、sheets-320
- light：[実画面](native-guides/native-sheets-add-light-original.png)・[操作箇所](native-guides/native-sheets-add-light-marked.png)
- dark：[実画面](native-guides/native-sheets-add-dark-original.png)・[操作箇所](native-guides/native-sheets-add-dark-marked.png)
- light：[実画面](native-guides/native-sheets-add-320-light-original.png)・[操作箇所](native-guides/native-sheets-add-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-add-320-dark-original.png)・[操作箇所](native-guides/native-sheets-add-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reorder-light-original.png)・[操作箇所](native-guides/native-sheets-reorder-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reorder-dark-original.png)・[操作箇所](native-guides/native-sheets-reorder-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reorder-320-light-original.png)・[操作箇所](native-guides/native-sheets-reorder-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reorder-320-dark-original.png)・[操作箇所](native-guides/native-sheets-reorder-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-hidden-light-original.png)・[操作箇所](native-guides/native-sheets-hidden-light-marked.png)
- dark：[実画面](native-guides/native-sheets-hidden-dark-original.png)・[操作箇所](native-guides/native-sheets-hidden-dark-marked.png)
- light：[実画面](native-guides/native-sheets-hidden-320-light-original.png)・[操作箇所](native-guides/native-sheets-hidden-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-hidden-320-dark-original.png)・[操作箇所](native-guides/native-sheets-hidden-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-delete-confirm-light-original.png)・[操作箇所](native-guides/native-sheets-delete-confirm-light-marked.png)
- dark：[実画面](native-guides/native-sheets-delete-confirm-dark-original.png)・[操作箇所](native-guides/native-sheets-delete-confirm-dark-marked.png)
- light：[実画面](native-guides/native-sheets-delete-confirm-320-light-original.png)・[操作箇所](native-guides/native-sheets-delete-confirm-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-delete-confirm-320-dark-original.png)・[操作箇所](native-guides/native-sheets-delete-confirm-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-initial-light-original.png)・[操作箇所](native-guides/native-sheets-initial-light-marked.png)
- dark：[実画面](native-guides/native-sheets-initial-dark-original.png)・[操作箇所](native-guides/native-sheets-initial-dark-marked.png)
- light：[実画面](native-guides/native-sheets-initial-320-light-original.png)・[操作箇所](native-guides/native-sheets-initial-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-initial-320-dark-original.png)・[操作箇所](native-guides/native-sheets-initial-320-dark-marked.png)
残存事項：配置ID・削除履歴の負例は純モデル・HTTP境界で確認。

## [UI-245](guide-traceability.md#ui-245)

対象：執筆する人
数式バーから別シートのセルまたは名前付き範囲を指定し、確定します。元シートを改名・更新すると参照先と集計値が更新されます。
隔離試験の観測点：sheets-1280、sheets-320
- light：[実画面](native-guides/native-sheets-cell-reference-light-original.png)・[操作箇所](native-guides/native-sheets-cell-reference-light-marked.png)
- dark：[実画面](native-guides/native-sheets-cell-reference-dark-original.png)・[操作箇所](native-guides/native-sheets-cell-reference-dark-marked.png)
- light：[実画面](native-guides/native-sheets-cell-reference-320-light-original.png)・[操作箇所](native-guides/native-sheets-cell-reference-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-cell-reference-320-dark-original.png)・[操作箇所](native-guides/native-sheets-cell-reference-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-named-reference-light-original.png)・[操作箇所](native-guides/native-sheets-named-reference-light-marked.png)
- dark：[実画面](native-guides/native-sheets-named-reference-dark-original.png)・[操作箇所](native-guides/native-sheets-named-reference-dark-marked.png)
- light：[実画面](native-guides/native-sheets-named-reference-320-light-original.png)・[操作箇所](native-guides/native-sheets-named-reference-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-named-reference-320-dark-original.png)・[操作箇所](native-guides/native-sheets-named-reference-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-recalculated-light-original.png)・[操作箇所](native-guides/native-sheets-recalculated-light-marked.png)
- dark：[実画面](native-guides/native-sheets-recalculated-dark-original.png)・[操作箇所](native-guides/native-sheets-recalculated-dark-marked.png)
- light：[実画面](native-guides/native-sheets-recalculated-320-light-original.png)・[操作箇所](native-guides/native-sheets-recalculated-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-recalculated-320-dark-original.png)・[操作箇所](native-guides/native-sheets-recalculated-320-dark-marked.png)
残存事項：循環・旧形式の互換・資源上限は別純モデル。

## [UI-247](guide-traceability.md#ui-247)

対象：執筆する人
ピボットの集計元シートと範囲を指定し、集計を反映します。集計または明細をグラフの元として本文へ配置できます。参照中の集計元は削除できません。
隔離試験の観測点：sheets-1280、sheets-320
- light：[実画面](native-guides/native-sheets-pivot-error-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-error-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-error-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-error-dark-marked.png)
- light：[実画面](native-guides/native-sheets-pivot-error-320-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-error-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-error-320-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-error-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-pivot-preview-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-preview-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-preview-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-preview-dark-marked.png)
- light：[実画面](native-guides/native-sheets-pivot-preview-320-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-preview-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-preview-320-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-preview-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-source-refused-light-original.png)・[操作箇所](native-guides/native-sheets-source-refused-light-marked.png)
- dark：[実画面](native-guides/native-sheets-source-refused-dark-original.png)・[操作箇所](native-guides/native-sheets-source-refused-dark-marked.png)
- light：[実画面](native-guides/native-sheets-source-refused-320-light-original.png)・[操作箇所](native-guides/native-sheets-source-refused-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-source-refused-320-dark-original.png)・[操作箇所](native-guides/native-sheets-source-refused-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-pivot-chart-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-chart-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-chart-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-chart-dark-marked.png)
- light：[実画面](native-guides/native-sheets-pivot-chart-320-light-original.png)・[操作箇所](native-guides/native-sheets-pivot-chart-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-pivot-chart-320-dark-original.png)・[操作箇所](native-guides/native-sheets-pivot-chart-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-source-chart-light-original.png)・[操作箇所](native-guides/native-sheets-source-chart-light-marked.png)
- dark：[実画面](native-guides/native-sheets-source-chart-dark-original.png)・[操作箇所](native-guides/native-sheets-source-chart-dark-marked.png)
- light：[実画面](native-guides/native-sheets-source-chart-320-light-original.png)・[操作箇所](native-guides/native-sheets-source-chart-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-source-chart-320-dark-original.png)・[操作箇所](native-guides/native-sheets-source-chart-320-dark-marked.png)
残存事項：実グラフの系列数値と保存版の元シート・集計IDを照合。非表示シートに対する索引の拒否は受入試験。

## [UI-248](guide-traceability.md#ui-248)

対象：閲覧する人・執筆する人
承認された公開文書を開くと、指定した初期シートが表示されます。タブを切り替え、元シートの値やグラフの集計値を確認します。
隔離試験の観測点：sheets-1280、sheets-320
- light：[実画面](native-guides/native-sheets-reader-initial-light-original.png)・[操作箇所](native-guides/native-sheets-reader-initial-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-initial-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-initial-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reader-initial-320-light-original.png)・[操作箇所](native-guides/native-sheets-reader-initial-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-initial-320-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-initial-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reader-chart-light-original.png)・[操作箇所](native-guides/native-sheets-reader-chart-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-chart-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-chart-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reader-chart-320-light-original.png)・[操作箇所](native-guides/native-sheets-reader-chart-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-chart-320-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-chart-320-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reader-source-light-original.png)・[操作箇所](native-guides/native-sheets-reader-source-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-source-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-source-dark-marked.png)
- light：[実画面](native-guides/native-sheets-reader-source-320-light-original.png)・[操作箇所](native-guides/native-sheets-reader-source-320-light-marked.png)
- dark：[実画面](native-guides/native-sheets-reader-source-320-dark-original.png)・[操作箇所](native-guides/native-sheets-reader-source-320-dark-marked.png)
残存事項：承認前旧版、承認後の同一版、権限失効403を実HTTPで照合。

## [UI-253](guide-traceability.md#ui-253)

対象：執筆する人
CSVを選び、文字コードと区切り・見出し・列の型を指定してプレビューします。先頭ゼロの識別子と式に見える文字列を元の文字として確認できます。
隔離試験の観測点：import-1280、import-320
- light：[実画面](native-guides/native-import-utf8-light-original.png)・[操作箇所](native-guides/native-import-utf8-light-marked.png)
- dark：[実画面](native-guides/native-import-utf8-dark-original.png)・[操作箇所](native-guides/native-import-utf8-dark-marked.png)
- light：[実画面](native-guides/native-import-utf8-320-light-original.png)・[操作箇所](native-guides/native-import-utf8-320-light-marked.png)
- dark：[実画面](native-guides/native-import-utf8-320-dark-original.png)・[操作箇所](native-guides/native-import-utf8-320-dark-marked.png)
- light：[実画面](native-guides/native-import-cp932-light-original.png)・[操作箇所](native-guides/native-import-cp932-light-marked.png)
- dark：[実画面](native-guides/native-import-cp932-dark-original.png)・[操作箇所](native-guides/native-import-cp932-dark-marked.png)
- light：[実画面](native-guides/native-import-cp932-320-light-original.png)・[操作箇所](native-guides/native-import-cp932-320-light-marked.png)
- dark：[実画面](native-guides/native-import-cp932-320-dark-original.png)・[操作箇所](native-guides/native-import-cp932-320-dark-marked.png)
- light：[実画面](native-guides/native-import-csv-preview-light-original.png)・[操作箇所](native-guides/native-import-csv-preview-light-marked.png)
- dark：[実画面](native-guides/native-import-csv-preview-dark-original.png)・[操作箇所](native-guides/native-import-csv-preview-dark-marked.png)
- light：[実画面](native-guides/native-import-csv-preview-320-light-original.png)・[操作箇所](native-guides/native-import-csv-preview-320-light-marked.png)
- dark：[実画面](native-guides/native-import-csv-preview-320-dark-original.png)・[操作箇所](native-guides/native-import-csv-preview-320-dark-marked.png)
残存事項：両文字コードで取り込んだ表の全セルが一致。型・文字コード・区切り、データ範囲の負例は純モデル。

## [UI-254](guide-traceability.md#ui-254)

対象：執筆する人・閲覧する人
Excelのシートとセル範囲を選び、プレビューで数値・書式・数式を確認します。取り込めない内容を一覧で確認し、同意して新規表を作成します。承認後の公開表で同じ値を確認します。
隔離試験の観測点：import-1280、import-320
- light：[実画面](native-guides/native-import-other-sheet-light-original.png)・[操作箇所](native-guides/native-import-other-sheet-light-marked.png)
- dark：[実画面](native-guides/native-import-other-sheet-dark-original.png)・[操作箇所](native-guides/native-import-other-sheet-dark-marked.png)
- light：[実画面](native-guides/native-import-other-sheet-320-light-original.png)・[操作箇所](native-guides/native-import-other-sheet-320-light-marked.png)
- dark：[実画面](native-guides/native-import-other-sheet-320-dark-original.png)・[操作箇所](native-guides/native-import-other-sheet-320-dark-marked.png)
- light：[実画面](native-guides/native-import-xlsx-preview-light-original.png)・[操作箇所](native-guides/native-import-xlsx-preview-light-marked.png)
- dark：[実画面](native-guides/native-import-xlsx-preview-dark-original.png)・[操作箇所](native-guides/native-import-xlsx-preview-dark-marked.png)
- light：[実画面](native-guides/native-import-xlsx-preview-320-light-original.png)・[操作箇所](native-guides/native-import-xlsx-preview-320-light-marked.png)
- dark：[実画面](native-guides/native-import-xlsx-preview-320-dark-original.png)・[操作箇所](native-guides/native-import-xlsx-preview-320-dark-marked.png)
- light：[実画面](native-guides/native-import-loss-light-original.png)・[操作箇所](native-guides/native-import-loss-light-marked.png)
- dark：[実画面](native-guides/native-import-loss-dark-original.png)・[操作箇所](native-guides/native-import-loss-dark-marked.png)
- light：[実画面](native-guides/native-import-loss-320-light-original.png)・[操作箇所](native-guides/native-import-loss-320-light-marked.png)
- dark：[実画面](native-guides/native-import-loss-320-dark-original.png)・[操作箇所](native-guides/native-import-loss-320-dark-marked.png)
- light：[実画面](native-guides/native-import-applied-light-original.png)・[操作箇所](native-guides/native-import-applied-light-marked.png)
- dark：[実画面](native-guides/native-import-applied-dark-original.png)・[操作箇所](native-guides/native-import-applied-dark-marked.png)
- light：[実画面](native-guides/native-import-applied-320-light-original.png)・[操作箇所](native-guides/native-import-applied-320-light-marked.png)
- dark：[実画面](native-guides/native-import-applied-320-dark-original.png)・[操作箇所](native-guides/native-import-applied-320-dark-marked.png)
- light：[実画面](native-guides/native-import-reader-light-original.png)・[操作箇所](native-guides/native-import-reader-light-marked.png)
- dark：[実画面](native-guides/native-import-reader-dark-original.png)・[操作箇所](native-guides/native-import-reader-dark-marked.png)
- light：[実画面](native-guides/native-import-reader-320-light-original.png)・[操作箇所](native-guides/native-import-reader-320-light-marked.png)
- dark：[実画面](native-guides/native-import-reader-320-dark-original.png)・[操作箇所](native-guides/native-import-reader-320-dark-marked.png)
残存事項：合成XLSXの元ファイルと添付の不変性、保存版と承認前後の一致をHTTPで検査。

## [UI-255](guide-traceability.md#ui-255)

対象：執筆する人
破損したファイルの取り込みは拒否され、未対応内容の同意前には新しい表を作成しません。取り込みを取消しても、作業中の本文・表を保持します。
隔離試験の観測点：import-1280、import-320
- light：[実画面](native-guides/native-import-damaged-light-original.png)・[操作箇所](native-guides/native-import-damaged-light-marked.png)
- dark：[実画面](native-guides/native-import-damaged-dark-original.png)・[操作箇所](native-guides/native-import-damaged-dark-marked.png)
- light：[実画面](native-guides/native-import-damaged-320-light-original.png)・[操作箇所](native-guides/native-import-damaged-320-light-marked.png)
- dark：[実画面](native-guides/native-import-damaged-320-dark-original.png)・[操作箇所](native-guides/native-import-damaged-320-dark-marked.png)
- light：[実画面](native-guides/native-import-refused-light-original.png)・[操作箇所](native-guides/native-import-refused-light-marked.png)
- dark：[実画面](native-guides/native-import-refused-dark-original.png)・[操作箇所](native-guides/native-import-refused-dark-marked.png)
- light：[実画面](native-guides/native-import-refused-320-light-original.png)・[操作箇所](native-guides/native-import-refused-320-light-marked.png)
- dark：[実画面](native-guides/native-import-refused-320-dark-original.png)・[操作箇所](native-guides/native-import-refused-320-dark-marked.png)
- light：[実画面](native-guides/native-import-cancelled-light-original.png)・[操作箇所](native-guides/native-import-cancelled-light-marked.png)
- dark：[実画面](native-guides/native-import-cancelled-dark-original.png)・[操作箇所](native-guides/native-import-cancelled-dark-marked.png)
- light：[実画面](native-guides/native-import-cancelled-320-light-original.png)・[操作箇所](native-guides/native-import-cancelled-320-light-marked.png)
- dark：[実画面](native-guides/native-import-cancelled-320-dark-original.png)・[操作箇所](native-guides/native-import-cancelled-320-dark-marked.png)
残存事項：不正ZIP/XML・資源制限・マクロ・不正キャッシュ等の拒否は純モデルで網羅。画面は破損・同意拒否・取消の合成実試験。

## [UI-259](guide-traceability.md#ui-259)

対象：閲覧する人
公開文書で「表の出力・印刷」を開き、対象の表・シート・範囲・列を選択します。対象版と非表示箇所の除外、変換内容を確認します。以前の公開版や閲覧権限を失った場合は出力できません。
隔離試験の観測点：export-1280、export-320
- light：[実画面](native-guides/native-export-range-light-original.png)・[操作箇所](native-guides/native-export-range-light-marked.png)
- dark：[実画面](native-guides/native-export-range-dark-original.png)・[操作箇所](native-guides/native-export-range-dark-marked.png)
- light：[実画面](native-guides/native-export-range-320-light-original.png)・[操作箇所](native-guides/native-export-range-320-light-marked.png)
- dark：[実画面](native-guides/native-export-range-320-dark-original.png)・[操作箇所](native-guides/native-export-range-320-dark-marked.png)
- light：[実画面](native-guides/native-export-warnings-light-original.png)・[操作箇所](native-guides/native-export-warnings-light-marked.png)
- dark：[実画面](native-guides/native-export-warnings-dark-original.png)・[操作箇所](native-guides/native-export-warnings-dark-marked.png)
- light：[実画面](native-guides/native-export-warnings-320-light-original.png)・[操作箇所](native-guides/native-export-warnings-320-light-marked.png)
- dark：[実画面](native-guides/native-export-warnings-320-dark-original.png)・[操作箇所](native-guides/native-export-warnings-320-dark-marked.png)
- light：[実画面](native-guides/native-export-stale-light-original.png)・[操作箇所](native-guides/native-export-stale-light-marked.png)
- dark：[実画面](native-guides/native-export-stale-dark-original.png)・[操作箇所](native-guides/native-export-stale-dark-marked.png)
- light：[実画面](native-guides/native-export-stale-320-light-original.png)・[操作箇所](native-guides/native-export-stale-320-light-marked.png)
- dark：[実画面](native-guides/native-export-stale-320-dark-original.png)・[操作箇所](native-guides/native-export-stale-320-dark-marked.png)
- light：[実画面](native-guides/native-export-revoked-light-original.png)・[操作箇所](native-guides/native-export-revoked-light-marked.png)
- dark：[実画面](native-guides/native-export-revoked-dark-original.png)・[操作箇所](native-guides/native-export-revoked-dark-marked.png)
- light：[実画面](native-guides/native-export-revoked-320-light-original.png)・[操作箇所](native-guides/native-export-revoked-320-light-marked.png)
- dark：[実画面](native-guides/native-export-revoked-320-dark-original.png)・[操作箇所](native-guides/native-export-revoked-320-dark-marked.png)
残存事項：出力前に指定版をno-storeで再取得し、一致する公開版と権限を照合。旧版・権限失効後は出力0件。

## [UI-260](guide-traceability.md#ui-260)

対象：閲覧する人
変換内容に同意してExcelまたはCSVを取得します。CSVの文字コード・区切りと、Excelの数式を式または値として扱うかを選択できます。
隔離試験の観測点：export-1280、export-320
- light：[実画面](native-guides/native-export-consent-required-light-original.png)・[操作箇所](native-guides/native-export-consent-required-light-marked.png)
- dark：[実画面](native-guides/native-export-consent-required-dark-original.png)・[操作箇所](native-guides/native-export-consent-required-dark-marked.png)
- light：[実画面](native-guides/native-export-consent-required-320-light-original.png)・[操作箇所](native-guides/native-export-consent-required-320-light-marked.png)
- dark：[実画面](native-guides/native-export-consent-required-320-dark-original.png)・[操作箇所](native-guides/native-export-consent-required-320-dark-marked.png)
- light：[実画面](native-guides/native-export-excel-light-original.png)・[操作箇所](native-guides/native-export-excel-light-marked.png)
- dark：[実画面](native-guides/native-export-excel-dark-original.png)・[操作箇所](native-guides/native-export-excel-dark-marked.png)
- light：[実画面](native-guides/native-export-excel-320-light-original.png)・[操作箇所](native-guides/native-export-excel-320-light-marked.png)
- dark：[実画面](native-guides/native-export-excel-320-dark-original.png)・[操作箇所](native-guides/native-export-excel-320-dark-marked.png)
- light：[実画面](native-guides/native-export-csv-light-original.png)・[操作箇所](native-guides/native-export-csv-light-marked.png)
- dark：[実画面](native-guides/native-export-csv-dark-original.png)・[操作箇所](native-guides/native-export-csv-dark-marked.png)
- light：[実画面](native-guides/native-export-csv-320-light-original.png)・[操作箇所](native-guides/native-export-csv-320-light-marked.png)
- dark：[実画面](native-guides/native-export-csv-320-dark-original.png)・[操作箇所](native-guides/native-export-csv-320-dark-marked.png)
- light：[実画面](native-guides/native-export-cp932-light-original.png)・[操作箇所](native-guides/native-export-cp932-light-marked.png)
- dark：[実画面](native-guides/native-export-cp932-dark-original.png)・[操作箇所](native-guides/native-export-cp932-dark-marked.png)
- light：[実画面](native-guides/native-export-cp932-320-light-original.png)・[操作箇所](native-guides/native-export-cp932-320-light-marked.png)
- dark：[実画面](native-guides/native-export-cp932-320-dark-original.png)・[操作箇所](native-guides/native-export-cp932-320-dark-marked.png)
- light：[実画面](native-guides/native-export-value-light-original.png)・[操作箇所](native-guides/native-export-value-light-marked.png)
- dark：[実画面](native-guides/native-export-value-dark-original.png)・[操作箇所](native-guides/native-export-value-dark-marked.png)
- light：[実画面](native-guides/native-export-value-320-light-original.png)・[操作箇所](native-guides/native-export-value-320-light-marked.png)
- dark：[実画面](native-guides/native-export-value-320-dark-original.png)・[操作箇所](native-guides/native-export-value-320-dark-marked.png)
残存事項：実ダウンロードのExcel XML・CSVバイトで結合・書式・型・CSV式注入防止・非表示除外を検査。OSの保存先への書込み完了とは区別。

## [UI-261](guide-traceability.md#ui-261)

対象：閲覧する人
ピボットおよびグラフを対象範囲に含めてプレビューし、グラフ画像を取得します。
隔離試験の観測点：export-1280、export-320
- light：[実画面](native-guides/native-export-chart-light-original.png)・[操作箇所](native-guides/native-export-chart-light-marked.png)
- dark：[実画面](native-guides/native-export-chart-dark-original.png)・[操作箇所](native-guides/native-export-chart-dark-marked.png)
- light：[実画面](native-guides/native-export-chart-320-light-original.png)・[操作箇所](native-guides/native-export-chart-320-light-marked.png)
- dark：[実画面](native-guides/native-export-chart-320-dark-original.png)・[操作箇所](native-guides/native-export-chart-320-dark-marked.png)
- light：[実画面](native-guides/native-export-chart-download-light-original.png)・[操作箇所](native-guides/native-export-chart-download-light-marked.png)
- dark：[実画面](native-guides/native-export-chart-download-dark-original.png)・[操作箇所](native-guides/native-export-chart-download-dark-marked.png)
- light：[実画面](native-guides/native-export-chart-download-320-light-original.png)・[操作箇所](native-guides/native-export-chart-download-320-light-marked.png)
- dark：[実画面](native-guides/native-export-chart-download-320-dark-original.png)・[操作箇所](native-guides/native-export-chart-download-320-dark-marked.png)
残存事項：実SVG画像ZIP・集計値3500と印刷の図表を確認。

## [UI-262](guide-traceability.md#ui-262)

対象：閲覧する人
用紙・方向・余白・改ページ・見出しなどを指定し、印刷プレビューを確認してPDFへ進みます。 部分強調がある表は、元の文字列や数式結果を混同しない印刷表示も確認します。
隔離試験の観測点：export-1280、export-320、emphasis-1280、emphasis-320
- light：[実画面](native-guides/native-export-print-light-original.png)・[操作箇所](native-guides/native-export-print-light-marked.png)
- dark：[実画面](native-guides/native-export-print-dark-original.png)・[操作箇所](native-guides/native-export-print-dark-marked.png)
- light：[実画面](native-guides/native-export-print-320-light-original.png)・[操作箇所](native-guides/native-export-print-320-light-marked.png)
- dark：[実画面](native-guides/native-export-print-320-dark-original.png)・[操作箇所](native-guides/native-export-print-320-dark-marked.png)
- light：[実画面](native-guides/emphasis-print-preview-1280-light-original.png)・[操作箇所](native-guides/emphasis-print-preview-1280-light-marked.png)
- dark：[実画面](native-guides/emphasis-print-preview-1280-dark-original.png)・[操作箇所](native-guides/emphasis-print-preview-1280-dark-marked.png)
- light：[実画面](native-guides/emphasis-print-preview-320-light-original.png)・[操作箇所](native-guides/emphasis-print-preview-320-light-marked.png)
- dark：[実画面](native-guides/emphasis-print-preview-320-dark-original.png)・[操作箇所](native-guides/emphasis-print-preview-320-dark-marked.png)
残存事項：実Chromium PDFと独立抽出テキストで改ページ・反復見出し・末尾・結合・グラフ集計・非表示除外を検査し、両幅の原本を保全。 Markdown強調を含む表の両幅実PDFと原文文字列の別表示も検査。

## [UI-266](guide-traceability.md#ui-266)

対象：執筆する人
大きな表は行列数と保存容量の範囲で作業します。計算待ちの入力を中断しても入力欄と元セルを保持し、待機中に変更した入力を勝手に確定しません。関連グラフの更新プレビューで依存した値を確認します。
隔離試験の観測点：perf-1280、perf-768
- light：[実画面](native-guides/native-perf-capacity-light-original.png)・[操作箇所](native-guides/native-perf-capacity-light-marked.png)
- dark：[実画面](native-guides/native-perf-capacity-dark-original.png)・[操作箇所](native-guides/native-perf-capacity-dark-marked.png)
- light：[実画面](native-guides/native-perf-capacity-768-light-original.png)・[操作箇所](native-guides/native-perf-capacity-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-capacity-768-dark-original.png)・[操作箇所](native-guides/native-perf-capacity-768-dark-marked.png)
- light：[実画面](native-guides/native-perf-cancel-light-original.png)・[操作箇所](native-guides/native-perf-cancel-light-marked.png)
- dark：[実画面](native-guides/native-perf-cancel-dark-original.png)・[操作箇所](native-guides/native-perf-cancel-dark-marked.png)
- light：[実画面](native-guides/native-perf-cancel-768-light-original.png)・[操作箇所](native-guides/native-perf-cancel-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-cancel-768-dark-original.png)・[操作箇所](native-guides/native-perf-cancel-768-dark-marked.png)
- light：[実画面](native-guides/native-perf-changed-light-original.png)・[操作箇所](native-guides/native-perf-changed-light-marked.png)
- dark：[実画面](native-guides/native-perf-changed-dark-original.png)・[操作箇所](native-guides/native-perf-changed-dark-marked.png)
- light：[実画面](native-guides/native-perf-changed-768-light-original.png)・[操作箇所](native-guides/native-perf-changed-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-changed-768-dark-original.png)・[操作箇所](native-guides/native-perf-changed-768-dark-marked.png)
- light：[実画面](native-guides/native-perf-derived-light-original.png)・[操作箇所](native-guides/native-perf-derived-light-marked.png)
- dark：[実画面](native-guides/native-perf-derived-dark-original.png)・[操作箇所](native-guides/native-perf-derived-dark-marked.png)
- light：[実画面](native-guides/native-perf-derived-768-light-original.png)・[操作箇所](native-guides/native-perf-derived-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-derived-768-dark-original.png)・[操作箇所](native-guides/native-perf-derived-768-dark-marked.png)
残存事項：空欄を含む1,000行×20列、実セル3,000個で測定。各幅30回の入力と集計・グラフ更新を別証跡に残す。タブレット相当幅はエミュレーション。

## [UI-272](guide-traceability.md#ui-272)

対象：執筆する人
下書き保存の応答を確認できない場合、入力を残したまま再試行できます。前回の保存が確定済みなら世代を重ねず同じ結果を取得します。保存中に変更した新しい入力は未保存として残るため、もう一度保存します。
隔離試験の観測点：perf-1280、perf-768
- light：[実画面](native-guides/native-perf-save-failure-light-original.png)・[操作箇所](native-guides/native-perf-save-failure-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-failure-dark-original.png)・[操作箇所](native-guides/native-perf-save-failure-dark-marked.png)
- light：[実画面](native-guides/native-perf-save-failure-768-light-original.png)・[操作箇所](native-guides/native-perf-save-failure-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-failure-768-dark-original.png)・[操作箇所](native-guides/native-perf-save-failure-768-dark-marked.png)
- light：[実画面](native-guides/native-perf-save-retry-light-original.png)・[操作箇所](native-guides/native-perf-save-retry-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-retry-dark-original.png)・[操作箇所](native-guides/native-perf-save-retry-dark-marked.png)
- light：[実画面](native-guides/native-perf-save-retry-768-light-original.png)・[操作箇所](native-guides/native-perf-save-retry-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-retry-768-dark-original.png)・[操作箇所](native-guides/native-perf-save-retry-768-dark-marked.png)
- light：[実画面](native-guides/native-perf-save-concurrent-light-original.png)・[操作箇所](native-guides/native-perf-save-concurrent-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-concurrent-dark-original.png)・[操作箇所](native-guides/native-perf-save-concurrent-dark-marked.png)
- light：[実画面](native-guides/native-perf-save-concurrent-768-light-original.png)・[操作箇所](native-guides/native-perf-save-concurrent-768-light-marked.png)
- dark：[実画面](native-guides/native-perf-save-concurrent-768-dark-original.png)・[操作箇所](native-guides/native-perf-save-concurrent-768-dark-marked.png)
残存事項：未送信・確定後応答消失・応答破損・不正と正常再送を同一IDの実HTTPで確認し、確定世代と公開済み旧版が保たれる。

## [UI-278](guide-traceability.md#ui-278)

対象：執筆する人
旅費明細のMarkdown表から表計算へ変換し、数量×単価の式をコピーして金額欄を作ります。罫線と結合で表題を整え、部署×月のピボットと棒グラフを作ります。PC操作と狭幅タッチ・IMEの入力条件を区別します。
隔離試験の観測点：travel-parent、travel-independent
- light：[実画面](native-guides/travel-parent-markdown-convert-light-original.png)・[操作箇所](native-guides/travel-parent-markdown-convert-light-marked.png)
- dark：[実画面](native-guides/travel-parent-markdown-convert-dark-original.png)・[操作箇所](native-guides/travel-parent-markdown-convert-dark-marked.png)
- light：[実画面](native-guides/travel-parent-formula-copy-light-original.png)・[操作箇所](native-guides/travel-parent-formula-copy-light-marked.png)
- dark：[実画面](native-guides/travel-parent-formula-copy-dark-original.png)・[操作箇所](native-guides/travel-parent-formula-copy-dark-marked.png)
- light：[実画面](native-guides/travel-parent-borders-light-original.png)・[操作箇所](native-guides/travel-parent-borders-light-marked.png)
- dark：[実画面](native-guides/travel-parent-borders-dark-original.png)・[操作箇所](native-guides/travel-parent-borders-dark-marked.png)
- light：[実画面](native-guides/travel-parent-merge-title-light-original.png)・[操作箇所](native-guides/travel-parent-merge-title-light-marked.png)
- dark：[実画面](native-guides/travel-parent-merge-title-dark-original.png)・[操作箇所](native-guides/travel-parent-merge-title-dark-marked.png)
- light：[実画面](native-guides/travel-parent-pivot-preview-light-original.png)・[操作箇所](native-guides/travel-parent-pivot-preview-light-marked.png)
- dark：[実画面](native-guides/travel-parent-pivot-preview-dark-original.png)・[操作箇所](native-guides/travel-parent-pivot-preview-dark-marked.png)
- light：[実画面](native-guides/travel-parent-chart-preview-light-original.png)・[操作箇所](native-guides/travel-parent-chart-preview-light-marked.png)
- dark：[実画面](native-guides/travel-parent-chart-preview-dark-original.png)・[操作箇所](native-guides/travel-parent-chart-preview-dark-marked.png)
- light：[実画面](native-guides/travel-parent-personal-draft-light-original.png)・[操作箇所](native-guides/travel-parent-personal-draft-light-marked.png)
- dark：[実画面](native-guides/travel-parent-personal-draft-dark-original.png)・[操作箇所](native-guides/travel-parent-personal-draft-dark-marked.png)
- light：[実画面](native-guides/travel-parent-pc-focus-light-original.png)・[操作箇所](native-guides/travel-parent-pc-focus-light-marked.png)
- dark：[実画面](native-guides/travel-parent-pc-focus-dark-original.png)・[操作箇所](native-guides/travel-parent-pc-focus-dark-marked.png)
- light：[実画面](native-guides/travel-independent-markdown-convert-light-original.png)・[操作箇所](native-guides/travel-independent-markdown-convert-light-marked.png)
- dark：[実画面](native-guides/travel-independent-markdown-convert-dark-original.png)・[操作箇所](native-guides/travel-independent-markdown-convert-dark-marked.png)
- light：[実画面](native-guides/travel-independent-formula-copy-light-original.png)・[操作箇所](native-guides/travel-independent-formula-copy-light-marked.png)
- dark：[実画面](native-guides/travel-independent-formula-copy-dark-original.png)・[操作箇所](native-guides/travel-independent-formula-copy-dark-marked.png)
- light：[実画面](native-guides/travel-independent-borders-light-original.png)・[操作箇所](native-guides/travel-independent-borders-light-marked.png)
- dark：[実画面](native-guides/travel-independent-borders-dark-original.png)・[操作箇所](native-guides/travel-independent-borders-dark-marked.png)
- light：[実画面](native-guides/travel-independent-merge-title-light-original.png)・[操作箇所](native-guides/travel-independent-merge-title-light-marked.png)
- dark：[実画面](native-guides/travel-independent-merge-title-dark-original.png)・[操作箇所](native-guides/travel-independent-merge-title-dark-marked.png)
- light：[実画面](native-guides/travel-independent-pivot-preview-light-original.png)・[操作箇所](native-guides/travel-independent-pivot-preview-light-marked.png)
- dark：[実画面](native-guides/travel-independent-pivot-preview-dark-original.png)・[操作箇所](native-guides/travel-independent-pivot-preview-dark-marked.png)
- light：[実画面](native-guides/travel-independent-chart-preview-light-original.png)・[操作箇所](native-guides/travel-independent-chart-preview-light-marked.png)
- dark：[実画面](native-guides/travel-independent-chart-preview-dark-original.png)・[操作箇所](native-guides/travel-independent-chart-preview-dark-marked.png)
- light：[実画面](native-guides/travel-independent-personal-draft-light-original.png)・[操作箇所](native-guides/travel-independent-personal-draft-light-marked.png)
- dark：[実画面](native-guides/travel-independent-personal-draft-dark-original.png)・[操作箇所](native-guides/travel-independent-personal-draft-dark-marked.png)
- light：[実画面](native-guides/travel-independent-touch-ime-light-original.png)・[操作箇所](native-guides/travel-independent-touch-ime-light-marked.png)
- dark：[実画面](native-guides/travel-independent-touch-ime-dark-original.png)・[操作箇所](native-guides/travel-independent-touch-ime-dark-marked.png)
残存事項：独立2明細・各3計算式、PCとChromiumの狭幅タッチ模擬。物理端末での実測ではない。

## [UI-280](guide-traceability.md#ui-280)

対象：執筆する人・承認する人・閲覧する人
申請した旅費明細を承認して公開し、数量を変更して再申請します。承認前および差戻し後は旧版を維持します。再申請の差分で金額・集計・グラフを確認して承認し、旧版を履歴から確認します。 閲覧権限のある最新版を検索し、AI回答の引用から明細E4を開きます。総計を検索し、検索結果とAI回答の両方から同じ公開版の総計D9を開いて金額を確認します。別の文書では即時公開も行えます。閲覧権限を失うと、元の表と引用の取得はできません。
隔離試験の観測点：travel-parent、travel-independent
- light：[実画面](native-guides/travel-parent-initial-published-light-original.png)・[操作箇所](native-guides/travel-parent-initial-published-light-marked.png)
- dark：[実画面](native-guides/travel-parent-initial-published-dark-original.png)・[操作箇所](native-guides/travel-parent-initial-published-dark-marked.png)
- light：[実画面](native-guides/travel-parent-pending-old-light-original.png)・[操作箇所](native-guides/travel-parent-pending-old-light-marked.png)
- dark：[実画面](native-guides/travel-parent-pending-old-dark-original.png)・[操作箇所](native-guides/travel-parent-pending-old-dark-marked.png)
- light：[実画面](native-guides/travel-parent-reject-diff-light-original.png)・[操作箇所](native-guides/travel-parent-reject-diff-light-marked.png)
- dark：[実画面](native-guides/travel-parent-reject-diff-dark-original.png)・[操作箇所](native-guides/travel-parent-reject-diff-dark-marked.png)
- light：[実画面](native-guides/travel-parent-rejected-old-light-original.png)・[操作箇所](native-guides/travel-parent-rejected-old-light-marked.png)
- dark：[実画面](native-guides/travel-parent-rejected-old-dark-original.png)・[操作箇所](native-guides/travel-parent-rejected-old-dark-marked.png)
- light：[実画面](native-guides/travel-parent-approve-diff-light-original.png)・[操作箇所](native-guides/travel-parent-approve-diff-light-marked.png)
- dark：[実画面](native-guides/travel-parent-approve-diff-dark-original.png)・[操作箇所](native-guides/travel-parent-approve-diff-dark-marked.png)
- light：[実画面](native-guides/travel-parent-updated-published-light-original.png)・[操作箇所](native-guides/travel-parent-updated-published-light-marked.png)
- dark：[実画面](native-guides/travel-parent-updated-published-dark-original.png)・[操作箇所](native-guides/travel-parent-updated-published-dark-marked.png)
- light：[実画面](native-guides/travel-parent-old-archive-light-original.png)・[操作箇所](native-guides/travel-parent-old-archive-light-marked.png)
- dark：[実画面](native-guides/travel-parent-old-archive-dark-original.png)・[操作箇所](native-guides/travel-parent-old-archive-dark-marked.png)
- light：[実画面](native-guides/travel-independent-initial-published-light-original.png)・[操作箇所](native-guides/travel-independent-initial-published-light-marked.png)
- dark：[実画面](native-guides/travel-independent-initial-published-dark-original.png)・[操作箇所](native-guides/travel-independent-initial-published-dark-marked.png)
- light：[実画面](native-guides/travel-independent-pending-old-light-original.png)・[操作箇所](native-guides/travel-independent-pending-old-light-marked.png)
- dark：[実画面](native-guides/travel-independent-pending-old-dark-original.png)・[操作箇所](native-guides/travel-independent-pending-old-dark-marked.png)
- light：[実画面](native-guides/travel-independent-reject-diff-light-original.png)・[操作箇所](native-guides/travel-independent-reject-diff-light-marked.png)
- dark：[実画面](native-guides/travel-independent-reject-diff-dark-original.png)・[操作箇所](native-guides/travel-independent-reject-diff-dark-marked.png)
- light：[実画面](native-guides/travel-independent-rejected-old-light-original.png)・[操作箇所](native-guides/travel-independent-rejected-old-light-marked.png)
- dark：[実画面](native-guides/travel-independent-rejected-old-dark-original.png)・[操作箇所](native-guides/travel-independent-rejected-old-dark-marked.png)
- light：[実画面](native-guides/travel-independent-approve-diff-light-original.png)・[操作箇所](native-guides/travel-independent-approve-diff-light-marked.png)
- dark：[実画面](native-guides/travel-independent-approve-diff-dark-original.png)・[操作箇所](native-guides/travel-independent-approve-diff-dark-marked.png)
- light：[実画面](native-guides/travel-independent-updated-published-light-original.png)・[操作箇所](native-guides/travel-independent-updated-published-light-marked.png)
- dark：[実画面](native-guides/travel-independent-updated-published-dark-original.png)・[操作箇所](native-guides/travel-independent-updated-published-dark-marked.png)
- light：[実画面](native-guides/travel-independent-old-archive-light-original.png)・[操作箇所](native-guides/travel-independent-old-archive-light-marked.png)
- dark：[実画面](native-guides/travel-independent-old-archive-dark-original.png)・[操作箇所](native-guides/travel-independent-old-archive-dark-marked.png)
- light：[実画面](native-guides/travel-parent-search-current-light-original.png)・[操作箇所](native-guides/travel-parent-search-current-light-marked.png)
- dark：[実画面](native-guides/travel-parent-search-current-dark-original.png)・[操作箇所](native-guides/travel-parent-search-current-dark-marked.png)
- light：[実画面](native-guides/travel-parent-exact-citation-light-original.png)・[操作箇所](native-guides/travel-parent-exact-citation-light-marked.png)
- dark：[実画面](native-guides/travel-parent-exact-citation-dark-original.png)・[操作箇所](native-guides/travel-parent-exact-citation-dark-marked.png)
- light：[実画面](native-guides/travel-parent-pivot-citation-light-original.png)・[操作箇所](native-guides/travel-parent-pivot-citation-light-marked.png)
- dark：[実画面](native-guides/travel-parent-pivot-citation-dark-original.png)・[操作箇所](native-guides/travel-parent-pivot-citation-dark-marked.png)
- light：[実画面](native-guides/travel-parent-pivot-search-light-original.png)・[操作箇所](native-guides/travel-parent-pivot-search-light-marked.png)
- dark：[実画面](native-guides/travel-parent-pivot-search-dark-original.png)・[操作箇所](native-guides/travel-parent-pivot-search-dark-marked.png)
- light：[実画面](native-guides/travel-parent-immediate-published-light-original.png)・[操作箇所](native-guides/travel-parent-immediate-published-light-marked.png)
- dark：[実画面](native-guides/travel-parent-immediate-published-dark-original.png)・[操作箇所](native-guides/travel-parent-immediate-published-dark-marked.png)
- light：[実画面](native-guides/travel-independent-search-current-light-original.png)・[操作箇所](native-guides/travel-independent-search-current-light-marked.png)
- dark：[実画面](native-guides/travel-independent-search-current-dark-original.png)・[操作箇所](native-guides/travel-independent-search-current-dark-marked.png)
- light：[実画面](native-guides/travel-independent-exact-citation-light-original.png)・[操作箇所](native-guides/travel-independent-exact-citation-light-marked.png)
- dark：[実画面](native-guides/travel-independent-exact-citation-dark-original.png)・[操作箇所](native-guides/travel-independent-exact-citation-dark-marked.png)
- light：[実画面](native-guides/travel-independent-pivot-citation-light-original.png)・[操作箇所](native-guides/travel-independent-pivot-citation-light-marked.png)
- dark：[実画面](native-guides/travel-independent-pivot-citation-dark-original.png)・[操作箇所](native-guides/travel-independent-pivot-citation-dark-marked.png)
- light：[実画面](native-guides/travel-independent-pivot-search-light-original.png)・[操作箇所](native-guides/travel-independent-pivot-search-light-marked.png)
- dark：[実画面](native-guides/travel-independent-pivot-search-dark-original.png)・[操作箇所](native-guides/travel-independent-pivot-search-dark-marked.png)
- light：[実画面](native-guides/travel-independent-immediate-published-light-original.png)・[操作箇所](native-guides/travel-independent-immediate-published-light-marked.png)
- dark：[実画面](native-guides/travel-independent-immediate-published-dark-original.png)・[操作箇所](native-guides/travel-independent-immediate-published-dark-marked.png)
残存事項：実HTTPの保存版・旧版・差戻し中・承認済み新版と閲覧描画の値を独立期待式で照合。 検索・AI引用・即時公開・失効は実HTTPの版と対象セル、403/404で確認。

## [UI-281](guide-traceability.md#ui-281)

対象：執筆する人・読む人
整形編集中も公開後も、表の『次のページ』『末尾へ』で目的の行を開けます。矢印キーで選択を隣のページへ移し、先頭へ戻るときは『先頭へ』を押します。
隔離試験の観測点：perf-1280、perf-768
- light：[実画面](native-guides/native-pages-editor-light-original.png)・[操作箇所](native-guides/native-pages-editor-light-marked.png)
- dark：[実画面](native-guides/native-pages-editor-dark-original.png)・[操作箇所](native-guides/native-pages-editor-dark-marked.png)
- light：[実画面](native-guides/native-pages-reader-light-original.png)・[操作箇所](native-guides/native-pages-reader-light-marked.png)
- dark：[実画面](native-guides/native-pages-reader-dark-original.png)・[操作箇所](native-guides/native-pages-reader-dark-marked.png)
- light：[実画面](native-guides/native-pages-editor-768-light-original.png)・[操作箇所](native-guides/native-pages-editor-768-light-marked.png)
- dark：[実画面](native-guides/native-pages-editor-768-dark-original.png)・[操作箇所](native-guides/native-pages-editor-768-dark-marked.png)
- light：[実画面](native-guides/native-pages-reader-768-light-original.png)・[操作箇所](native-guides/native-pages-reader-768-light-marked.png)
- dark：[実画面](native-guides/native-pages-reader-768-dark-original.png)・[操作箇所](native-guides/native-pages-reader-768-dark-marked.png)
残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。

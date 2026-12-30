# 品質ゲートの運用

基準版 [9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d](https://github.com/tsuji-tomonori/fumitsugi/commit/9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d)。運用責任者 tsuji-tomonori。

| タスク | 導入判定 | 正本 | 確認方法 |
|---|---|---|---|
| T01 導入範囲 | 既存 | [.github/workflows/deploy.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/.github/workflows/deploy.yml) | main → 東京リージョンのFumitsugi。運用責任者 tsuji-tomonori |
| T02 主要要求 | 新設 | [packages/tools/ci/registry.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/registry.py) | 要求・条件IDは固定。廃止時は値をnullにしてIDを予約し、廃止理由・代替検証を記載 |
| T03 PR完了条件 | 流用 | [.github/pull_request_template.md](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/.github/pull_request_template.md) | 受入変更理由、互換性、配備・切り戻し、実測を記載 |
| T04 配置と依存 | 流用 | [tests/architecture/test_dependencies.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_dependencies.py) | 配置と依存方向を検査。既存配布単位を維持 |
| T05 構造規約 | 新設 | [packages/tools/ci/gates.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/gates.py) | 配置・禁止依存・未登録のパッケージを拒否 |
| T06 双方向参照 | 新設 | [packages/tools/ci/objectives.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/objectives.py) | 要件→条件→検査、公開操作→要件を照合 |
| T07 形式化 | 流用 | [tests/formal](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/formal) | 公開・閲覧承認は有限の操作列、三値判定はLeanの定理で検証 |
| T08 モデル再生 | 新設 | [packages/tools/testing/publication_replay.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/testing/publication_replay.py) | QuintとWikiで同一列を再生し、DBと通知の結果も確認 |
| T09 テスト層 | 流用 | [tests](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests) | 判定・DB結合・HTTP契約・ブラウザーの実測を記録 |
| T10 品質下限 | 流用 | [pyproject.toml](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/pyproject.toml) | 基準版で4パッケージがC0 90/C1 85を超えたため維持。UIと配備はブラウザー・CDKで観測 |
| T11 設計書 | 新設 | [packages/tools/ci/design_check.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/design_check.py) | 空の出力先から再生成。項目・本文・余剰ファイルを比較 |
| T12 PR必須検査 | 新設 | [.github/workflows/check.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/.github/workflows/check.yml) | 全変更種別で完全な受入を要求。失敗・中断・未実行を拒否 |
| T13 受入証跡 | 新設 | [packages/tools/testing/condition_results.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/testing/condition_results.py) | 条件IDから各観測と元runへ逆引き |
| T14 履歴保存 | 流用 | [packages/tools/ci/publish_evidence.sh](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/publish_evidence.sh) | mainで全件再取得。push専用ジョブでevidenceに追記し無期限保持 |
| T15 配備・回復 | 流用 | [.github/workflows/deploy.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/.github/workflows/deploy.yml) | 実サイトのSHA・CloudFront・Cognito認証開始を確認 |
| T16 必須化 | 流用 | [.github/workflows/check.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/.github/workflows/check.yml) | 既存の保護対象testに集約。試運転の許容時間は既存配備前検証の35分 |
| T17 引き継ぎ | 新設 | [packages/tools/ci/rollout.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/tools/ci/rollout.py) | 実行者は証跡・配備・復旧を下記の順で読み戻す |

[導入前の証跡](https://github.com/tsuji-tomonori/fumitsugi/tree/evidence/commits/9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d)。[直前の正常PR検査](https://github.com/tsuji-tomonori/fumitsugi/actions/runs/46905203779)は129秒。[試運転PR](https://github.com/tsuji-tomonori/fumitsugi/pull/11)・[理由欠落を拒否した実行](https://github.com/tsuji-tomonori/fumitsugi/actions/runs/47011451877)。[全ゲートの故障試験](https://github.com/tsuji-tomonori/fumitsugi/pull/12)。[有効なmain保護](https://github.com/tsuji-tomonori/fumitsugi/rules/28284033)はGitHub Actionsのtestを必須とする。

## ゲート

- G1　references
- G2　architecture
- G3　quint, lean, replay
- G4　quality, acceptance, distribution-capture, distribution-guides, distribution-core, native-browser, distribution, scale
- G5　reports, native-pyodide-unit, native-coverage-a, native-coverage-b, native-coverage-c, native-coverage
- G6　Verifyのpublish、Deploy to AWSのdeploy、releaseの全件成功

## 配置

- agent　検索・埋め込み・根拠抽出。配置 src
- backend　API・認可・承認・非同期処理。配置 src
- database　永続化・移行・排他制御。配置 src
- frontend　利用者の画面と操作案内。配置 src, public
- infra　CDK・配備・ロールバック。配置 app.py, approval_graph_floor.py
- model　規程の判定・推論。配置 src, encoder
- tools　配布・検査・証跡生成。配置 ci, testing, vendor

## テスト層と対象パッケージ

| 検査 | 層 | 対象 |
|---|---|---|
| [tests/test_office_evidence.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_evidence.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_capacity.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_capacity.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_merge.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_merge.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_form.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_form.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_editing.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_editing.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_sources.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_sources.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_media.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_media.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_word_table.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_word_table.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_outline.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_outline.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_sections.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_sections.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_japanese.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_japanese.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_typography.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_typography.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_document.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_document.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_analysis.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_analysis.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_data.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_data.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_print.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_print.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_charts.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_charts.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_pivot.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_pivot.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_tables.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_tables.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_rules.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_rules.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_formula.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_formula.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_workbook.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_workbook.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_versions.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_versions.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_review.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_review.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_office_package.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_office_package.py) | Officeの編集・版・互換性 | model, backend, frontend |
| [tests/test_api.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_api.py) | HTTP結合 | backend, agent, database |
| [tests/test_controls.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_controls.py) | 単体・認可結合 | backend, model |
| [tests/test_embeddings.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_embeddings.py) | 単体 | agent |
| [tests/test_approval_graph.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_approval_graph.py) | 並列承認・条件・合流 | backend, database, model |
| [tests/test_approval_preview.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_approval_preview.py) | 承認経路試行・永続化境界 | backend, database |
| [tests/test_governance.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_governance.py) | 承認・認可結合 | backend, database |
| [tests/test_http_contracts.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_http_contracts.py) | HTTP契約 | backend |
| [tests/test_model_authorization.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_model_authorization.py) | 文書認可のモデル再生 | model, backend, database |
| [tests/test_business_decisions.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_business_decisions.py) | 業務例と実装の再生 | backend, database, tools |
| [packages/frontend/tests/test_articles.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/frontend/tests/test_articles.py) | 操作記事の絞り込み | frontend |
| [packages/frontend/tests/test_controls.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/frontend/tests/test_controls.py) | 操作意図と描画属性 | frontend |
| [tests/test_finite_replay.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_finite_replay.py) | 名前付きモデル実行と確定行 | backend, database, tools |
| [tests/test_migration_resumption.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_migration_resumption.py) | 停止再開と旧新アプリ | backend, database, infra, tools |
| [tests/test_conflict_schedules.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_conflict_schedules.py) | 競合順と再送・応答消失 | backend, database, tools |
| [tests/test_spec_paths.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spec_paths.py) | 到達遷移と生成した回帰 | backend, database, tools |
| [tests/test_sql_defects.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_sql_defects.py) | SQL・移行の単独欠陥 | database, tools |
| [tests/test_operations.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_operations.py) | 単体 | backend |
| [tests/test_publication.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_publication.py) | 状態遷移・実装再生 | backend, model, database |
| [tests/test_publication_scope_journey.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_publication_scope_journey.py) | 公開版・閲覧範囲の利用経路 | backend, agent, database |
| [tests/test_tabular_export_contract.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_tabular_export_contract.py) | 公開表の選択範囲・秘匿・出力/印刷・版再確認 | frontend, backend, model, database |
| [tests/test_tabular_import_contract.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_tabular_import_contract.py) | 表ファイルの形式・容量・型変換・原本と版の保全 | frontend, backend, model, database |
| [tests/test_native_spreadsheets.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_spreadsheets.py) | 表計算の版・認可・永続化 | backend, database |
| [tests/test_native_spreadsheet_floor.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_spreadsheet_floor.py) | 共同互換性床・切戻し検査 | tools, backend, infra |
| [tests/test_native_travel_journey.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_travel_journey.py) | 旅費業務の独立期待と版・描画・証跡検証 | tools, frontend, backend |
| [tests/test_native_capacity.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_capacity.py) | 表計算の容量・性能母集団・保存再送 | frontend, backend, model |
| [tests/test_spreadsheet_export.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_export.py) | 公開表の出力・範囲・式・印刷と画像 | frontend, model |
| [tests/test_spreadsheet_import.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_import.py) | Excel・CSVの型変換・容量・実行しないパーサー | frontend, model |
| [tests/test_native_sheets.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_sheets.py) | 複数シート・数式依存・版保存 | frontend, backend, model |
| [tests/test_native_rules.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_rules.py) | 表計算の入力規則・条件書式・保護と版保存 | frontend, backend, model |
| [tests/test_native_evidence.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_evidence.py) | 表計算の公開引用・索引・版と権限 | frontend, backend, agent, model |
| [tests/test_native_review.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_review.py) | 表計算の公開差分・未計算拒否・固定版 | frontend, backend, model |
| [tests/test_spreadsheet_chart.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_chart.py) | グラフの系列・範囲・描画・版保存 | frontend, backend, model |
| [tests/test_spreadsheet_pivot.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_pivot.py) | ピボット集計の型・根拠・再計算・範囲保全 | frontend, backend, model |
| [tests/test_spreadsheet_data_table.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_data_table.py) | 明細範囲・型付き並べ替え・絞り込み | frontend, backend, model |
| [tests/test_spreadsheet_functions.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_functions.py) | 41関数の正常境界異常・計算時点正本 | frontend, backend, model |
| [tests/test_spreadsheet_formula.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_spreadsheet_formula.py) | 数式の許可演算・依存関係・参照・資源上限 | frontend, backend, model |
| [tests/test_native_grid.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_grid.py) | 表計算のセル選択・行列・寸法 | frontend, backend |
| [tests/test_native_table_editor.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_native_table_editor.py) | 表計算の選択変換・参照 | frontend, backend |
| [tests/test_storage.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_storage.py) | 単体・DB結合 | database, backend |
| [tests/test_recovery.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_recovery.py) | 隔離復旧・再試行 | tools, database |
| [tests/test_capacity.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/test_capacity.py) | 合成資源の上限・配布資材 | tools, infra |
| [tests/architecture/test_api.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_api.py) | 公開入口 | backend |
| [tests/architecture/test_dependencies.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_dependencies.py) | 依存境界 | tools |
| [tests/architecture/test_reachability.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_reachability.py) | コード・配布資材の参照と差分証跡 | frontend, backend, tools |
| [tests/architecture/test_design_docs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_design_docs.py) | 設計生成 | tools |
| [tests/architecture/test_screen_routes99.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_screen_routes99.py) | 画面経路・実通信・確定行の証跡照合 | tools, frontend, backend, database |
| [tests/architecture/test_browser_python_trace.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_browser_python_trace.py) | 画面Pythonの計測証跡 | frontend, tools |
| [tests/architecture/test_distribution.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_distribution.py) | 配布 | tools, model |
| [tests/architecture/test_expanded_unit88.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_expanded_unit88.py) | 純粋な業務規則と画面処理の境界・個別単体網羅率 | frontend, backend |
| [tests/architecture/test_frontend_coverage_report.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_frontend_coverage_report.py) | 画面の行・分岐の集約 | frontend, tools |
| [tests/architecture/test_http_evidence.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_http_evidence.py) | 契約証跡 | backend, tools |
| [tests/architecture/test_infrastructure.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_infrastructure.py) | インフラ | infra |
| [tests/architecture/test_item_evidence.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_item_evidence.py) | 受入証跡 | tools |
| [tests/architecture/test_portal.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_portal.py) | 画面と手順 | frontend |
| [tests/architecture/test_search_inputs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_search_inputs.py) | 検索入力の送信契約 | frontend, backend |
| [tests/architecture/test_review_inputs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_review_inputs.py) | 規程レビューの条件付き入力契約 | frontend, backend |
| [tests/architecture/test_collection_inputs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_collection_inputs.py) | 複数選択と複数行の入力契約 | frontend, backend |
| [tests/architecture/test_editor_limits.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_editor_limits.py) | 直接編集と添付の入力契約 | frontend, backend |
| [tests/architecture/test_dashboard_inputs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_dashboard_inputs.py) | 集計・監査の期間と要求ID入力 | frontend, backend |
| [tests/architecture/test_organization_inputs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_organization_inputs.py) | 組織の上位候補とリーダー入力 | frontend, backend |
| [tests/architecture/test_input_inventory.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_input_inventory.py) | 入力宣言・HTTP契約・試験根拠の台帳 | frontend, backend, tools |
| [tests/architecture/test_form_retry.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_form_retry.py) | 規程提案・属性編集の入力保持 | frontend, backend |
| [tests/architecture/test_markdown_intake.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_markdown_intake.py) | 文書取り込みの入力制約 | frontend, backend |
| [tests/architecture/test_browser_boot_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_browser_boot_unit.py) | ブラウザー計測位置と再開の独立単体 | frontend, tools |
| [tests/architecture/test_failure_tools_guard.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_failure_tools_guard.py) | 合成障害配信検査器の独立証跡 | infra, tools |
| [tests/architecture/test_synthetic_tools_guard.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_synthetic_tools_guard.py) | 実Moto合成経路の独立計測と封印 | infra, tools |
| [tests/architecture/test_compatibility_tools_guard.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_compatibility_tools_guard.py) | 旧版・新版の実互換検査器の独立証跡 | backend, tools |
| [tests/architecture/test_encoder_tools_guard.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_encoder_tools_guard.py) | 実検索モデル検査器の独立証跡 | agent, model, tools |
| [tests/architecture/test_feature_receipt_contract.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_feature_receipt_contract.py) | 並列承認・表計算の合成機能別証跡契約 | backend, tools |
| [tests/architecture/test_guide_associations_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_guide_associations_unit.py) | 操作案内・画像と受入条件の独立対応 | frontend, tools |
| [tests/architecture/test_history_invariants_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_history_invariants_unit.py) | 第一親履歴・静的影響と欠測拒否 | tools |
| [tests/architecture/test_mutation_runner_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_mutation_runner_unit.py) | 変異の実pytest実行・観測点の判定 | tools |
| [tests/architecture/test_pyodide_runner_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_pyodide_runner_unit.py) | Wasm純処理ランナーの独立変換・位置証跡 | frontend, tools |
| [tests/architecture/test_reachability_unit.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_reachability_unit.py) | 配布入口・資材・実Git到達性の独立検査 | frontend, tools |
| [tests/architecture/test_history_impact.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_history_impact.py) | 要件・実装変更履歴 | tools |
| [tests/architecture/test_quality_gates.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_quality_gates.py) | 品質ゲート | tools |
| [tests/architecture/test_portal_shards.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_portal_shards.py) | 分割撮影の全量照合 | tools |
| [tests/architecture/test_account_capacity.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_account_capacity.py) | 実割当と合成見込み | tools |
| [tests/architecture/test_entrypoints.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_entrypoints.py) | 起動と検証手順の原本 | tools |
| [tests/architecture/test_difference.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_difference.py) | 変更と実測からの実行分割とPR本文照合 | tools |
| [tests/architecture/test_input_observations.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_input_observations.py) | 画面入力の実行範囲と合否 | tools |
| [tests/architecture/test_manual_actions.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_manual_actions.py) | 操作別案内の検証 | tools |
| [tests/architecture/test_guide_pages.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_guide_pages.py) | 閲覧専用の実画面と掲載元 | tools |
| [tests/architecture/test_manual_catalog.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_manual_catalog.py) | 操作案内の生成と配布版の同一性 | tools |
| [tests/architecture/test_ui_controls.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_ui_controls.py) | 共通部品の操作目的とデザイン制約 | tools |
| [packages/frontend/tests/test_reader_state.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/frontend/tests/test_reader_state.py) | 閲覧資格の変更と回答の表示状態 | frontend |
| [packages/database/tests/test_objects.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/packages/database/tests/test_objects.py) | 版別の本文と添付の保存 | database |
| [tests/architecture/layout/test_boundaries.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/layout/test_boundaries.py) | 業務別受付と認可の境界 | backend, agent, database, tools |
| [tests/architecture/test_static_checks.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_static_checks.py) | 配布・開発の静的検査 | tools |
| [tests/architecture/test_python_policy.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_python_policy.py) | 配布Pythonの規模・同期IO・例外・命名 | tools |
| [tests/architecture/test_development.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_development.py) | 開発規則の適用範囲・実行・採否 | tools |
| [tests/architecture/test_tutorial.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_tutorial.py) | 合成動画の素材・版と配布原本 | tools |
| [tests/architecture/test_sql_meaning.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_sql_meaning.py) | SQLの抽象意味と実DB | tools |
| [tests/architecture/test_lean_proofs.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_lean_proofs.py) | 業務定理の信頼基点と独立再検査 | tools |
| [tests/architecture/test_finite_check.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_finite_check.py) | 有限モデルの探索完了・実行原本 | tools |
| [tests/architecture/test_migration_report.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_migration_report.py) | 移行実験の証跡 | tools |
| [tests/architecture/test_conflict_schedule.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_conflict_schedule.py) | 競合実験の証跡 | tools |
| [tests/architecture/test_spec_coverage.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_spec_coverage.py) | 仕様の網羅と反例の縮退 | tools |
| [tests/architecture/test_sql_mutations.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_sql_mutations.py) | SQLの変異と補填実験 | tools |
| [tests/architecture/test_operation_contract.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_operation_contract.py) | 保存項目と操作別CRUD | tools |
| [tests/architecture/test_decision_space.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_decision_space.py) | 判定表・業務例の独立性 | tools |
| [tests/architecture/test_obligations.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_obligations.py) | 主張と検証義務の対応 | tools |
| [tests/architecture/test_verification.py](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/architecture/test_verification.py) | CIと要求対応 | tools |
| [tests/e2e/privacy_control.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/privacy_control.cjs) | 画面機密情報の検査用陽性サンプル | frontend, tools |
| [tests/e2e/portal.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/portal.cjs) | 認証後ブラウザーE2E | frontend, backend |
| [tests/e2e/guide_capture.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/guide_capture.cjs) | 操作案内の原画・赤枠・参照 | frontend, tools |
| [tests/e2e/guide_scene.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/guide_scene.cjs) | 明暗の操作部品の位置と定型ラベルの収集 | frontend, tools |
| [tests/e2e/guide_pages.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/guide_pages.cjs) | 操作例の全件・対象部品と通信禁止の照合 | frontend, tools |
| [tests/e2e/guide_check.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/guide_check.cjs) | 操作案内の条件別撮影照合 | frontend, tools |
| [tests/e2e/native_guide_capture.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_guide_capture.cjs) | 表計算隔離案内の撮影照合 | frontend, tools |
| [tests/e2e/native_coverage.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_coverage.cjs) | 表計算有効のブラウザーPython独立計測 | frontend, tools, model |
| [tests/e2e/native_emphasis188.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_emphasis188.cjs) | Markdownの部分強調と文字列・式・公開版・印刷 | frontend, backend |
| [tests/e2e/native_emphasis188_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_emphasis188_runner.cjs) | 二幅の部分強調と実印刷の原画 | frontend, backend, tools |
| [tests/e2e/native_conflict_tab187.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_conflict_tab187.cjs) | 表計算の実別タブ競合復旧・未保存保持 | frontend, backend |
| [tests/e2e/native_conflict_tab187_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_conflict_tab187_runner.cjs) | 実二画面の独立保存と競合復旧・原画 | frontend, backend, tools |
| [tests/e2e/native_clone188.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_clone188.cjs) | 複製だけの本文内直接編集・原本比較 | frontend, backend |
| [tests/e2e/native_clone188_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_clone188_runner.cjs) | 複製表・Markdownの表示と再取込・版と権限の実測 | frontend, backend, tools |
| [tests/e2e/native_guide_gaps100.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_guide_gaps100.cjs) | 表配置・別文書参照拒否・数式保護の独立操作 | frontend, backend |
| [tests/e2e/native_joint100.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_joint100.cjs) | 両機能OFFからの既存表・並列承認の隔離操作 | frontend, backend |
| [tests/e2e/comparison.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/comparison.cjs) | 項目別画面比較 | frontend |
| [tests/e2e/browser_trace.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/browser_trace.cjs) | ブラウザーのPython観測 | frontend, tools |
| [tests/e2e/cover_reader.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/cover_reader.cjs) | カバーの指定・版照合・表示のブラウザーE2E | frontend, backend |
| [tests/e2e/demo_review.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/demo_review.cjs) | 二段階の公開承認・引用・添付を実画面で確認 | frontend, backend |
| [tests/e2e/markdown-intake.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/markdown-intake.cjs) | 原文と添付の取り込みE2E | frontend, backend |
| [tests/e2e/native_batch193.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_batch193.cjs) | 表計算の一括貼付・連続入力・検索置換と版保存 | frontend, backend |
| [tests/e2e/native_borders190.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_borders190.cjs) | 表計算の共有辺・斜線・描画・版保存 | frontend, backend |
| [tests/e2e/native_travel206.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_travel206.cjs) | 旅費明細の二独立シナリオ・承認公開の実操作 | frontend, backend, agent |
| [tests/e2e/native_travel_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_travel_runner.cjs) | 旅費業務の実ブラウザー受入証跡 | frontend, backend, tools |
| [tests/e2e/native_perf205.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_perf205.cjs) | 表計算の描画・派生集計・通信回復の実測 | frontend, backend |
| [tests/e2e/native_perf_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_perf_runner.cjs) | 性能候補の二幅各30実測・機密除外 | frontend, backend, tools |
| [tests/e2e/native_export204.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_export204.cjs) | 公開表の出力・PDF・版権限境界の実操作 | frontend, backend |
| [tests/e2e/native_export_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_export_runner.cjs) | 公開表の出力を二幅の実ブラウザーで測定 | frontend, backend |
| [tests/e2e/native_import203.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_import203.cjs) | Excel・CSVファイル取込プレビュー・版保存の実操作 | frontend, backend |
| [tests/e2e/native_import_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_import_runner.cjs) | ファイル取込を二幅の実ブラウザーで測定 | frontend, backend |
| [tests/e2e/native_sheets202.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_sheets202.cjs) | 複数シート管理・数式参照と集計の実操作 | frontend, backend |
| [tests/e2e/native_sheets_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_sheets_runner.cjs) | シートの検証を二幅の実ブラウザーで測定 | frontend, backend |
| [tests/e2e/native_rules201.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_rules201.cjs) | 入力規則・警告・条件書式・保護の実操作 | frontend, backend |
| [tests/e2e/native_rules_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_rules_runner.cjs) | 規則と版の検証を二幅の実ブラウザーで測定 | frontend, backend |
| [tests/e2e/native_evidence200.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_evidence200.cjs) | 表計算の固定版引用・公開と失効・実画面 | frontend, backend, agent |
| [tests/e2e/native_evidence_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_evidence_runner.cjs) | 表計算の公開引用を二幅の実ブラウザーで確認 | frontend, backend, agent |
| [tests/e2e/native_review199.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_review199.cjs) | 表の承認差分・旧履歴・権限・エラー保持 | frontend, backend |
| [tests/e2e/native_review_runner.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_review_runner.cjs) | 表の承認回帰を独立する同版合成実行 | frontend, backend, tools |
| [tests/e2e/native_chart198.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_chart198.cjs) | グラフの実SVG・本文位置と版保存 | frontend, backend, model |
| [tests/e2e/native_pivot197.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_pivot197.cjs) | ピボットの操作・出力・版保存 | frontend, backend, model |
| [tests/e2e/native_data196.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_data196.cjs) | 明細テーブルの絞り込み・並べ替え・版保存 | frontend, backend, model |
| [tests/e2e/native_functions195.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_functions195.cjs) | 関数候補と計算時点を含む表計算の版保存 | frontend, backend, model |
| [tests/e2e/native_formula194.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_formula194.cjs) | 表計算の数式・依存再計算と同一版保存 | frontend, backend, model |
| [tests/e2e/native_format192.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_format192.cjs) | 表計算の表示書式・内部値と版保存を確認 | frontend, backend |
| [tests/e2e/native_grid189.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_grid189.cjs) | 表計算グリッドと操作・保存の合成E2E | frontend, backend |
| [tests/e2e/native_merge191.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_merge191.cjs) | 表計算の結合・解除と版保存を実ブラウザーで確認 | frontend, backend |
| [tests/e2e/native_tables.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/native_tables.cjs) | 合成専用の表計算・競合復旧 | frontend, backend |
| [tests/e2e/rich_editor.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/rich_editor.cjs) | 整形編集・原文・保存のブラウザーE2E | frontend, backend |
| [tests/e2e/authenticated.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/authenticated.cjs) | 初回・既登録の配備後認証 | frontend, infra |
| [tests/e2e/lifecycle.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/lifecycle.cjs) | 配備後の文書・承認・失効 | backend, frontend, infra |
| [tests/e2e/deployed.cjs](https://github.com/tsuji-tomonori/fumitsugi/blob/405a64c44b16677b8ea1f538502304734b41a47b/tests/e2e/deployed.cjs) | 配備後ブラウザーE2E | frontend, infra |

## 公開操作の責務

- PUB　執筆者が改訂版を安全に公開できる。担当 tsuji-tomonori。対象操作 POST /api/documents, PUT /api/documents/{key}/settings, GET /api/documents, GET /api/catalog, GET /api/shelf, PUT /api/shelf/{key}, GET /api/documents/{key}, POST /api/documents/{key}/revisions, POST /api/documents/{key}/office, POST /api/documents/{key}/withdrawal, POST /api/documents/{key}/votes, GET /api/notices, GET /api/documents/{key}/personal-draft, PUT /api/documents/{key}/personal-draft, GET /api/documents/{key}/versions, GET /api/documents/{key}/versions/{revision}, POST /api/documents/{key}/publication, GET /api/profile, PUT /api/profile, GET /api/usage, POST /api/audit-export, GET /api/messages, PUT /api/messages/{key}/read, POST /api/bulletins
- ACCESS　許可された人だけが文書・添付・組織情報を読める。担当 tsuji-tomonori。対象操作 GET /api/me, GET /api/metadata, PUT /api/metadata/{key}, GET /api/approval-policy, POST /api/documents/{key}/approval-preview, PUT /api/approval-policy, GET /api/access-requests, POST /api/documents/{key}/access-requests, POST /api/access-requests/{key}/withdrawal, POST /api/access-requests/{key}/votes, POST /api/access-requests/{key}/revocation, POST /api/organization-changes, POST /api/organization-changes/preview, POST /api/invitations, GET /api/groups/{key}/members, GET /api/groups, POST /api/groups, PUT /api/groups/{key}, GET /api/documents/{key}/attachments/{name}
- KNOW　利用者が公開文書を探し、引用をもとに判断を再現できる。担当 tsuji-tomonori。対象操作 POST /api/search, POST /api/answers, GET /api/rules, POST /api/rules, POST /api/rules/{key}/approve, POST /api/rules/{key}/reviews, GET /api/reviews/{key}
- UI　利用者が自分の仕事に必要な画面と操作を見つけられる。担当 tsuji-tomonori。対象操作 内部検査
- OPS　運用担当者が障害を追跡し、データを維持して配備・復旧できる。担当 tsuji-tomonori。対象操作 GET /api/audit-records, GET /api/activity, GET /api/activity/{trace}, POST /api/activity/{trace}/inquiries, GET /api/inquiry-threads, POST /api/inquiry-threads/{key}, GET /api/inquiries, GET /api/documents/{key}/metrics, GET /api/documents/{key}/audit
- QA　レビュー担当者が要求と設計の根拠を同じコミットの実測結果から確認できる。担当 tsuji-tomonori。対象操作 内部検査

## 形式化の範囲

- PUB-001・PUB-006　publication.qnt→publication_replay.py→Wiki。公開、差戻し、再申請で版・署名・outboxを観測。
- ACCESS-014　access.qnt。取消・再申請、本人・世代の境界を対応する受入で観測。
- KNOW-004　Decision.lean。入力列の長さ0〜4をPythonと照合。定理は任意長。
- 外部サービスの可用性、画面表示、通信は純粋な状態モデルの対象外。HTTP・配布E2Eと配備後確認で観測。

## 再現と復旧

1. task setup、task verify、task test:mutation。画面はビルド後 python -m tests.e2e.server で起動する。
2. PRのtestから赤いゲートと先行ジョブに進む。CI基盤の一過性失敗は元runで gh run rerun RUN_ID --failed。実装失敗は修正コミットの全ゲートを待つ。
3. mainのVerifyのpublishと evidence/commits/統合SHA/merge.json を確認し、元run・PR先端・統合SHAを照合。
4. Deploy to AWSのreleaseが成功し、サイトのrelease.jsonが統合SHAと一致することを確認。認証後画面の証跡は合成利用者の検証環境で取得。
5. 配備失敗は失敗ステップを確認。変更の切り戻しはrevert PRを通常のゲートに通し、個別Lambdaは直前の成功したDeploy to AWSのlive-versions成果物から関数別の版・検証済みSHAを照合し、deploy/rollback.jsonに対象1関数の版を指定。旧アプリ・新DBの承認／添付再生を通してから統合。回復後に同じスモークを再実行。
6. 証跡欠落は元のmain Verifyを再実行。別SHAからのコピーや履歴の強制更新は禁止。既存版の衝突時は元runを照合。
7. 並列承認・表計算は既定OFF。① 両保存形式を理解する同じAPI版を両機能OFFのまま配備し、G6とlive-versions証跡を確認。② deploy/approval-graph.json と deploy/native-spreadsheet.json に完全に同じ関数版・配備SHA・本番実行番号・読取り契約をfloorとして共同登録し、両OFFのまま配備・G6確認。③ 対象機能を有効化する前に、②以降の同じ公開版の本番実行番号をactivation_runに指定する。表計算の有効化時は三人の本番確認で公開値と失効を照合する。共同床の登録と有効化は同じ配備に混ぜない。無効化でも共同床を保持し、HTTP APIの切戻しは確認済みの共同床版だけを両機能OFFで指定する。手動操作で配備ゲートそのものを外す切戻しは対象外。旧非対応APIは承認の参照組織や表計算の保存形式を保持できないため使わない。

## 条件の追加例

registry.py の対象要求に新しい「要求ID-連番」とテスト名を登録。pytestの日本語docstringに主体・条件・期待結果を書き、観測をassertする。

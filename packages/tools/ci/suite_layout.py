"""配布単位ごとの責務と、受入を観測するテストの配置。"""

from pathlib import Path, PurePosixPath

PACKAGES = {
    "agent": "検索・埋め込み・根拠抽出",
    "backend": "API・認可・承認・非同期処理",
    "database": "永続化・移行・排他制御",
    "frontend": "利用者の画面と操作案内",
    "infra": "CDK・配備・ロールバック",
    "model": "規程の判定・推論",
    "tools": "配布・検査・証跡生成",
}

SUITES = {
    "tests/test_office_evidence.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_capacity.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_merge.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_form.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_editing.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_sources.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_media.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_word_table.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_outline.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_sections.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_japanese.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_typography.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_document.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_analysis.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_data.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_print.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_charts.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_pivot.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_tables.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_rules.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_formula.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_workbook.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_versions.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_review.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_office_package.py": ("Officeの編集・版・互換性", ("model", "backend", "frontend")),
    "tests/test_api.py": ("HTTP結合", ("backend", "agent", "database")),
    "tests/test_controls.py": ("単体・認可結合", ("backend", "model")),
    "tests/test_embeddings.py": ("単体", ("agent",)),
    "tests/test_approval_graph.py": ("並列承認・条件・合流", ("backend", "database", "model")),
    "tests/test_approval_preview.py": ("承認経路試行・永続化境界", ("backend", "database")),
    "tests/test_governance.py": ("承認・認可結合", ("backend", "database")),
    "tests/test_http_contracts.py": ("HTTP契約", ("backend",)),
    "tests/test_model_authorization.py": ("文書認可のモデル再生", ("model", "backend", "database")),
    "tests/test_business_decisions.py": ("業務例と実装の再生", ("backend", "database", "tools")),
    "packages/frontend/tests/test_articles.py": ("操作記事の絞り込み", ("frontend",)),
    "packages/frontend/tests/test_controls.py": ("操作意図と描画属性", ("frontend",)),
    "tests/test_finite_replay.py": ("名前付きモデル実行と確定行", ("backend", "database", "tools")),
    "tests/test_migration_resumption.py": ("停止再開と旧新アプリ", ("backend", "database", "infra", "tools")),
    "tests/test_conflict_schedules.py": ("競合順と再送・応答消失", ("backend", "database", "tools")),
    "tests/test_spec_paths.py": ("到達遷移と生成した回帰", ("backend", "database", "tools")),
    "tests/test_sql_defects.py": ("SQL・移行の単独欠陥", ("database", "tools")),
    "tests/test_operations.py": ("単体", ("backend",)),
    "tests/test_publication.py": ("状態遷移・実装再生", ("backend", "model", "database")),
    "tests/test_publication_scope_journey.py": ("公開版・閲覧範囲の利用経路", ("backend", "agent", "database")),
    "tests/test_tabular_export_contract.py": (
        "公開表の選択範囲・秘匿・出力/印刷・版再確認",
        ("frontend", "backend", "model", "database"),
    ),
    "tests/test_tabular_import_contract.py": (
        "表ファイルの形式・容量・型変換・原本と版の保全",
        ("frontend", "backend", "model", "database"),
    ),
    "tests/test_native_spreadsheets.py": ("表計算の版・認可・永続化", ("backend", "database")),
    "tests/test_native_spreadsheet_floor.py": ("共同互換性床・切戻し検査", ("tools", "backend", "infra")),
    "tests/test_native_travel_journey.py": (
        "旅費業務の独立期待と版・描画・証跡検証",
        ("tools", "frontend", "backend"),
    ),
    "tests/test_native_capacity.py": ("表計算の容量・性能母集団・保存再送", ("frontend", "backend", "model")),
    "tests/test_spreadsheet_export.py": ("公開表の出力・範囲・式・印刷と画像", ("frontend", "model")),
    "tests/test_spreadsheet_import.py": ("Excel・CSVの型変換・容量・実行しないパーサー", ("frontend", "model")),
    "tests/test_native_sheets.py": ("複数シート・数式依存・版保存", ("frontend", "backend", "model")),
    "tests/test_native_rules.py": ("表計算の入力規則・条件書式・保護と版保存", ("frontend", "backend", "model")),
    "tests/test_native_evidence.py": (
        "表計算の公開引用・索引・版と権限",
        ("frontend", "backend", "agent", "model"),
    ),
    "tests/test_native_review.py": ("表計算の公開差分・未計算拒否・固定版", ("frontend", "backend", "model")),
    "tests/test_spreadsheet_chart.py": ("グラフの系列・範囲・描画・版保存", ("frontend", "backend", "model")),
    "tests/test_spreadsheet_pivot.py": (
        "ピボット集計の型・根拠・再計算・範囲保全",
        ("frontend", "backend", "model"),
    ),
    "tests/test_spreadsheet_data_table.py": (
        "明細範囲・型付き並べ替え・絞り込み",
        ("frontend", "backend", "model"),
    ),
    "tests/test_spreadsheet_functions.py": (
        "41関数の正常境界異常・計算時点正本",
        ("frontend", "backend", "model"),
    ),
    "tests/test_spreadsheet_formula.py": (
        "数式の許可演算・依存関係・参照・資源上限",
        ("frontend", "backend", "model"),
    ),
    "tests/test_native_grid.py": ("表計算のセル選択・行列・寸法", ("frontend", "backend")),
    "tests/test_native_table_editor.py": ("表計算の選択変換・参照", ("frontend", "backend")),
    "tests/test_storage.py": ("単体・DB結合", ("database", "backend")),
    "tests/test_recovery.py": ("隔離復旧・再試行", ("tools", "database")),
    "tests/test_capacity.py": ("合成資源の上限・配布資材", ("tools", "infra")),
    "tests/architecture/test_api.py": ("公開入口", ("backend",)),
    "tests/architecture/test_dependencies.py": ("依存境界", ("tools",)),
    "tests/architecture/test_reachability.py": (
        "コード・配布資材の参照と差分証跡",
        ("frontend", "backend", "tools"),
    ),
    "tests/architecture/test_design_docs.py": ("設計生成", ("tools",)),
    "tests/architecture/test_screen_routes99.py": (
        "画面経路・実通信・確定行の証跡照合",
        ("tools", "frontend", "backend", "database"),
    ),
    "tests/architecture/test_browser_python_trace.py": ("画面Pythonの計測証跡", ("frontend", "tools")),
    "tests/architecture/test_distribution.py": ("配布", ("tools", "model")),
    "tests/architecture/test_expanded_unit88.py": (
        "純粋な業務規則と画面処理の境界・個別単体網羅率",
        ("frontend", "backend"),
    ),
    "tests/architecture/test_frontend_coverage_report.py": ("画面の行・分岐の集約", ("frontend", "tools")),
    "tests/architecture/test_http_evidence.py": ("契約証跡", ("backend", "tools")),
    "tests/architecture/test_infrastructure.py": ("インフラ", ("infra",)),
    "tests/architecture/test_item_evidence.py": ("受入証跡", ("tools",)),
    "tests/architecture/test_portal.py": ("画面と手順", ("frontend",)),
    "tests/architecture/test_search_inputs.py": ("検索入力の送信契約", ("frontend", "backend")),
    "tests/architecture/test_review_inputs.py": ("規程レビューの条件付き入力契約", ("frontend", "backend")),
    "tests/architecture/test_collection_inputs.py": ("複数選択と複数行の入力契約", ("frontend", "backend")),
    "tests/architecture/test_editor_limits.py": ("直接編集と添付の入力契約", ("frontend", "backend")),
    "tests/architecture/test_dashboard_inputs.py": ("集計・監査の期間と要求ID入力", ("frontend", "backend")),
    "tests/architecture/test_organization_inputs.py": ("組織の上位候補とリーダー入力", ("frontend", "backend")),
    "tests/architecture/test_input_inventory.py": (
        "入力宣言・HTTP契約・試験根拠の台帳",
        ("frontend", "backend", "tools"),
    ),
    "tests/architecture/test_form_retry.py": ("規程提案・属性編集の入力保持", ("frontend", "backend")),
    "tests/architecture/test_markdown_intake.py": ("文書取り込みの入力制約", ("frontend", "backend")),
    "tests/architecture/test_browser_boot_unit.py": ("ブラウザー計測位置と再開の独立単体", ("frontend", "tools")),
    "tests/architecture/test_failure_tools_guard.py": ("合成障害配信検査器の独立証跡", ("infra", "tools")),
    "tests/architecture/test_synthetic_tools_guard.py": ("実Moto合成経路の独立計測と封印", ("infra", "tools")),
    "tests/architecture/test_compatibility_tools_guard.py": (
        "旧版・新版の実互換検査器の独立証跡",
        ("backend", "tools"),
    ),
    "tests/architecture/test_encoder_tools_guard.py": (
        "実検索モデル検査器の独立証跡",
        ("agent", "model", "tools"),
    ),
    "tests/architecture/test_feature_receipt_contract.py": (
        "並列承認・表計算の合成機能別証跡契約",
        ("backend", "tools"),
    ),
    "tests/architecture/test_guide_associations_unit.py": (
        "操作案内・画像と受入条件の独立対応",
        ("frontend", "tools"),
    ),
    "tests/architecture/test_history_invariants_unit.py": ("第一親履歴・静的影響と欠測拒否", ("tools",)),
    "tests/architecture/test_mutation_runner_unit.py": ("変異の実pytest実行・観測点の判定", ("tools",)),
    "tests/architecture/test_pyodide_runner_unit.py": (
        "Wasm純処理ランナーの独立変換・位置証跡",
        ("frontend", "tools"),
    ),
    "tests/architecture/test_reachability_unit.py": (
        "配布入口・資材・実Git到達性の独立検査",
        ("frontend", "tools"),
    ),
    "tests/architecture/test_history_impact.py": ("要件・実装変更履歴", ("tools",)),
    "tests/architecture/test_quality_gates.py": ("品質ゲート", ("tools",)),
    "tests/architecture/test_portal_shards.py": ("分割撮影の全量照合", ("tools",)),
    "tests/architecture/test_account_capacity.py": ("実割当と合成見込み", ("tools",)),
    "tests/architecture/test_entrypoints.py": ("起動と検証手順の原本", ("tools",)),
    "tests/architecture/test_difference.py": ("変更と実測からの実行分割とPR本文照合", ("tools",)),
    "tests/architecture/test_input_observations.py": ("画面入力の実行範囲と合否", ("tools",)),
    "tests/architecture/test_manual_actions.py": ("操作別案内の検証", ("tools",)),
    "tests/architecture/test_guide_pages.py": ("閲覧専用の実画面と掲載元", ("tools",)),
    "tests/architecture/test_manual_catalog.py": ("操作案内の生成と配布版の同一性", ("tools",)),
    "tests/architecture/test_ui_controls.py": ("共通部品の操作目的とデザイン制約", ("tools",)),
    "packages/frontend/tests/test_reader_state.py": ("閲覧資格の変更と回答の表示状態", ("frontend",)),
    "packages/database/tests/test_objects.py": ("版別の本文と添付の保存", ("database",)),
    "tests/architecture/layout/test_boundaries.py": (
        "業務別受付と認可の境界",
        ("backend", "agent", "database", "tools"),
    ),
    "tests/architecture/test_static_checks.py": ("配布・開発の静的検査", ("tools",)),
    "tests/architecture/test_python_policy.py": ("配布Pythonの規模・同期IO・例外・命名", ("tools",)),
    "tests/architecture/test_development.py": ("開発規則の適用範囲・実行・採否", ("tools",)),
    "tests/architecture/test_tutorial.py": ("合成動画の素材・版と配布原本", ("tools",)),
    "tests/architecture/test_sql_meaning.py": ("SQLの抽象意味と実DB", ("tools",)),
    "tests/architecture/test_lean_proofs.py": ("業務定理の信頼基点と独立再検査", ("tools",)),
    "tests/architecture/test_finite_check.py": ("有限モデルの探索完了・実行原本", ("tools",)),
    "tests/architecture/test_migration_report.py": ("移行実験の証跡", ("tools",)),
    "tests/architecture/test_conflict_schedule.py": ("競合実験の証跡", ("tools",)),
    "tests/architecture/test_spec_coverage.py": ("仕様の網羅と反例の縮退", ("tools",)),
    "tests/architecture/test_sql_mutations.py": ("SQLの変異と補填実験", ("tools",)),
    "tests/architecture/test_operation_contract.py": ("保存項目と操作別CRUD", ("tools",)),
    "tests/architecture/test_decision_space.py": ("判定表・業務例の独立性", ("tools",)),
    "tests/architecture/test_obligations.py": ("主張と検証義務の対応", ("tools",)),
    "tests/architecture/test_verification.py": ("CIと要求対応", ("tools",)),
    "tests/e2e/privacy_control.cjs": ("画面機密情報の検査用陽性サンプル", ("frontend", "tools")),
    "tests/e2e/portal.cjs": ("認証後ブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/guide_capture.cjs": ("操作案内の原画・赤枠・参照", ("frontend", "tools")),
    "tests/e2e/guide_scene.cjs": ("明暗の操作部品の位置と定型ラベルの収集", ("frontend", "tools")),
    "tests/e2e/guide_pages.cjs": ("操作例の全件・対象部品と通信禁止の照合", ("frontend", "tools")),
    "tests/e2e/guide_check.cjs": ("操作案内の条件別撮影照合", ("frontend", "tools")),
    "tests/e2e/native_guide_capture.cjs": ("表計算隔離案内の撮影照合", ("frontend", "tools")),
    "tests/e2e/native_coverage.cjs": ("表計算有効のブラウザーPython独立計測", ("frontend", "tools", "model")),
    "tests/e2e/native_emphasis188.cjs": ("Markdownの部分強調と文字列・式・公開版・印刷", ("frontend", "backend")),
    "tests/e2e/native_emphasis188_runner.cjs": ("二幅の部分強調と実印刷の原画", ("frontend", "backend", "tools")),
    "tests/e2e/native_conflict_tab187.cjs": ("表計算の実別タブ競合復旧・未保存保持", ("frontend", "backend")),
    "tests/e2e/native_conflict_tab187_runner.cjs": (
        "実二画面の独立保存と競合復旧・原画",
        ("frontend", "backend", "tools"),
    ),
    "tests/e2e/native_clone188.cjs": ("複製だけの本文内直接編集・原本比較", ("frontend", "backend")),
    "tests/e2e/native_clone188_runner.cjs": (
        "複製表・Markdownの表示と再取込・版と権限の実測",
        ("frontend", "backend", "tools"),
    ),
    "tests/e2e/native_guide_gaps100.cjs": ("表配置・別文書参照拒否・数式保護の独立操作", ("frontend", "backend")),
    "tests/e2e/native_joint100.cjs": ("両機能OFFからの既存表・並列承認の隔離操作", ("frontend", "backend")),
    "tests/e2e/comparison.cjs": ("項目別画面比較", ("frontend",)),
    "tests/e2e/browser_trace.cjs": ("ブラウザーのPython観測", ("frontend", "tools")),
    "tests/e2e/cover_reader.cjs": ("カバーの指定・版照合・表示のブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/demo_review.cjs": ("二段階の公開承認・引用・添付を実画面で確認", ("frontend", "backend")),
    "tests/e2e/markdown-intake.cjs": ("原文と添付の取り込みE2E", ("frontend", "backend")),
    "tests/e2e/native_batch193.cjs": ("表計算の一括貼付・連続入力・検索置換と版保存", ("frontend", "backend")),
    "tests/e2e/native_borders190.cjs": ("表計算の共有辺・斜線・描画・版保存", ("frontend", "backend")),
    "tests/e2e/native_travel206.cjs": (
        "旅費明細の二独立シナリオ・承認公開の実操作",
        ("frontend", "backend", "agent"),
    ),
    "tests/e2e/native_travel_runner.cjs": ("旅費業務の実ブラウザー受入証跡", ("frontend", "backend", "tools")),
    "tests/e2e/native_perf205.cjs": ("表計算の描画・派生集計・通信回復の実測", ("frontend", "backend")),
    "tests/e2e/native_perf_runner.cjs": ("性能候補の二幅各30実測・機密除外", ("frontend", "backend", "tools")),
    "tests/e2e/native_export204.cjs": ("公開表の出力・PDF・版権限境界の実操作", ("frontend", "backend")),
    "tests/e2e/native_export_runner.cjs": ("公開表の出力を二幅の実ブラウザーで測定", ("frontend", "backend")),
    "tests/e2e/native_import203.cjs": (
        "Excel・CSVファイル取込プレビュー・版保存の実操作",
        ("frontend", "backend"),
    ),
    "tests/e2e/native_import_runner.cjs": ("ファイル取込を二幅の実ブラウザーで測定", ("frontend", "backend")),
    "tests/e2e/native_sheets202.cjs": ("複数シート管理・数式参照と集計の実操作", ("frontend", "backend")),
    "tests/e2e/native_sheets_runner.cjs": ("シートの検証を二幅の実ブラウザーで測定", ("frontend", "backend")),
    "tests/e2e/native_rules201.cjs": ("入力規則・警告・条件書式・保護の実操作", ("frontend", "backend")),
    "tests/e2e/native_rules_runner.cjs": ("規則と版の検証を二幅の実ブラウザーで測定", ("frontend", "backend")),
    "tests/e2e/native_evidence200.cjs": (
        "表計算の固定版引用・公開と失効・実画面",
        ("frontend", "backend", "agent"),
    ),
    "tests/e2e/native_evidence_runner.cjs": (
        "表計算の公開引用を二幅の実ブラウザーで確認",
        ("frontend", "backend", "agent"),
    ),
    "tests/e2e/native_review199.cjs": ("表の承認差分・旧履歴・権限・エラー保持", ("frontend", "backend")),
    "tests/e2e/native_review_runner.cjs": ("表の承認回帰を独立する同版合成実行", ("frontend", "backend", "tools")),
    "tests/e2e/native_chart198.cjs": ("グラフの実SVG・本文位置と版保存", ("frontend", "backend", "model")),
    "tests/e2e/native_pivot197.cjs": ("ピボットの操作・出力・版保存", ("frontend", "backend", "model")),
    "tests/e2e/native_data196.cjs": ("明細テーブルの絞り込み・並べ替え・版保存", ("frontend", "backend", "model")),
    "tests/e2e/native_functions195.cjs": (
        "関数候補と計算時点を含む表計算の版保存",
        ("frontend", "backend", "model"),
    ),
    "tests/e2e/native_formula194.cjs": ("表計算の数式・依存再計算と同一版保存", ("frontend", "backend", "model")),
    "tests/e2e/native_format192.cjs": ("表計算の表示書式・内部値と版保存を確認", ("frontend", "backend")),
    "tests/e2e/native_grid189.cjs": ("表計算グリッドと操作・保存の合成E2E", ("frontend", "backend")),
    "tests/e2e/native_merge191.cjs": ("表計算の結合・解除と版保存を実ブラウザーで確認", ("frontend", "backend")),
    "tests/e2e/native_tables.cjs": ("合成専用の表計算・競合復旧", ("frontend", "backend")),
    "tests/e2e/rich_editor.cjs": ("整形編集・原文・保存のブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/authenticated.cjs": ("初回・既登録の配備後認証", ("frontend", "infra")),
    "tests/e2e/lifecycle.cjs": ("配備後の文書・承認・失効", ("backend", "frontend", "infra")),
    "tests/e2e/deployed.cjs": ("配備後ブラウザーE2E", ("frontend", "infra")),
}


def in_tests(path):
    parts = PurePosixPath(path).parts
    return (
        path == "conftest.py"
        or parts[:1] == ("tests",)
        or len(parts) > 3
        and parts[0] == "packages"
        and parts[1] in PACKAGES
        and parts[2] == "tests"
    )


def input_files(pattern="*.py"):
    roots = [Path("tests"), *(Path("packages").glob("*/tests"))]
    files = [path for root in roots for path in root.rglob(pattern)]
    common = Path("conftest.py")
    if common.is_file() and common.match(pattern):
        files.append(common)
    return sorted(files)


def validate(paths, packages, suites):
    tracked = set()
    for name in paths:
        path = PurePosixPath(name)
        if path.match("test_*.py") or path.match("*_test.py") or path.match("tests/e2e/*.cjs"):
            tracked.add(name)
            if name.startswith("packages/") and (
                not in_tests(name) or name not in suites or suites[name][1] != (path.parts[1],)
            ):
                raise ValueError(f"単体試験の配置または担当が異なります。{name}")
    if tracked != suites.keys():
        raise ValueError(f"テスト配置・登録: {sorted(tracked ^ suites.keys())}")
    owners = {owner for _, names in suites.values() for owner in names}
    if owners != packages or set(PACKAGES) != packages:
        raise ValueError(f"検査担当の未登録パッケージ: {sorted((owners ^ packages) | (set(PACKAGES) ^ packages))}")

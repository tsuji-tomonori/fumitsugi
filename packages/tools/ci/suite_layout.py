"""配布単位ごとの責務と、受入を観測するテストの配置。"""

from pathlib import PurePosixPath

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
    "tests/test_api.py": ("HTTP結合", ("backend", "agent", "database")),
    "tests/test_controls.py": ("単体・認可結合", ("backend", "model")),
    "tests/test_embeddings.py": ("単体", ("agent",)),
    "tests/test_approval_graph.py": ("並列承認・条件・合流", ("backend", "database", "model")),
    "tests/test_approval_preview.py": ("承認経路試行・永続化境界", ("backend", "database")),
    "tests/test_governance.py": ("承認・認可結合", ("backend", "database")),
    "tests/test_http_contracts.py": ("HTTP契約", ("backend",)),
    "tests/test_model_authorization.py": ("文書認可のモデル再生", ("model", "backend", "database")),
    "tests/test_operations.py": ("単体", ("backend",)),
    "tests/test_publication.py": ("状態遷移・実装再生", ("backend", "model", "database")),
    "tests/test_publication_scope_journey.py": ("公開版・閲覧範囲の利用経路", ("backend", "agent", "database")),
    "tests/test_native_spreadsheets.py": ("表計算の版・認可・永続化", ("backend", "database")),
    "tests/test_native_spreadsheet_floor.py": ("共同互換性床・切戻し検査", ("tools", "backend", "infra")),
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
    "tests/architecture/test_history_impact.py": ("要件・実装変更履歴", ("tools",)),
    "tests/architecture/test_quality_gates.py": ("品質ゲート", ("tools",)),
    "tests/architecture/test_verification.py": ("CIと要求対応", ("tools",)),
    "tests/e2e/portal.cjs": ("認証後ブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/guide_capture.cjs": ("操作案内の原画・赤枠・参照", ("frontend", "tools")),
    "tests/e2e/guide_check.cjs": ("操作案内の条件別撮影照合", ("frontend", "tools")),
    "tests/e2e/privacy_control.cjs": ("隔離証跡OCRの陽性対照", ("frontend", "tools")),
    "tests/e2e/native_guide_capture.cjs": ("表計算隔離案内の撮影照合", ("frontend", "tools")),
    "tests/e2e/comparison.cjs": ("項目別画面比較", ("frontend",)),
    "tests/e2e/browser_trace.cjs": ("ブラウザーのPython観測", ("frontend", "tools")),
    "tests/e2e/cover_reader.cjs": ("カバーの指定・版照合・表示のブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/demo_review.cjs": ("二段階の公開承認・引用・添付を実画面で確認", ("frontend", "backend")),
    "tests/e2e/markdown-intake.cjs": ("原文と添付の取り込みE2E", ("frontend", "backend")),
    "tests/e2e/native_grid189.cjs": ("表計算グリッドと操作・保存の合成E2E", ("frontend", "backend")),
    "tests/e2e/native_tables.cjs": ("合成専用の表計算・競合復旧", ("frontend", "backend")),
    "tests/e2e/rich_editor.cjs": ("整形編集・原文・保存のブラウザーE2E", ("frontend", "backend")),
    "tests/e2e/authenticated.cjs": ("初回・既登録の配備後認証", ("frontend", "infra")),
    "tests/e2e/lifecycle.cjs": ("配備後の文書・承認・失効", ("backend", "frontend", "infra")),
    "tests/e2e/deployed.cjs": ("配備後ブラウザーE2E", ("frontend", "infra")),
}


def validate(paths, packages, suites):
    tracked = set()
    for name in paths:
        path = PurePosixPath(name)
        if path.match("test_*.py") or path.match("*_test.py") or path.match("tests/e2e/*.cjs"):
            tracked.add(name)
    if tracked != suites.keys():
        raise ValueError(f"テスト配置・登録: {sorted(tracked ^ suites.keys())}")
    owners = {owner for _, names in suites.values() for owner in names}
    if owners != packages or set(PACKAGES) != packages:
        raise ValueError(f"検査担当の未登録パッケージ: {sorted((owners ^ packages) | (set(PACKAGES) ^ packages))}")

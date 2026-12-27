"""導入基準・検査の責務・再実行の入口を正本から生成する。"""

import os
from pathlib import Path

from packages.tools.ci.gates import GATES, LAYOUT
from packages.tools.ci.objectives import catalog
from packages.tools.ci.suite_layout import PACKAGES, SUITES
from packages.tools.design_docs import save

REPO = "https://github.com/tsuji-tomonori/fumitsugi"
BASE = "9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d"
TASKS = [
    (
        "導入範囲",
        "既存",
        ".github/workflows/deploy.yml",
        "main → 東京リージョンのFumitsugi。運用責任者 tsuji-tomonori",
    ),
    (
        "主要要求",
        "新設",
        "packages/tools/ci/registry.py",
        "要求・条件IDは固定。廃止時は値をnullにしてIDを予約し、廃止理由・代替検証を記載",
    ),
    ("PR完了条件", "流用", ".github/pull_request_template.md", "受入変更理由、互換性、配備・切り戻し、実測を記載"),
    ("配置と依存", "流用", "tests/architecture/test_dependencies.py", "配置と依存方向を検査。既存配布単位を維持"),
    ("構造規約", "新設", "packages/tools/ci/gates.py", "配置・禁止依存・未登録のパッケージを拒否"),
    ("双方向参照", "新設", "packages/tools/ci/objectives.py", "要件→条件→検査、公開操作→要件を照合"),
    ("形式化", "流用", "tests/formal", "公開・閲覧承認は有限の操作列、三値判定はLeanの定理で検証"),
    (
        "モデル再生",
        "新設",
        "packages/tools/testing/publication_replay.py",
        "QuintとWikiで同一列を再生し、DBと通知の結果も確認",
    ),
    ("テスト層", "流用", "tests", "判定・DB結合・HTTP契約・ブラウザーの実測を記録"),
    (
        "品質下限",
        "流用",
        "pyproject.toml",
        "基準版で4パッケージがC0 90/C1 85を超えたため維持。UIと配備はブラウザー・CDKで観測",
    ),
    (
        "設計書",
        "新設",
        "packages/tools/ci/design_check.py",
        "空の出力先から再生成。項目・本文・余剰ファイルを比較",
    ),
    (
        "PR必須検査",
        "新設",
        ".github/workflows/check.yml",
        "全変更種別で完全な受入を要求。失敗・中断・未実行を拒否",
    ),
    ("受入証跡", "新設", "packages/tools/testing/condition_results.py", "条件IDから各観測と元runへ逆引き"),
    (
        "履歴保存",
        "流用",
        "packages/tools/ci/publish_evidence.sh",
        "mainで全件再取得。push専用ジョブでevidenceに追記し無期限保持",
    ),
    ("配備・回復", "流用", ".github/workflows/deploy.yml", "実サイトのSHA・CloudFront・Cognito認証開始を確認"),
    (
        "必須化",
        "流用",
        ".github/workflows/check.yml",
        "既存の保護対象testに集約。試運転の許容時間は既存配備前検証の35分",
    ),
    ("引き継ぎ", "新設", "packages/tools/ci/rollout.py", "実行者は証跡・配備・復旧を下記の順で読み戻す"),
]


def handoff(out):
    rows = [
        "# 品質ゲートの運用",
        "",
        f"基準版 [{BASE}]({REPO}/commit/{BASE})。運用責任者 tsuji-tomonori。",
        "",
        "| タスク | 導入判定 | 正本 | 確認方法 |",
        "|---|---|---|---|",
    ]
    version = os.environ.get("VERIFIED_COMMIT", "main")
    for i, (name, kind, path, method) in enumerate(TASKS, 1):
        rows.append(f"| T{i:02} {name} | {kind} | [{path}]({REPO}/blob/{version}/{path}) | {method} |")
    rows.extend(
        [
            "",
            f"[導入前の証跡]({REPO}/tree/evidence/commits/{BASE})。"
            f"[直前の正常PR検査]({REPO}/actions/runs/46905203779)は129秒。"
            f"[試運転PR]({REPO}/pull/11)・[理由欠落を拒否した実行]({REPO}/actions/runs/47011451877)。"
            f"[全ゲートの故障試験]({REPO}/pull/12)。"
            f"[有効なmain保護]({REPO}/rules/28284033)はGitHub Actionsのtestを必須とする。",
            "",
            "## ゲート",
            "",
        ]
    )
    rows.extend(f"- {gate}　{', '.join(jobs)}" for gate, jobs in GATES.items())
    rows.extend(["- G6　Verifyのpublish、Deploy to AWSのdeploy、releaseの全件成功", "", "## 配置", ""])
    rows.extend(f"- {name}　{PACKAGES[name]}。配置 {', '.join(paths)}" for name, paths in LAYOUT.items())
    rows.extend(["", "## テスト層と対象パッケージ", "", "| 検査 | 層 | 対象 |", "|---|---|---|"])
    rows.extend(
        f"| [{path}]({REPO}/blob/{version}/{path}) | {layer} | {', '.join(owners)} |"
        for path, (layer, owners) in SUITES.items()
    )
    rows.extend(["", "## 公開操作の責務", ""])
    for key, record in catalog().items():
        rows.append(
            f"- {key}　{record['goal']}。担当 tsuji-tomonori。対象操作 {', '.join(record['operations']) or '内部検査'}"
        )
    rows.extend(
        [
            "",
            "## 形式化の範囲",
            "",
            "- PUB-001・PUB-006　publication.qnt→publication_replay.py→Wiki。公開、差戻し、再申請で版・署名・outboxを観測。",
            "- ACCESS-014　access.qnt。取消・再申請、本人・世代の境界を対応する受入で観測。",
            "- KNOW-004　Decision.lean。入力列の長さ0〜4をPythonと照合。定理は任意長。",
            "- 外部サービスの可用性、画面表示、通信は純粋な状態モデルの対象外。HTTP・配布E2Eと配備後確認で観測。",
            "",
            "## 再現と復旧",
            "",
            "1. task setup、task verify、task test:mutation。画面はビルド後 python -m tests.e2e.server で起動する。",
            "2. PRのtestから赤いゲートと先行ジョブに進む。CI基盤の一過性失敗は元runで gh run rerun RUN_ID --failed。実装失敗は修正コミットの全ゲートを待つ。",
            "3. mainのVerifyのpublishと evidence/commits/統合SHA/merge.json を確認し、元run・PR先端・統合SHAを照合。",
            "4. Deploy to AWSのreleaseが成功し、サイトのrelease.jsonが統合SHAと一致することを確認。認証後画面の証跡は合成利用者の検証環境で取得。",
            "5. 配備失敗は失敗ステップを確認。変更の切り戻しはrevert PRを通常のゲートに通し、個別Lambdaは直前の成功したDeploy to AWSのlive-versions成果物から関数別の版・検証済みSHAを照合し、deploy/rollback.jsonに対象1関数の版を指定。旧アプリ・新DBの承認／添付再生を通してから統合。回復後に同じスモークを再実行。",
            "6. 証跡欠落は元のmain Verifyを再実行。別SHAからのコピーや履歴の強制更新は禁止。既存版の衝突時は元runを照合。",
            "7. 並列承認・表計算は既定OFF。① 両保存形式を理解する同じAPI版を両機能OFFのまま配備し、G6とlive-versions証跡を確認。② deploy/approval-graph.json と deploy/native-spreadsheet.json に完全に同じ関数版・配備SHA・本番実行番号・読取り契約をfloorとして共同登録し、両OFFのまま配備・G6確認。③ 対象機能を有効化する前に、②以降の同じ公開版の本番実行番号をactivation_runに指定する。表計算の有効化時は三人の本番確認で公開値と失効を照合する。共同床の登録と有効化は同じ配備に混ぜない。無効化でも共同床を保持し、HTTP APIの切戻しは確認済みの共同床版だけを両機能OFFで指定する。手動操作で配備ゲートそのものを外す切戻しは対象外。旧非対応APIは承認の参照組織や表計算の保存形式を保持できないため使わない。",
            "",
            "## 条件の追加例",
            "",
            "registry.py の対象要求に新しい「要求ID-連番」とテスト名を登録。pytestの日本語docstringに主体・条件・期待結果を書き、観測をassertする。",
        ]
    )
    save(out / "quality-gates.md", rows)


if __name__ == "__main__":
    handoff(Path("build/evidence"))

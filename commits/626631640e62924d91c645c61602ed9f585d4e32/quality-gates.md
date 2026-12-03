# 品質ゲートの運用

基準版 [9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d](https://github.com/tsuji-tomonori/fumitsugi/commit/9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d)。運用責任者 tsuji-tomonori。

| タスク | 導入判定 | 正本 | 確認方法 |
|---|---|---|---|
| T01 導入範囲 | 既存 | [.github/workflows/deploy.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/.github/workflows/deploy.yml) | main → 東京リージョンのFumitsugi。運用責任者 tsuji-tomonori |
| T02 主要要求 | 新設 | [packages/tools/ci/conditions.json](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/conditions.json) | 要求・条件IDは固定。廃止時は値をnullにしてIDを予約し、廃止理由・代替検証を記載 |
| T03 PR完了条件 | 流用 | [.github/pull_request_template.md](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/.github/pull_request_template.md) | 受入変更理由、互換性、配備・切り戻し、実測を記載 |
| T04 配置と依存 | 流用 | [tests/architecture/test_dependencies.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/tests/architecture/test_dependencies.py) | 配置と依存方向を検査。既存配布単位を維持 |
| T05 構造規約 | 新設 | [packages/tools/ci/gates.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/gates.py) | 配置・禁止依存・未登録のパッケージを拒否 |
| T06 双方向参照 | 新設 | [packages/tools/ci/objectives.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/objectives.py) | 要件→条件→検査、公開操作→要件を照合 |
| T07 形式化 | 流用 | [tests/formal](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/tests/formal) | 公開・閲覧承認は有限の操作列、三値判定はLeanの定理で検証 |
| T08 モデル再生 | 新設 | [packages/tools/testing/publication_replay.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/testing/publication_replay.py) | QuintとWikiで同一列を再生し、DBと通知の結果も確認 |
| T09 テスト層 | 流用 | [tests](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/tests) | 判定・DB結合・HTTP契約・ブラウザーの実測を記録 |
| T10 品質下限 | 流用 | [pyproject.toml](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/pyproject.toml) | 基準版で4パッケージがC0 90/C1 85を超えたため維持。UIと配備はブラウザー・CDKで観測 |
| T11 設計書 | 新設 | [packages/tools/ci/design_check.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/design_check.py) | 空の出力先から再生成。項目・本文・余剰ファイルを比較 |
| T12 PR必須検査 | 新設 | [.github/workflows/check.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/.github/workflows/check.yml) | 全変更種別で完全な受入を要求。失敗・中断・未実行を拒否 |
| T13 受入証跡 | 新設 | [packages/tools/testing/condition_results.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/testing/condition_results.py) | 条件IDから各観測と元runへ逆引き |
| T14 履歴保存 | 流用 | [packages/tools/ci/publish_evidence.sh](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/publish_evidence.sh) | mainで全件再取得。push専用ジョブでevidenceに追記し無期限保持 |
| T15 配備・回復 | 流用 | [.github/workflows/deploy.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/.github/workflows/deploy.yml) | 実サイトのSHA・CloudFront・Cognito認証開始を確認 |
| T16 必須化 | 流用 | [.github/workflows/check.yml](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/.github/workflows/check.yml) | 既存の保護対象testに集約。試運転の許容時間は既存配備前検証の35分 |
| T17 引き継ぎ | 新設 | [packages/tools/ci/rollout.py](https://github.com/tsuji-tomonori/fumitsugi/blob/626631640e62924d91c645c61602ed9f585d4e32/packages/tools/ci/rollout.py) | 実行者は証跡・配備・復旧を下記の順で読み戻す |

[導入前の証跡](https://github.com/tsuji-tomonori/fumitsugi/tree/evidence/commits/9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d)。[直前の正常PR検査](https://github.com/tsuji-tomonori/fumitsugi/actions/runs/46905203779)は129秒。[試運転PR](https://github.com/tsuji-tomonori/fumitsugi/pull/11)・[理由欠落を拒否した実行](https://github.com/tsuji-tomonori/fumitsugi/actions/runs/47011451877)。[全ゲートの故障試験](https://github.com/tsuji-tomonori/fumitsugi/pull/12)。[有効なmain保護](https://github.com/tsuji-tomonori/fumitsugi/rules/28284033)はGitHub Actionsのtestを必須とする。

## ゲート

- G1　references
- G2　architecture
- G3　quint, lean, replay
- G4　quality, acceptance, distribution, scale
- G5　reports
- G6　Verifyのpublish、Deploy to AWSのdeploy、releaseの全件成功

## 配置

- agent　src
- backend　src
- database　src
- frontend　src, public
- infra　app.py
- model　src, encoder
- tools　ci, testing, vendor

## 公開操作の責務

- PUB　執筆者が改訂版を安全に公開できる。担当 tsuji-tomonori。対象操作 doc_new, doc_settings, documents, doc_read, revision, vote, notices
- ACCESS　許可された人だけが文書・添付・組織情報を読める。担当 tsuji-tomonori。対象操作 me, metadata, configure_metadata, approval_policy, set_policy, requests, request_access, access_vote, revoke_access, groups, group_new, group_edit, download
- KNOW　利用者が公開文書を探し、引用をもとに判断を再現できる。担当 tsuji-tomonori。対象操作 search, answer, rules, new_rule, approve_rule, evaluate, replay
- UI　利用者が自分の仕事に必要な画面と操作を見つけられる。担当 tsuji-tomonori。対象操作 内部検査
- OPS　運用担当者が障害を追跡し、データを維持して配備・復旧できる。担当 tsuji-tomonori。対象操作 metrics, audit
- QA　レビュー担当者が要求と設計の根拠を同じコミットの実測結果から確認できる。担当 tsuji-tomonori。対象操作 内部検査

## 形式化の範囲

- PUB-001・PUB-006　publication.qnt→publication-cases.json→Wiki。公開、差戻し、再申請で版・署名・outboxを観測。
- ACCESS-014　access.qnt。取消・再申請、本人・世代の境界を対応する受入で観測。
- KNOW-004　Decision.lean。入力列の長さ0〜4をPythonと照合。定理は任意長。
- 外部サービスの可用性、画面表示、通信は純粋な状態モデルの対象外。HTTP・配布E2Eと配備後確認で観測。

## 再現と復旧

1. task setup、task verify、task test:mutation。画面はビルド後 python -m tests.e2e.server で起動する。
2. PRのtestから赤いゲートと先行ジョブに進む。CI基盤の一過性失敗は元runで gh run rerun RUN_ID --failed。実装失敗は修正コミットの全ゲートを待つ。
3. mainのVerifyのpublishと evidence/commits/統合SHA/merge.json を確認し、元run・PR先端・統合SHAを照合。
4. Deploy to AWSのreleaseが成功し、サイトのrelease.jsonが統合SHAと一致することを確認。認証後画面の証跡は合成利用者の検証環境で取得。
5. 配備失敗は失敗ステップを確認。変更の切り戻しはrevert PRを通常のゲートに通し、個別Lambdaはdeploy/rollback.jsonの保持版を指定。回復後に同じスモークを再実行。
6. 証跡欠落は元のmain Verifyを再実行。別SHAからのコピーや履歴の強制更新は禁止。既存版の衝突時は元runを照合。

## 条件の追加例

conditions.json の対象要求に新しい「要求ID-連番」とテスト名を登録。pytestの日本語docstringに主体・条件・期待結果を書き、観測をassertする。

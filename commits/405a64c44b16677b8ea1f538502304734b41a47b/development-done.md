# 開発規則の完了条件

対象版 405a64c44b16677b8ea1f538502304734b41a47b　実行 52724018785　試行 1

規則 62 件、検査 398 条件、担当工程 19 件、追跡ファイル 830 件。
担当検査の全ケースで検査式に到達し、適用先と必須工程から規則を逆引きできること。
実測は受入結果と照合した。配備の可否は同じ実行での全必須ジョブの成功で決める。

## 必須工程

- acceptance / 受入テストと分岐カバレッジを検査　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-019](development-rules.md#dev-019) [DEV-020](development-rules.md#dev-020) [DEV-021](development-rules.md#dev-021) [DEV-023](development-rules.md#dev-023) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-032](development-rules.md#dev-032) [DEV-036](development-rules.md#dev-036) [DEV-037](development-rules.md#dev-037) [DEV-045](development-rules.md#dev-045) [DEV-047](development-rules.md#dev-047) [DEV-048](development-rules.md#dev-048) [DEV-049](development-rules.md#dev-049) [DEV-052](development-rules.md#dev-052)
- architecture-tests / 差分計画の担当ファイルと実行結果を照合　[DEV-002](development-rules.md#dev-002) [DEV-003](development-rules.md#dev-003) [DEV-006](development-rules.md#dev-006) [DEV-011](development-rules.md#dev-011) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-016](development-rules.md#dev-016) [DEV-043](development-rules.md#dev-043) [DEV-044](development-rules.md#dev-044) [DEV-051](development-rules.md#dev-051) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059)
- distribution-capture / ブラウザーで公開・引用・閲覧集計を確認　[DEV-030](development-rules.md#dev-030) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-040](development-rules.md#dev-040) [DEV-050](development-rules.md#dev-050) [DEV-062](development-rules.md#dev-062)
- distribution-core / LambdaをビルドしCDKを合成　[DEV-042](development-rules.md#dev-042)
- distribution-core / 全画面OCRと同一の配布原本を検査　[DEV-010](development-rules.md#dev-010)
- lean / Leanの規程判定を証明しPythonと照合　[DEV-046](development-rules.md#dev-046)
- quality / Gitフックのテキストと機密情報を検査　[DEV-005](development-rules.md#dev-005)
- quality / 受入条件をコードから集計　[DEV-027](development-rules.md#dev-027)
- quality / 固定依存を監査して比較元の依存を復元　[DEV-009](development-rules.md#dev-009)
- quality / 書式と型を検査　[DEV-017](development-rules.md#dev-017) [DEV-018](development-rules.md#dev-018)
- quality / 配布・開発コードの型と追加規則を検査　[DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- references / 固定ID・公開操作・受入変更理由と検査選定を照合　[DEV-001](development-rules.md#dev-001) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-031](development-rules.md#dev-031)
- replay / モデルと実装で同じ操作列を再生し、早期公開の変異を検出　[DEV-026](development-rules.md#dev-026)
- replay / 有限モデルをTLCで探索し固定seedのITFを実装で再生　[DEV-033](development-rules.md#dev-033)
- replay / 比較元の業務命題をLeanと独立カーネルで再検査　[DEV-034](development-rules.md#dev-034) [DEV-035](development-rules.md#dev-035)
- reports / PR影響候補の全量・比較版・実行・試行・本文を再照合して証跡に追加　[DEV-028](development-rules.md#dev-028)
- reports / 設計資料・項目別証跡を生成し、本文と実行結果を照合　[DEV-029](development-rules.md#dev-029) [DEV-054](development-rules.md#dev-054)
- scale / 文書・版・閲覧権・監査件数から検索と深いページを実測　[DEV-022](development-rules.md#dev-022)
- tutorial / 独立した配布原本を再取得し動画と目録を照合　[DEV-041](development-rules.md#dev-041)

## ACCESS-017

登録したすべてのHTTP操作は本人確認を通り、OpenAPIに一意に掲載される。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/architecture/test_api.py::test_api_routes](items/tests-architecture-test_api-py--test_api_routes-ae9449f331.md)　検査式 6 箇所

## ACCESS-018

業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_http_routes_require_jwt](items/tests-architecture-test_infrastructure-py--test_http_routes_require_jwt-5c9d4bf1da.md)　検査式 5 箇所

## ACCESS-019

CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_portal_origins](items/tests-architecture-test_infrastructure-py--test_portal_origins-bb2c32e68f.md)　検査式 5 箇所

## ACCESS-020

環境に閉じた専用利用者を通知なしで作成し、この実行が作った本人だけを削除する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_smoke_identities](items/tests-architecture-test_infrastructure-py--test_smoke_identities-86c9ed4a74.md)　検査式 5 箇所

## ACCESS-021

未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_smoke_authentication_wait](items/tests-architecture-test_infrastructure-py--test_smoke_authentication_wait-2071f71656.md)　検査式 2 箇所

## ACCESS-022

認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_smoke_cleanup](items/tests-architecture-test_infrastructure-py--test_smoke_cleanup-d12d0d8dbe.md)　検査式 3 箇所

## ACCESS-030

要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。　[DEV-026](development-rules.md#dev-026)

- 合格　[tests/test_model_authorization.py::test_authorization_decisions［approver-draft］](items/tests-test_model_authorization-py--test_authorization_decisions-approver-draft--55a988ab53.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［approver-granted］](items/tests-test_model_authorization-py--test_authorization_decisions-approver-granted--84f50ffc04.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［approver-pending］](items/tests-test_model_authorization-py--test_authorization_decisions-approver-pending--e1be916188.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［approver-removed］](items/tests-test_model_authorization-py--test_authorization_decisions-approver-removed--45afa7c775.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［approver-revoked］](items/tests-test_model_authorization-py--test_authorization_decisions-approver-revoked--17d612a82b.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［outside-draft］](items/tests-test_model_authorization-py--test_authorization_decisions-outside-draft--5566d6a039.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［outside-granted］](items/tests-test_model_authorization-py--test_authorization_decisions-outside-granted--1beaa6db33.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［outside-pending］](items/tests-test_model_authorization-py--test_authorization_decisions-outside-pending--aae29de8dd.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［outside-removed］](items/tests-test_model_authorization-py--test_authorization_decisions-outside-removed--46d0409244.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［outside-revoked］](items/tests-test_model_authorization-py--test_authorization_decisions-outside-revoked--98aa2c1a7c.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［owner-draft］](items/tests-test_model_authorization-py--test_authorization_decisions-owner-draft--d88d2b8a86.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［owner-granted］](items/tests-test_model_authorization-py--test_authorization_decisions-owner-granted--77585d62af.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［owner-pending］](items/tests-test_model_authorization-py--test_authorization_decisions-owner-pending--7b60952934.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［owner-removed］](items/tests-test_model_authorization-py--test_authorization_decisions-owner-removed--92f0f16565.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［owner-revoked］](items/tests-test_model_authorization-py--test_authorization_decisions-owner-revoked--a032d81422.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［reader-draft］](items/tests-test_model_authorization-py--test_authorization_decisions-reader-draft--c167eaef6e.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［reader-granted］](items/tests-test_model_authorization-py--test_authorization_decisions-reader-granted--8acc803357.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［reader-pending］](items/tests-test_model_authorization-py--test_authorization_decisions-reader-pending--2ea0462712.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［reader-removed］](items/tests-test_model_authorization-py--test_authorization_decisions-reader-removed--938bdad091.md)　検査式 1 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_decisions［reader-revoked］](items/tests-test_model_authorization-py--test_authorization_decisions-reader-revoked--d822997f1c.md)　検査式 1 箇所

## ACCESS-031

同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。　[DEV-026](development-rules.md#dev-026)

- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［approver-draft］](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-draft--b7ff8c9199.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［approver-granted］](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-granted--a3abf16c3b.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［approver-pending］](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-pending--23cba9435c.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［approver-removed］](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-removed--2f395deb6e.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［approver-revoked］](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-revoked--cdc77b7cfa.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［outside-draft］](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-draft--5b795530f4.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［outside-granted］](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-granted--6a6cd086b1.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［outside-pending］](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-pending--0064389227.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［outside-removed］](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-removed--3e3d2ee04b.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［outside-revoked］](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-revoked--b174f7a771.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［owner-draft］](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-draft--7ac5d164b7.md)　検査式 8 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［owner-granted］](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-granted--156ecdc989.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［owner-pending］](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-pending--affbbad86b.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［owner-removed］](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-removed--17a1b62a2f.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［owner-revoked］](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-revoked--da102251fc.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［reader-draft］](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-draft--0cf7f64907.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［reader-granted］](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-granted--b5cc3c2dda.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［reader-pending］](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-pending--1cebd97b5e.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［reader-removed］](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-removed--47e6ad702d.md)　検査式 7 箇所
- 合格　[tests/test_model_authorization.py::test_authorization_http_replay［reader-revoked］](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-revoked--32b738a7fb.md)　検査式 7 箇所

## ACCESS-033

全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/architecture/test_api.py::test_openapi_permission_inventory](items/tests-architecture-test_api-py--test_openapi_permission_inventory-0546fda187.md)　検査式 4 箇所

## ACCESS-035

公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_task_share_routes](items/tests-architecture-test_portal-py--test_task_share_routes-13d703f0ee.md)　検査式 5 箇所

## ACCESS-040

非公開添付をキャッシュさせず、取消後の最初の取得で拒否し、機密URLを応答・ログに出さない。　[DEV-040](development-rules.md#dev-040)

- 合格　[tests/test_model_authorization.py::test_attachment_revocation_window](items/tests-test_model_authorization-py--test_attachment_revocation_window-d650417cfd.md)　検査式 6 箇所

## ACCESS-041

別接続で確定した取消・所属変更・新版公開を返却前に反映し、変更がなければ閲覧できる。　[DEV-026](development-rules.md#dev-026)

- 合格　[tests/test_model_authorization.py::test_revocation_during_read［replace-answers］](items/tests-test_model_authorization-py--test_revocation_during_read-replace-answers--d7e337b110.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［replace-attachment］](items/tests-test_model_authorization-py--test_revocation_during_read-replace-attachment--2f118fabcb.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［replace-document］](items/tests-test_model_authorization-py--test_revocation_during_read-replace-document--71d693378a.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［replace-search］](items/tests-test_model_authorization-py--test_revocation_during_read-replace-search--7416a34527.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［revoke-answers］](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-answers--d4df79ef4a.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［revoke-attachment］](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-attachment--882d02dfa4.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［revoke-document］](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-document--d8d7c55ec2.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［revoke-search］](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-search--2c1b9ce923.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［transfer-answers］](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-answers--747fd85317.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［transfer-attachment］](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-attachment--fe630d7592.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［transfer-document］](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-document--6335c08e4c.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［transfer-search］](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-search--88e5b658f1.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［unchanged-answers］](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-answers--09f7f8d769.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［unchanged-attachment］](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-attachment--a699dc7484.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［unchanged-document］](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-document--f9acfbacd6.md)　検査式 4 箇所
- 合格　[tests/test_model_authorization.py::test_revocation_during_read［unchanged-search］](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-search--c597ce9f43.md)　検査式 4 箇所

## ACCESS-044

文書管理者は未保存の条件で次回の公開・閲覧経路を試行し、旧申請と全保存行を変えずに確認できる。　[DEV-025](development-rules.md#dev-025)

- 合格　[tests/test_approval_preview.py::test_approval_preview](items/tests-test_approval_preview-py--test_approval_preview-647f759ad6.md)　検査式 34 箇所

## KNOW-001

入力を分割し推論失敗・欠落を検出する。　[DEV-044](development-rules.md#dev-044)

- 合格　[tests/test_embeddings.py::test_encoder](items/tests-test_embeddings-py--test_encoder-900c5959e3.md)　検査式 5 箇所

## KNOW-003

本文と質問が対応するときだけ版と節を付けて引用する。　[DEV-045](development-rules.md#dev-045)

- 合格　[tests/test_publication.py::test_answer](items/tests-test_publication-py--test_answer-b9f4eff7b8.md)　検査式 4 箇所

## KNOW-004

承認済み規程と版・節の引用から三値を再現し、失効した閲覧権を確認する。　[DEV-046](development-rules.md#dev-046)

- 合格　[tests/test_publication.py::test_grounded_review](items/tests-test_publication-py--test_grounded_review-a4b425798c.md)　検査式 11 箇所

## KNOW-007

規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。　[DEV-046](development-rules.md#dev-046)

- 合格　[tests/test_controls.py::test_decision_table](items/tests-test_controls-py--test_decision_table-1ddedf6192.md)　検査式 2 箇所

## KNOW-035

同じ検索語が公開・要申請文書にある場合の結果・節・引用・件数と直接取得を権限変更前後で照合する。　[DEV-045](development-rules.md#dev-045)

- 合格　[tests/test_model_authorization.py::test_search_revocation_projection](items/tests-test_model_authorization-py--test_search_revocation_projection-787c0d7a5b.md)　検査式 7 箇所

## KNOW-036

根拠不足の問い合わせは明示操作時だけ生成され、質問・本文や他人の受付番号を引き継がない。　[DEV-045](development-rules.md#dev-045)

- 合格　[tests/test_governance.py::test_answer_handoff_requires_owner](items/tests-test_governance-py--test_answer_handoff_requires_owner-db8782cd00.md)　検査式 12 箇所

## KNOW-042

実配布モデルの順位・原本引用・異版の縮退を同一ソースの証跡で検査し、欠落や異なるモデルの未検証を拒む。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard](items/tests-architecture-test_distribution-py--test_encoder_journey_evidence_guard-6c80f4a084.md)　検査式 11 箇所

## OPS-001

索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_individual_rollback](items/tests-architecture-test_infrastructure-py--test_individual_rollback-11f18c47b5.md)　検査式 3 箇所

## OPS-002

同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。　[DEV-047](development-rules.md#dev-047)

- 合格　[tests/test_operations.py::test_api_trace](items/tests-test_operations-py--test_api_trace-b0fdf09c60.md)　検査式 5 箇所

## OPS-006

移行は許可した実行ロールだけに再実行可能な権限を付ける。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/test_storage.py::test_migration](items/tests-test_storage-py--test_migration-fd638ec2a6.md)　検査式 7 箇所

## OPS-008

旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。　[DEV-022](development-rules.md#dev-022)

- 合格　[tests/test_storage.py::test_document_audit_scale](items/tests-test_storage-py--test_document_audit_scale-f92875a940.md)　検査式 1 箇所

## OPS-009

800件を超える公開文書と閲覧申請を複数の一括照会で読み、文書数に比例する個別SQLを防ぐ。　[DEV-021](development-rules.md#dev-021)

- 合格　[tests/test_storage.py::test_document_listing_query_budget](items/tests-test_storage-py--test_document_listing_query_budget-5abfb04234.md)　検査式 3 箇所

## OPS-010

API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_releases_and_errors](items/tests-architecture-test_infrastructure-py--test_releases_and_errors-ce375cca0a.md)　検査式 9 箇所

## OPS-011

文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_durable_storage](items/tests-architecture-test_infrastructure-py--test_durable_storage-868a98d643.md)　検査式 7 箇所

## OPS-012

業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。　[DEV-043](development-rules.md#dev-043)

- 合格　[tests/architecture/test_distribution.py::test_lambda_sources](items/tests-architecture-test_distribution-py--test_lambda_sources-7be4852141.md)　検査式 15 箇所

## OPS-013

エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。　[DEV-044](development-rules.md#dev-044)

- 合格　[tests/architecture/test_distribution.py::test_encoder_assets](items/tests-architecture-test_distribution-py--test_encoder_assets-8b132d4fe6.md)　検査式 4 箇所

## OPS-015

同じ接続依存から再現可能なLayerを生成し、CAが欠けた配布物を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_distribution.py::test_dsql_layer](items/tests-architecture-test_distribution-py--test_dsql_layer-4c4516988f.md)　検査式 6 箇所

## OPS-019

業務ログの全項目と列挙値を型から生成し、本番コードのログ出力を共通ロガーに限定する。　[DEV-047](development-rules.md#dev-047)

- 合格　[tests/architecture/test_design_docs.py::test_log_dictionary_and_writers](items/tests-architecture-test_design_docs-py--test_log_dictionary_and_writers-fe540b0acc.md)　検査式 4 箇所

## OPS-040

全バケットで用途・暗号化・TLSを検査し、公開入口・版・配備記録の権限混在を拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_bucket_protection](items/tests-architecture-test_infrastructure-py--test_bucket_protection-4c38ede33b.md)　検査式 1 箇所

## OPS-041

実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。　[DEV-003](development-rules.md#dev-003)

- 合格　[tests/test_operations.py::test_production_receipt](items/tests-test_operations-py--test_production_receipt-d875f1c604.md)　検査式 6 箇所

## OPS-042

同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。　[DEV-022](development-rules.md#dev-022)

- 合格　[tests/test_storage.py::test_wiki_scale_distribution_and_budget](items/tests-test_storage-py--test_wiki_scale_distribution_and_budget-ba002cd9bf.md)　検査式 3 箇所

## OPS-044

合成設定とソースを並べ替えても台帳が一致し、変更した方式を反映し未知の方式と秘密値を除外する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_crypto_inventory](items/tests-architecture-test_infrastructure-py--test_crypto_inventory-020cf536da.md)　検査式 7 箇所

## OPS-049

合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_stack_capacity](items/tests-architecture-test_infrastructure-py--test_stack_capacity-914d25eeae.md)　検査式 7 箇所

## OPS-050

合成の隔離先・時点・費用を照合し、誤指定、古い復元点による権限復活、DBと原本不一致を拒否し、実HTTPとRPO/RTOの局所実測を確認する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_isolated_recovery](items/tests-architecture-test_infrastructure-py--test_isolated_recovery-5c963edacc.md)　検査式 29 箇所

## OPS-054

合成テンプレートの文字列置換から実資源の依存をたどり、エスケープと別名を依存に含めない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies](items/tests-architecture-test_infrastructure-py--test_capacity_substitution_dependencies-aff1cd4308.md)　検査式 2 箇所

## OPS-055

通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。　[DEV-048](development-rules.md#dev-048)

- 合格　[tests/test_operations.py::test_failure_batch_resume](items/tests-test_operations-py--test_failure_batch_resume-1e6b0d0248.md)　検査式 9 箇所

## OPS-056

APIの全操作と配備先のログ経路を照合し、通知漏れ・再帰と配備設定の転載を防ぐ。　[DEV-047](development-rules.md#dev-047)

- 合格　[tests/architecture/test_infrastructure.py::test_log_inventory_routes](items/tests-architecture-test_infrastructure-py--test_log_inventory_routes-3e22e94b5d.md)　検査式 23 箇所

## OPS-057

配備対象の判定だけを成功とせず、スタックの実行・出力と同じ版の本番確認がそろった時だけ完了にする。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_verification.py::test_deployed_output_requires_stack_result](items/tests-architecture-test_verification-py--test_deployed_output_requires_stack_result-b4b3434f09.md)　検査式 10 箇所

## OPS-058

要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。　[DEV-022](development-rules.md#dev-022)

- 合格　[tests/test_storage.py::test_audit_trace_lookup](items/tests-test_storage-py--test_audit_trace_lookup-a403f50878.md)　検査式 26 箇所

## OPS-061

同一実行の重複障害だけをまとめて調査時間帯と安全な絞り込み先を示し、別相関・長大入力・通知元外を混入させない。　[DEV-048](development-rules.md#dev-048)

- 合格　[tests/test_operations.py::test_incident_batch_summary](items/tests-test_operations-py--test_incident_batch_summary-ae4df6caca.md)　検査式 16 箇所

## OPS-062

型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。　[DEV-047](development-rules.md#dev-047)

- 合格　[tests/architecture/test_infrastructure.py::test_log_writer_runbook](items/tests-architecture-test_infrastructure-py--test_log_writer_runbook-b0707d1ac5.md)　検査式 21 箇所

## OPS-064

合成したAWSの入口・本文・索引・ロールを実際の参照と照合し、欠落・誤接続・古い証跡を拒む。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan](items/tests-architecture-test_infrastructure-py--test_synthetic_lifecycle_plan-17b6cd559a.md)　検査式 12 箇所

## OPS-070

合成した全資源の構築パス・用途と実管理タグを照合し、補助・タグ非対応、保持資源の論理IDを識別する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_resource_ownership_inventory](items/tests-architecture-test_infrastructure-py--test_resource_ownership_inventory-0a0007a370.md)　検査式 26 箇所

## OPS-071

実配布フォルダとZIPの展開サイズをLambdaと付属レイヤーへ結び、未観測・版ずれ・未登録を合格扱いしない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_capacity_asset_manifest](items/tests-architecture-test_infrastructure-py--test_capacity_asset_manifest-b6bf24ff2c.md)　検査式 11 箇所

## OPS-072

公式固定上限とアカウント固有割当を混同せず、境界値・超過・未取得・計測元不明を別々に扱う。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_capacity_quota_boundaries](items/tests-architecture-test_infrastructure-py--test_capacity_quota_boundaries-2689904506.md)　検査式 8 箇所

## PUB-033

保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_editor_preview_contract](items/tests-architecture-test_portal-py--test_editor_preview_contract-5f9bb5b445.md)　検査式 5 箇所

## PUB-037

本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。　[DEV-019](development-rules.md#dev-019)

- 合格　[tests/test_storage.py::test_publication_interruptions](items/tests-test_storage-py--test_publication_interruptions-6cab2b1cbe.md)　検査式 12 箇所

## PUB-041

権限外の文書を除いて文書と公開通知をID順に区切り、名簿の取得範囲とページの境界を照合する。　[DEV-021](development-rules.md#dev-021)

- 合格　[tests/test_storage.py::test_document_windows](items/tests-test_storage-py--test_document_windows-4a55c21f3a.md)　検査式 8 箇所

## PUB-048

受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。掲載停止中は承認結果と公開履歴で停止対象の版を旧版と区別できる。通常の改訂では閲覧を続けられ、閲覧範囲の変更後は再承認で同じ版を読める。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_publication_control_explains_each_effect](items/tests-architecture-test_portal-py--test_publication_control_explains_each_effect-5065600195.md)　検査式 14 箇所

## QA-001

新しいパッケージを加えるときは依存できる相手を明示する。　[DEV-013](development-rules.md#dev-013) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_dependencies.py::test_all_packages_have_dependency_rules](items/tests-architecture-test_dependencies-py--test_all_packages_have_dependency_rules-4a305c8813.md)　検査式 1 箇所

## QA-002

各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。　[DEV-013](development-rules.md#dev-013) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［agent］](items/tests-architecture-test_dependencies-py--test_package_dependencies-agent--0151809403.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［backend］](items/tests-architecture-test_dependencies-py--test_package_dependencies-backend--4e12b09d33.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［database］](items/tests-architecture-test_dependencies-py--test_package_dependencies-database--7262b67e96.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［frontend］](items/tests-architecture-test_dependencies-py--test_package_dependencies-frontend--922e9dfb5c.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［infra］](items/tests-architecture-test_dependencies-py--test_package_dependencies-infra--b94fe01c86.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［model］](items/tests-architecture-test_dependencies-py--test_package_dependencies-model--522e26482a.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_package_dependencies［tools］](items/tests-architecture-test_dependencies-py--test_package_dependencies-tools--d51f62acc1.md)　検査式 1 箇所

## QA-003

別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。　[DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［agent/src/retrieval.py-from . import semantic-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-agent-src-retrieval-py-from---7073162d50.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［agent/src/search.py-from ...database.src import store-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-agent-src-search-py-from----d-468b2e94f2.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［backend/src/wiki.py-from ...database.src.store import uid-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from----d-9ed6683f4b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［backend/src/wiki.py-from packages import agent, frontend-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from-pack-f6402dd9c5.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［backend/src/wiki.py-from packages.model.encoder import handler-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from-pack-a43fe58b90.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［database/src/store.py-def read():\n    import fastapi as api-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-database-src-store-py-def-rea-53b7b33ba1.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/actions/attachment_download.py-from pages.workspace import download-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--9772f76081.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/actions/markdown_import.py-from .editor import unmasked_links-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--4456b16917.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/actions/markdown_import.py-from editor import unmasked_links-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--e7cf994ddd.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/actions/reader_ai.py-from pages.reader import remember_reader_position-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--ac0631be15.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/actions/reader_ai.py-from runtime.reader_state import begin_reader_request-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--6ea46cc918.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/app.py-from pages.workspace import content-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-app-py-f-02217bc76e.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/components/controls.py-from components.ui import state-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-b1508e12cd.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/components/controls.py-from packages.database.src import store-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-9b90599bcf.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/components/controls.py-from pages.reader import reader-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-682fff1bb8.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/components/ui.py-from components.controls import operation-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-632116580f.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/components/ui.py-from pages.workspace import content-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-d9079c3338.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/editor.py-from .markdown_import import unmasked_links-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-editor-p-af693f5bd7.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/editor.py-from rich_editor import rich_controls-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-editor-p-6f831ff77c.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_format.py-from editor import markdown_emphasis_runs-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-bb1355f80c.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_format.py-from native_grid_ui import Editor-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-1b84670c2b.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_format.py-from packages.model.src.spreadsheet_display import MARKDOWN_EMPHASIS-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-84c0643c35.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_grid_ui.py-from native_grid import Grid-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_g-60e02b747c.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_grid_ui.py-from native_inline_ui import render-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_g-8c2a6f3c6e.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_inline_ui.py-from native_grid_ui import Editor-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-f6b917b1bc.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_inline_ui.py-from native_state import lookup, pending-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-1c2d01bddc.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_inline_ui.py-from native_table_ui import lookup-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-4db04c2838.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_state.py-from native_table_ui import controls-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_s-edd67e38e2.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_state.py-from native_tables import collect-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_s-10de34cf98.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_table_ui.py-from native_state import lookup-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-bf06278f8b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_table_ui.py-from pages.workspace import save-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-2c6a5578e5.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/native_tables.py-from native_table_ui import controls-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-3ca4598f36.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/manual.py-from runtime.articles import matches-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-ma-b4b5a1098d.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/reader.py-from actions.reader_ai import ask_reader-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-re-461eface10.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/review_ui.py-from .workspace import content-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-re-17c47ba9d3.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/workspace.py-from actions.attachment_download import transfer_attachment-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-416c94359b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/workspace.py-from rich_editor import rich_controls-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-eae04859b8.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/pages/workspace.py-from runtime.organization_inputs import eligible_parents-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-f016e7acb6.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/rich_editor.py-from editor import visual_blocks-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-1a8095e7de.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/rich_editor.py-from native_inline_ui import InlineEditor-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-8be6433ff6.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/rich_editor.py-from native_tables import MARKER-False］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-a21a65a0fd.md)　検査式 1 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/rich_editor.py-from pages.workspace import content-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-3f3bafc067.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/runtime/articles.py-from pages.manual import guides-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--ed3b8c9627.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/runtime/organization_inputs.py-from pages.workspace import save_group-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--bfacb26499.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［frontend/src/web_app/runtime/reader_state.py-from actions.reader_ai import ask_reader-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--e3d4ccf979.md)　検査式 2 箇所
- 合格　[tests/architecture/test_dependencies.py::test_dependency_rule_examples［model/src/decision.py-import onnxruntime-True］](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-model-src-decision-py-import--1b3c6c0fe0.md)　検査式 2 箇所

## QA-004

レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。　[DEV-049](development-rules.md#dev-049)

- 合格　[tests/architecture/test_item_evidence.py::test_item_evidence](items/tests-architecture-test_item_evidence-py--test_item_evidence-ccb186b8a6.md)　検査式 23 箇所

## QA-005

認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。　[DEV-010](development-rules.md#dev-010)

- 合格　[tests/architecture/test_item_evidence.py::test_sanitized_observations](items/tests-architecture-test_item_evidence-py--test_sanitized_observations-0af646c59c.md)　検査式 1 箇所

## QA-006

仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_design_docs.py::test_generated_design](items/tests-architecture-test_design_docs-py--test_generated_design-70ec1ecf77.md)　検査式 46 箇所

## QA-007

レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。　[DEV-031](development-rules.md#dev-031)

- 合格　[tests/architecture/test_design_docs.py::test_formal_docs](items/tests-architecture-test_design_docs-py--test_formal_docs-dc913fdb09.md)　検査式 2 箇所

## QA-008

マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。　[DEV-017](development-rules.md#dev-017) [DEV-018](development-rules.md#dev-018) [DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_verification.py::test_required_verification_jobs](items/tests-architecture-test_verification-py--test_required_verification_jobs-184ce1e3a3.md)　検査式 19 箇所

## QA-009

仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。　[DEV-027](development-rules.md#dev-027)

- 合格　[tests/architecture/test_verification.py::test_generated_contracts](items/tests-architecture-test_verification-py--test_generated_contracts-5c426bca03.md)　検査式 14 箇所

## QA-010

配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_verification.py::test_evidence_fan_in](items/tests-architecture-test_verification-py--test_evidence_fan_in-4e7a732bc8.md)　検査式 57 箇所

## QA-011

仕様の成功応答・未認証・入力エラーを照合し、本人の閲覧履歴は識別子を載せず件数と検査式を確認できる。　[DEV-052](development-rules.md#dev-052)

- 合格　[tests/architecture/test_http_evidence.py::test_contract_evidence](items/tests-architecture-test_http_evidence-py--test_contract_evidence-b010a11545.md)　検査式 16 箇所

## QA-012

基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_http_evidence.py::test_package_coverage_gate［backend-covered_branches］](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-backend-covered_branches--5c45e1d3f2.md)　検査式 8 箇所
- 合格　[tests/architecture/test_http_evidence.py::test_package_coverage_gate［backend-covered_lines］](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-backend-covered_lines--2ec0d4a061.md)　検査式 8 箇所
- 合格　[tests/architecture/test_http_evidence.py::test_package_coverage_gate［infra-covered_branches］](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-infra-covered_branches--d9fbc1e4d6.md)　検査式 9 箇所
- 合格　[tests/architecture/test_http_evidence.py::test_package_coverage_gate［infra-covered_lines］](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-infra-covered_lines--08a3c39e51.md)　検査式 22 箇所

## QA-013

すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。　[DEV-027](development-rules.md#dev-027)

- 合格　[tests/architecture/test_verification.py::test_objective_mapping](items/tests-architecture-test_verification-py--test_objective_mapping-2dadf19abc.md)　検査式 3 箇所

## QA-014

レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_quality_gates.py::test_gate_results［cancelled］](items/tests-architecture-test_quality_gates-py--test_gate_results-cancelled--b590f14ace.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_results［failure］](items/tests-architecture-test_quality_gates-py--test_gate_results-failure--645ff6950f.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_results［missing］](items/tests-architecture-test_quality_gates-py--test_gate_results-missing--dfdeee7508.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_results［skipped］](items/tests-architecture-test_quality_gates-py--test_gate_results-skipped--ec596c8d36.md)　検査式 1 箇所

## QA-015

異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［event］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-event--a310e728f8.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［file］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-file--af8b200ce5.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［pr］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-pr--1252cf5263.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［repository］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-repository--69ff5fb5cd.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［run］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-run--623d41a6d8.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_evidence_identity［sha］](items/tests-architecture-test_quality_gates-py--test_evidence_identity-sha--b1594b3f96.md)　検査式 1 箇所

## QA-016

掲載版の手編集・欠落・余剰を、空の出力先から再生成した版との差分で特定する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_quality_gates.py::test_reproducible_outputs［\u4f59\u5270］](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u4f59-u5270--483da71797.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_reproducible_outputs［\u624b\u7de8\u96c6］](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u624b-u7de8-u96c6--08ae9adcd4.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_reproducible_outputs［\u6b20\u843d］](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u6b20-u843d--88052e8b92.md)　検査式 1 箇所

## QA-017

運用担当者はIDの再利用、公開操作の未対応、理由のない受入変更を検出できる。　[DEV-001](development-rules.md#dev-001)

- 合格　[tests/architecture/test_quality_gates.py::test_requirement_changes](items/tests-architecture-test_quality_gates-py--test_requirement_changes-697af22cd7.md)　検査式 6 箇所

## QA-018

未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。　[DEV-016](development-rules.md#dev-016)

- 合格　[tests/architecture/test_quality_gates.py::test_source_placement](items/tests-architecture-test_quality_gates-py--test_source_placement-3f2428793a.md)　検査式 13 箇所

## QA-019

試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。　[DEV-003](development-rules.md#dev-003)

- 合格　[tests/architecture/test_quality_gates.py::test_release_selection](items/tests-architecture-test_quality_gates-py--test_release_selection-b9e16297b4.md)　検査式 2 箇所

## QA-020

全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_quality_gates.py::test_gate_layout［README.md］](items/tests-architecture-test_quality_gates-py--test_gate_layout-README-md--e1c9506858.md)　検査式 4 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_layout［packages/infra/app.py］](items/tests-architecture-test_quality_gates-py--test_gate_layout-packages-infra-app-py--44d093f62f.md)　検査式 4 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_layout［tests/test_api.py］](items/tests-architecture-test_quality_gates-py--test_gate_layout-tests-test_api-py--82d55d74a0.md)　検査式 4 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_layout［unknown］](items/tests-architecture-test_quality_gates-py--test_gate_layout-unknown--a561728e9f.md)　検査式 4 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_gate_layout［uv.lock］](items/tests-architecture-test_quality_gates-py--test_gate_layout-uv-lock--551d78da2d.md)　検査式 4 箇所

## QA-021

証跡公開は照合済みのチェックアウト・統合イベント・一件のマージ済みPRだけを受け入れる。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_archive_lineage](items/tests-architecture-test_quality_gates-py--test_archive_lineage-5f61ee7f68.md)　検査式 11 箇所

## QA-022

運用担当者は条件ごとに未実行・部分実行・検査式未実行・不合格・対象外・成功を区別できる。　[DEV-049](development-rules.md#dev-049)

- 合格　[tests/architecture/test_quality_gates.py::test_condition_results](items/tests-architecture-test_quality_gates-py--test_condition_results-9d5d669a73.md)　検査式 4 箇所

## QA-023

引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡でき、同じmainの全検査成功を待ち、古い版は配備しない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_policy_provenance](items/tests-architecture-test_quality_gates-py--test_policy_provenance-a28d18596b.md)　検査式 3 箇所

## QA-024

公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_design_docs.py::test_public_module_descriptions](items/tests-architecture-test_design_docs-py--test_public_module_descriptions-d4f18dc568.md)　検査式 26 箇所

## QA-025

最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。　[DEV-007](development-rules.md#dev-007) [DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u30d5\u30a1\u30a4\u30eb\u91cd\u8907］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u30d5-u30a1-u30a4-u30eb-u91cd-u89-0cc44f3354.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u4e0b\u66f8\u304d\u518d\u9001\u8a3c\u8de1\u5168\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u4e0b-u66f8-u304d-u518d-u9001-u8a-3f3bcf3728.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u4e0b\u66f8\u304d\u518d\u9001\u8a3c\u8de1\u5358\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u4e0b-u66f8-u304d-u518d-u9001-u8a-11fbffe196.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5168\u4f53\u3067\u5bfe\u8c61\u5916\u88dc\u586b］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u3067-u5bfe-u8c61-u59-5c0543f877.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5168\u4f53\u306e\u884c\u8a73\u7d30\u4e0d\u4e00\u81f4］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u306e-u884c-u8a73-u7d-4ff1706f9e.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5168\u4f53\u306e\u8a73\u7d30\u6b20\u843d］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u306e-u8a73-u7d30-u6b-338f98ed7d.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5168\u4f53\u30d5\u30a1\u30a4\u30eb\u6b20\u843d］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u30d5-u30a1-u30a4-u30-efc994bc7e.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5168\u4f53\u5206\u5c90\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u5206-u5c90-u6b20-u6e-d90707f78d.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5206\u5272\u64ae\u5f71\u5358\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5206-u5272-u64ae-u5f71-u5358-u4f-3339740f21.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5206\u5c90\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5206-u5c90-u4e0d-u8db3--d9b541cfb3.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5225SHA］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5225SHA--b96cf5dc6b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5225\u5b9f\u6e2c\u5143］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5225-u5b9f-u6e2c-u5143--8b886ff05c.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5358\u4f53\u3067\u5bfe\u8c61\u5916\u88dc\u586b］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u3067-u5bfe-u8c61-u59-cfa8e40468.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5358\u4f53\u306e\u5206\u5c90\u8a73\u7d30\u91cd\u8907］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u306e-u5206-u5c90-u8a-29eda6c739.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5358\u4f53\u30d5\u30a1\u30a4\u30eb\u6b20\u843d］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u30d5-u30a1-u30a4-u30-b87a77406d.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5358\u4f53\u500b\u5225\u5206\u5c90\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u500b-u5225-u5206-u5c-2464acefc9.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5358\u4f53\u5206\u5c90\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u5206-u5c90-u6b20-u6e-32e3b9416d.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u5bfe\u5fdc\u6761\u4ef6\u306a\u3057］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5bfe-u5fdc-u6761-u4ef6-u306a-u30-3857da28a9.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u65b0\u898f\u500b\u5225\u5206\u5c90\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u65b0-u898f-u500b-u5225-u5206-u5c-e2ef9b17d2.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u65b0\u898f\u5358\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u65b0-u898f-u5358-u4f53-u6b20-u6e-44ada08a0b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u672a\u5b9f\u884c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u672a-u5b9f-u884c--5283172346.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u672c\u756a\u7de8\u96c6\u8a31\u53ef\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u672c-u756a-u7de8-u96c6-u8a31-u53-b54f06ab2c.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u6761\u4ef6\u6b20\u843d］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6761-u4ef6-u6b20-u843d--5d8d976976.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u691c\u67fb\u5668\u5168\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5168-u4f53-u6b-27032614e7.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u691c\u67fb\u5668\u5168\u4f53\u884c\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5168-u4f53-u88-10e0a9737b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u691c\u67fb\u5668\u5358\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5358-u4f53-u6b-81bfaac0b5.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u691c\u67fb\u5668\u5358\u4f53\u884c\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5358-u4f53-u88-cfdb1a02a4.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u691c\u67fb\u5f0f\u672a\u5b9f\u884c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5f0f-u672a-u5b9f-u88-f00b2a6d6b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u6a5f\u80fd\u8a3c\u8de1\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6a5f-u80fd-u8a3c-u8de1-u6b20-u6e-6cf3ff42be.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u6b63\u5e38］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6b63-u5e38--aa7a437202.md)　検査式 8 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u753b\u9762\u5168\u4f53\u5206\u5c90\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5168-u4f53-u5206-u5c-128beef100.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u753b\u9762\u5168\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5168-u4f53-u6b20-u6e-9fb619ee5b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u753b\u9762\u5358\u4f53\u5206\u5c90\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5358-u4f53-u5206-u5c-4ca1686e9b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u753b\u9762\u5358\u4f53\u6b20\u6e2c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5358-u4f53-u6b20-u6e-8413e639a1.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u7a7a\u8a08\u753b］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u7a7a-u8a08-u753b--19664e1e64.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u884c\u4e0d\u8db3］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u884c-u4e0d-u8db3--26b334aabe.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u90e8\u5206\u5b9f\u884c］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u90e8-u5206-u5b9f-u884c--7bdfea34d5.md)　検査式 1 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_acceptance_verdict［\u91cd\u8907\u8a08\u753b］](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u91cd-u8907-u8a08-u753b--9db0ad6fe6.md)　検査式 1 箇所

## QA-026

一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_archive_recovery](items/tests-architecture-test_quality_gates-py--test_archive_recovery-ab6412e0ba.md)　検査式 63 箇所

## QA-027

通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_evidence_write_permissions](items/tests-architecture-test_quality_gates-py--test_evidence_write_permissions-e025fb3b32.md)　検査式 6 箇所

## QA-028

Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。　[DEV-018](development-rules.md#dev-018)

- 合格　[tests/architecture/test_verification.py::test_sdk_type_detection](items/tests-architecture-test_verification-py--test_sdk_type_detection-4f7a4e4593.md)　検査式 3 箇所

## QA-030

JSON応答と添付のバイナリ契約を登録し、誤った成功応答と未登録の操作を拒否する。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/architecture/test_api.py::test_response_schema_contract](items/tests-architecture-test_api-py--test_response_schema_contract-b2da4163e5.md)　検査式 36 箇所

## QA-031

依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。　[DEV-009](development-rules.md#dev-009)

- 合格　[tests/architecture/test_quality_gates.py::test_dependency_artifacts](items/tests-architecture-test_quality_gates-py--test_dependency_artifacts-d8ea946b99.md)　検査式 6 箇所

## QA-032

差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_quint_shard_plan](items/tests-architecture-test_quality_gates-py--test_quint_shard_plan-d468d94aff.md)　検査式 13 箇所

## QA-033

変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。　[DEV-004](development-rules.md#dev-004)

- 合格　[tests/architecture/test_quality_gates.py::test_mutation_judgement](items/tests-architecture-test_quality_gates-py--test_mutation_judgement-be05c1b50a.md)　検査式 11 箇所

## QA-034

配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。　[DEV-002](development-rules.md#dev-002) [DEV-020](development-rules.md#dev-020) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_dependencies.py::test_source_safety](items/tests-architecture-test_dependencies-py--test_source_safety-f863256564.md)　検査式 8 箇所

## QA-035

通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。　[DEV-005](development-rules.md#dev-005)

- 合格　[tests/architecture/test_quality_gates.py::test_repository_hooks](items/tests-architecture-test_quality_gates-py--test_repository_hooks-25f687b5cf.md)　検査式 6 箇所

## QA-036

失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。　[DEV-003](development-rules.md#dev-003)

- 合格　[tests/architecture/test_quality_gates.py::test_retry_selection](items/tests-architecture-test_quality_gates-py--test_retry_selection-8554c91615.md)　検査式 8 箇所

## QA-037

配布物の不足・旧資材・内容差と準備済み依存の改変をオフラインで検出する。　[DEV-006](development-rules.md#dev-006)

- 合格　[tests/architecture/test_distribution.py::test_offline_inventory](items/tests-architecture-test_distribution-py--test_offline_inventory-e427928dbf.md)　検査式 3 箇所

## QA-038

同じ障害例で修正前後の検査式と既存の正常例を照合し、誤合格・誤不合格・証跡を別々に集計する。　[DEV-008](development-rules.md#dev-008)

- 合格　[tests/architecture/test_quality_gates.py::test_regression_control](items/tests-architecture-test_quality_gates-py--test_regression_control-9949ec2f78.md)　検査式 5 箇所

## QA-039

固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。　[DEV-009](development-rules.md#dev-009)

- 合格　[tests/architecture/test_quality_gates.py::test_audit_outcomes](items/tests-architecture-test_quality_gates-py--test_audit_outcomes-b918749ae8.md)　検査式 2 箇所

## QA-040

配布対象の欠測と定数・自己比較・明らかに到達しない検査式を拒み、期待例外を区別する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_quality_gates.py::test_coverage_inventory](items/tests-architecture-test_quality_gates-py--test_coverage_inventory-9968a0b8c4.md)　検査式 4 箇所

## QA-041

複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。　[DEV-010](development-rules.md#dev-010)

- 合格　[tests/architecture/test_http_evidence.py::test_masked_http_trace](items/tests-architecture-test_http_evidence-py--test_masked_http_trace-a60b8785bb.md)　検査式 16 箇所

## QA-042

型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。　[DEV-027](development-rules.md#dev-027)

- 合格　[tests/architecture/test_quality_gates.py::test_requirement_catalog](items/tests-architecture-test_quality_gates-py--test_requirement_catalog-719ee40eca.md)　検査式 9 箇所

## QA-043

開発規則の検査先と実行を確認し、規則番号や理由のない抑止、合格扱いの未実行を拒否する。　[DEV-011](development-rules.md#dev-011)

- 合格　[tests/architecture/test_quality_gates.py::test_rule_inventory](items/tests-architecture-test_quality_gates-py--test_rule_inventory-2a7c7da4e3.md)　検査式 4 箇所

## QA-044

各公開操作の中断・逆順・重複と、認可の未知操作、古い所属と権限拡大を検出する。　[DEV-031](development-rules.md#dev-031)

- 合格　[tests/architecture/test_quality_gates.py::test_replay_order](items/tests-architecture-test_quality_gates-py--test_replay_order-0b9baf5660.md)　検査式 5 箇所

## QA-045

第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_quality_gates.py::test_requirement_history](items/tests-architecture-test_quality_gates-py--test_requirement_history-834b8fcc20.md)　検査式 7 箇所

## QA-046

合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_design_docs.py::test_browser_contract](items/tests-architecture-test_design_docs-py--test_browser_contract-9eba0ba122.md)　検査式 18 箇所

## QA-047

OpenAPIの必須・長さ・添付形式と実際の受付を照合し、不正入力で版や監査を増やさない。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/test_http_contracts.py::test_openapi_boundaries](items/tests-test_http_contracts-py--test_openapi_boundaries-ddd9d602a1.md)　検査式 6 箇所

## QA-048

認証拒否・秘匿・入力拒否・内部障害の形式を検査し、OpenAPIとHTTPの対応漏れを検出する。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/test_http_contracts.py::test_openapi_error_shapes](items/tests-test_http_contracts-py--test_openapi_error_shapes-35c9423e21.md)　検査式 5 箇所

## QA-049

画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。　[DEV-014](development-rules.md#dev-014) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_dependencies.py::test_packaged_references](items/tests-architecture-test_dependencies-py--test_packaged_references-4d5396672b.md)　検査式 14 箇所

## QA-050

合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_infra_in_process](items/tests-architecture-test_infrastructure-py--test_infra_in_process-c571a11121.md)　検査式 40 箇所

## QA-051

配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。　[DEV-016](development-rules.md#dev-016)

- 合格　[tests/architecture/test_distribution.py::test_encoder_unit_guard](items/tests-architecture-test_distribution-py--test_encoder_unit_guard-d0f9b1597a.md)　検査式 12 箇所

## QA-052

出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance](items/tests-architecture-test_distribution-py--test_reader_panel_distribution_provenance-e7342bba7d.md)　検査式 7 箇所

## QA-053

掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。　[DEV-010](development-rules.md#dev-010)

- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［authorization］](items/tests-architecture-test_distribution-py--test_published_image_privacy-authorization--4ea4677a07.md)　検査式 3 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［clean］](items/tests-architecture-test_distribution-py--test_published_image_privacy-clean--3e88ebfaae.md)　検査式 11 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［control］](items/tests-architecture-test_distribution-py--test_published_image_privacy-control--f3dab64339.md)　検査式 2 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［email］](items/tests-architecture-test_distribution-py--test_published_image_privacy-email--5c1ab4169f.md)　検査式 3 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［fixture］](items/tests-architecture-test_distribution-py--test_published_image_privacy-fixture--cdb39c3835.md)　検査式 3 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［jwt］](items/tests-architecture-test_distribution-py--test_published_image_privacy-jwt--0eceb02c76.md)　検査式 3 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［legacy-python］](items/tests-architecture-test_distribution-py--test_published_image_privacy-legacy-python--35ede81b92.md)　検査式 1 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［no-directory］](items/tests-architecture-test_distribution-py--test_published_image_privacy-no-directory--ffb1d50a58.md)　検査式 2 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［no-images］](items/tests-architecture-test_distribution-py--test_published_image_privacy-no-images--de3c7cb6f2.md)　検査式 2 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［ocr-error］](items/tests-architecture-test_distribution-py--test_published_image_privacy-ocr-error--b0dc00069c.md)　検査式 2 箇所
- 合格　[tests/architecture/test_distribution.py::test_published_image_privacy［ocr-timeout］](items/tests-architecture-test_distribution-py--test_published_image_privacy-ocr-timeout--e2b91e4acb.md)　検査式 2 箇所

## QA-054

ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_quality_gates.py::test_browser_run_inventory](items/tests-architecture-test_quality_gates-py--test_browser_run_inventory-6ea0fefedb.md)　検査式 17 箇所

## QA-055

画面の計測は同じ版・全工程の実行明細だけを受け入れ、空や別版を拒否する。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements](items/tests-architecture-test_browser_python_trace-py--test_browser_python_trace_rejects_stale_or_incomple-693e8cc62e.md)　検査式 3 箇所

## QA-056

4工程の計測を独立に記録し、生成物や空の計測を合格に混ぜない。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate](items/tests-architecture-test_browser_python_trace-py--test_browser_python_trace_keeps_source_and_runtime_-1959bd20b2.md)　検査式 10 箇所

## QA-057

Lambda配布生成は単体と固定ロックからの実ビルドを別々に判定し、未達・欠測・別の版を拒否する。　[DEV-006](development-rules.md#dev-006) [DEV-043](development-rules.md#dev-043)

- 合格　[tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate](items/tests-architecture-test_distribution-py--test_lambda_build_coverage_keeps_runtime_and_unit_separate-cbd23dc541.md)　検査式 12 箇所

## QA-058

実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。　[DEV-049](development-rules.md#dev-049)

- 合格　[tests/architecture/test_quality_gates.py::test_assertion_execution［numbers0-missing0］](items/tests-architecture-test_quality_gates-py--test_assertion_execution-numbers0-missing0--0c378f2686.md)　検査式 9 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_assertion_execution［numbers1-missing1］](items/tests-architecture-test_quality_gates-py--test_assertion_execution-numbers1-missing1--b2bc42c6c7.md)　検査式 9 箇所

## QA-059

二度実行した行や分岐を一度だけ数え、未計測ファイルと別局面の分母を保つ。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_across_reload](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_across_reload-3ccee0bda7.md)　検査式 6 箇所

## QA-060

件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u30d5\u30a1\u30a4\u30eb\u6b20\u843d-\u7db2\u7f85\u7387\u30d5\u30a1\u30a4\u30eb\u6b20\u843d］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-a40c09fc5b.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5206\u5c90\u6570\u306e\u6c34\u5897\u3057-\u4ef6\u6570\u304c\u4e0d\u4e00\u81f4］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-1ed7e76788.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5408\u8a08\u304c\u7570\u306a\u308b-\u5408\u8a08\u3068\u660e\u7d30］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-a6fce600ff.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u540c\u3058\u4ef6\u6570\u306e\u5225\u5206\u5c90-\u8a08\u6e2c\u3059\u308b\u4f4d\u7f6e\u3084\u9664\u5916］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-6781138183.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u540c\u3058\u5c0e\u7dda-\u8a08\u6e2c\u304c\u91cd\u8907］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-6bf7a04e5a.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5b9f\u884c\u4f4d\u7f6e\u306e\u4e8c\u91cd-\u6b20\u843d\u307e\u305f\u306f\u91cd\u8907］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-c7eeb8ecd5.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5b9f\u884c\u74b0\u5883-\u8a08\u6e2c\u74b0\u5883］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-5ee85057aa.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5c0e\u7dda\u540d\u306a\u3057-\u8a08\u6e2c\u5c0e\u7dda］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-b759c46865.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5f79\u5272\u5225\u306e\u5c40\u9762\u6b20\u843d-\u5f79\u5272\u5225］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-36d5b814e0.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u5fa9\u5143\u306a\u3057-\u4fdd\u5b58\u30fb\u5fa9\u5143］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-f6eec1051e.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u672a\u8a08\u6e2c\u884c\u3092\u5408\u683c\u306b\u3059\u308b-\u672a\u8a08\u6e2c\u30d5\u30a1\u30a4\u30eb\u306b\u5b9f\u884c\u4f4d\u7f6e］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-42cfc21bdc.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u7248-\u7570\u306a\u308b\u7248］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-9c2f68d06e.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u8a08\u6e2c\u5bfe\u8c61\u306e\u91cd\u8907-\u5b9f\u884c\u3055\u308c\u305f\u30d5\u30a1\u30a4\u30eb］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-ec55831009.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u914d\u5e03\u306e\u5909\u66f4-\u914d\u5e03\u30d5\u30a1\u30a4\u30eb\u304c\u4e0d\u6b63］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-1b48212620.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records［\u914d\u5e03\u5916\u306e\u30d1\u30b9-\u8a08\u6e2c\u5bfe\u8c61\u306e\u30d1\u30b9］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-2e4585a0bd.md)　検査式 1 箇所

## QA-061

実行結果がないか、全ファイルの分岐分母が空の場合は、比率を出さない。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_refuses_empty_measurements](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_refuses_empty_measu-345927411d.md)　検査式 2 箇所

## QA-062

集計結果に実行した局面を記録し、すでにある結果を上書きしない。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_cli_keeps_existing-16bc3024ef.md)　検査式 3 箇所

## QA-063

どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory［options0-\u78ba\u5b9a\u30b3\u30df\u30c3\u30c8\u306e\u914d\u5e03Python］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-650b5b4ccb.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory［options1-\u5bfe\u8c61\u306e\u30cf\u30c3\u30b7\u30e5］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-b741b41334.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory［options2-\u53d6\u5f97\u3067\u304d\u307e\u305b\u3093］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-0fae052687.md)　検査式 1 箇所
- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory［options3-\u4f59\u5206］](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-aff0b76779.md)　検査式 1 箇所

## QA-064

規程の提案・承認・判定・再現がそろうときだけ、実行位置の和集合を集計する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_rule_review_counts_distinct_stages](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_rule_review_counts_distin-97d6d44107.md)　検査式 4 箇所

## QA-065

閉じた証跡に既存と追加導線の実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_archive_binds_workflows_t-f0fc400076.md)　検査式 18 箇所

## QA-066

計測に必要な資材だけを固定URL・ハッシュで取得し、内容やパスが異なる資材を拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_wheels_are_pinned-7e469b703b.md)　検査式 10 箇所

## QA-067

通常版・計測版の利用集計は別々のDBとポートで走り、終了時に両方停止する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_usage_has_independent_fixtures](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_usage_has_independent_fix-34ad2951d5.md)　検査式 3 箇所

## QA-068

境界検査の拒否内容は掲載せず、実行した式と経路が違う応答を拒否する。　[DEV-052](development-rules.md#dev-052)

- 合格　[tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response［test_invalid_body-422］](items/tests-architecture-test_http_evidence-py--test_boundary_receipt_requires_same_response-test_invalid_-55ad385bd3.md)　検査式 8 箇所
- 合格　[tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response［test_login_required-401］](items/tests-architecture-test_http_evidence-py--test_boundary_receipt_requires_same_response-test_login_re-4886558396.md)　検査式 8 箇所

## QA-069

デモの9場面を3つの幅で比べ、切り抜きや誤った版・差し替え画像を証跡に載せない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image](items/tests-architecture-test_distribution-py--test_demo_distribution_requires_viewport_and_image-c0e6f03e04.md)　検査式 9 箇所

## QA-070

同じ409を観測しただけでは合格にせず、同じ見た目の別経路と実行していない検査式を拒む。　[DEV-052](development-rules.md#dev-052)

- 合格　[tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation](items/tests-architecture-test_http_evidence-py--test_conflict_receipts_require_each_operation-ca7b2e7ec3.md)　検査式 7 箇所

## QA-071

同名の画面モジュールも配布・実行観測・網羅率で別々の相対パスを使う。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths](items/tests-architecture-test_browser_python_trace-py--test_browser_python_sources_keep_distinct_relative_-0c7ee59a59.md)　検査式 11 箇所

## QA-073

本番の確認に使うChromiumをAWS認証前に起動し、準備失敗時は配備を始めない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_verification.py::test_deploy_browser_preflight](items/tests-architecture-test_verification-py--test_deploy_browser_preflight-8b95e62510.md)　検査式 10 箇所

## QA-074

配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_provenance_coverage_gate](items/tests-architecture-test_quality_gates-py--test_provenance_coverage_gate-f3e9f1fbfb.md)　検査式 10 箇所

## QA-075

独立計測の保存前に元データ・変更版・試行を再照合し、違う結果を証跡に入れない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt](items/tests-architecture-test_quality_gates-py--test_provenance_coverage_archive_rechecks_receipt-b0684928f5.md)　検査式 37 箇所

## QA-076

同じパッケージが合格しても、規程判定・文書取込み・網羅率検査器の単体計測が下限未満・未取得なら拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［backend-packages/backend/src/reviews.py-branch-84］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-backend-pa-4aec46e8b2.md)　検査式 13 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［backend-packages/backend/src/reviews.py-line-89］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-backend-pa-937767fe7f.md)　検査式 13 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［frontend-packages/frontend/src/web_app/actions/markdown_import.py-branch-84］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-frontend-p-4b76ce644a.md)　検査式 13 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［frontend-packages/frontend/src/web_app/actions/markdown_import.py-line-89］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-frontend-p-de1ea2d823.md)　検査式 13 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［tools-packages/tools/testing/coverage_gate.py-branch-84］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-tools-pack-b743feba2b.md)　検査式 13 箇所
- 合格　[tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset［tools-packages/tools/testing/coverage_gate.py-line-89］](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-tools-pack-7dade3738c.md)　検査式 13 箇所

## QA-077

実CLIの各局面の文脈・実行位置・同版を独立照合し、別領域での相殺や子プロセスの欠測を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt](items/tests-architecture-test_quality_gates-py--test_tools_cli_coverage_receipt-2bfc5ef8a7.md)　検査式 20 箇所

## QA-078

実配布・再生成・不正資材拒否の各局面を同版の生成物と照合し、CLIの欠測や異なる分母を拒否する。　[DEV-006](development-rules.md#dev-006)

- 合格　[tests/architecture/test_distribution.py::test_frontend_build_coverage_guard](items/tests-architecture-test_distribution-py--test_frontend_build_coverage_guard-77d319f68d.md)　検査式 12 箇所

## QA-092

OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。　[DEV-052](development-rules.md#dev-052)

- 合格　[tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent](items/tests-architecture-test_http_evidence-py--test_negative_http_receipts_are_independent-1e80a85834.md)　検査式 29 箇所

## QA-096

同じ全導線を1・2並列で一度ずつ実行し、時間・独立ポート・依存の記録の欠落や改変を拒む。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_parallel_receipts-bf3d88ba37.md)　検査式 10 箇所

## QA-097

成功・限定再試行・OS依存・恒久障害・終了コード不一致・時間切れを診断に保存し、失敗を成功と扱わない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_browser_download_diagnostics](items/tests-architecture-test_quality_gates-py--test_browser_download_diagnostics-efb90373f4.md)　検査式 29 箇所

## QA-098

キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache](items/tests-architecture-test_quality_gates-py--test_browser_fixed_asset_cache-40935da046.md)　検査式 19 箇所

## QA-099

相対・別名・短縮importを解決し、実際の登録以外を入口として扱わない。　[DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015)

- 合格　[tests/architecture/test_reachability.py::test_packaged_aliases_and_registrations](items/tests-architecture-test_reachability-py--test_packaged_aliases_and_registrations-925ddf91f4.md)　検査式 9 箇所

## QA-100

CI・Gitフック・HTML/CSS・Nodeの参照を追い、入口を外した資材と未利用画像を検出する。　[DEV-015](development-rules.md#dev-015) [DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_reachability.py::test_asset_entry_references](items/tests-architecture-test_reachability-py--test_asset_entry_references-bea880f2e1.md)　検査式 4 箇所

## QA-101

同一SHAの比較結果と失敗根拠を保存し、未比較の棚卸しを差分合格と混同しない。　[DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015)

- 合格　[tests/architecture/test_reachability.py::test_reachability_same_source_report](items/tests-architecture-test_reachability-py--test_reachability_same_source_report-8f71c2269b.md)　検査式 11 箇所

## QA-102

間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history](items/tests-architecture-test_history_impact-py--test_implementation_requirement_reverse_history-5b643e7123.md)　検査式 20 箇所

## QA-103

機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。　[DEV-001](development-rules.md#dev-001) [DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_pr_impact_declaration](items/tests-architecture-test_history_impact-py--test_pr_impact_declaration-97aa8d96c2.md)　検査式 17 箇所

## QA-104

追加導線では実測と通常版を別DBで動かし、並列承認の明示機能有効化をその導線だけに限定する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_extended_browser_fixtures_are_isolated](items/tests-architecture-test_frontend_coverage_report-py--test_extended_browser_fixtures_are_isolated-421a5b2fb2.md)　検査式 3 箇所

## QA-110

OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_screen_route_inventory](items/tests-architecture-test_screen_routes99-py--test_screen_route_inventory-f50bbfa469.md)　検査式 31 箇所

## QA-111

同名添付の公開切替前後・古い画面・再読込・承認取消で、取得版、応答本文、実SQLと確定行を照合する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_reader_action_receipt](items/tests-architecture-test_screen_routes99-py--test_reader_action_receipt-41e03f00ef.md)　検査式 6 箇所

## QA-112

管理・公開・通知の実通信と確定物理行、原本、外部境界を照合し、欠測・余分な更新・取消後の送信を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_admin_action_receipt](items/tests-architecture-test_screen_routes99-py--test_admin_action_receipt-3a469dd535.md)　検査式 10 箇所

## QA-113

CDK appの実在する兄弟モジュールを両起動経路からたどり、任意のスクリプト名や不一致の別名を入口にしない。　[DEV-013](development-rules.md#dev-013)

- 合格　[tests/architecture/test_dependencies.py::test_cdk_script_import_resolution](items/tests-architecture-test_dependencies-py--test_cdk_script_import_resolution-e853620b3b.md)　検査式 8 箇所

## QA-116

閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_pure_unit_boundaries-93abd2da69.md)　検査式 84 箇所

## QA-117

並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_backend_unit_boundaries-a616cedf53.md)　検査式 39 箇所

## QA-120

固定した全本文入力モデルの必須・長さ・型・列挙・入れ子の不正境界を各HTTP操作で拒否し、保存行を変更しない。　[DEV-024](development-rules.md#dev-024)

- 合格　[tests/test_http_contracts.py::test_openapi_all_body_fields](items/tests-test_http_contracts-py--test_openapi_all_body_fields-ef5a640954.md)　検査式 2 箇所

## QA-123

検査元と実行された直接検査を照合し、不正な元・重複・未実行を拒否して、URL入力の制約欠落を検出する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_validator_unit_boundaries-f45108d82e.md)　検査式 29 箇所

## QA-124

閲覧申請の実通信と認可担当、確定世代、再申請履歴、理由、監査索引を照合して欠測・誤更新・古い承認を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_access_action_receipt](items/tests-architecture-test_screen_routes99-py--test_access_action_receipt-1928b4bacc.md)　検査式 6 箇所

## QA-125

検索・本文・質問引用・個人棚の全通信と版・確定行を照合し、古い引用の取得や別対象の更新を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_reader_journey_receipt](items/tests-architecture-test_screen_routes99-py--test_reader_journey_receipt-b83107e62b.md)　検査式 11 箇所

## QA-126

実行元・再試行・要件変更・再生成・公開証跡を独立期待値で照合し、欠測や改変を拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_provenance_unit_boundaries-eb73ca92c2.md)　検査式 34 箇所

## QA-128

必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_orchestration_unit_boundaries-09b817e01b.md)　検査式 76 箇所

## QA-129

個人下書き復元・属性付き申請・差戻し・取下げ・受付・最終承認の実通信と新版・確定行を照合する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_writer_journey_receipt](items/tests-architecture-test_screen_routes99-py--test_writer_journey_receipt-e71ce11a4e.md)　検査式 12 箇所

## QA-130

公開HTTP全経路の独立入力台帳、拒否の対応先、未実測応答の表示を別々に照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries](items/tests-architecture-test_expanded_unit88-py--test_expanded_http_contract_unit_boundaries-99d4f262f7.md)　検査式 72 箇所

## QA-131

組織・全体設定の名簿範囲、設定世代と業務確定行、削除確認を実通信と照合し、欠測・誤更新を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_settings_action_receipt](items/tests-architecture-test_screen_routes99-py--test_settings_action_receipt-1a594e1930.md)　検査式 13 箇所

## QA-132

同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements](items/tests-architecture-test_frontend_coverage_report-py--test_native_coverage_requires_distinct_on_measu-961faf4a42.md)　検査式 147 箇所

## QA-133

編集の見出し・リスト・表の追加行と未対応原文を損なわず、PCと狭幅のIME取消・再保存をブラウザーで実行する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_editor_structure_contract](items/tests-architecture-test_portal-py--test_editor_structure_contract-95bd45d340.md)　検査式 12 箇所

## QA-134

作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_portal.py::test_document_create_recovery_contract](items/tests-architecture-test_portal-py--test_document_create_recovery_contract-812d172c11.md)　検査式 14 箇所

## QA-136

有限保存モデルの再申請履歴・決定理由・二人の個人領域を実HTTPと確定したSQLite行で対応させる。　[DEV-031](development-rules.md#dev-031)

- 合格　[tests/test_storage.py::test_storage_record_model_replay](items/tests-test_storage-py--test_storage_record_model_replay-3d44c0ed32.md)　検査式 40 箇所

## QA-138

権限で先に候補を絞り、文書・通知・検索の旧応答同値と名簿の各ページの実SQL・読取量を保証する。　[DEV-021](development-rules.md#dev-021)

- 合格　[tests/test_storage.py::test_paged_candidates_remaining](items/tests-test_storage-py--test_paged_candidates_remaining-94c0eaa08c.md)　検査式 4 箇所

## QA-139

設定世代・組織確認票・周知・問い合わせ・規程評価・監査出力の確定記録を実HTTPで照合し拒否時の副作用を防ぐ。　[DEV-031](development-rules.md#dev-031)

- 合格　[tests/test_storage.py::test_storage_governance_model_replay](items/tests-test_storage-py--test_storage_governance_model_replay-18f2a44988.md)　検査式 58 箇所

## QA-142

一覧の旧API利用者・新API利用者の契約を、生成OpenAPIから独立した期待値と照合する。　[DEV-021](development-rules.md#dev-021)

- 合格　[tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract](items/tests-architecture-test_http_evidence-py--test_catalog_view_compatibility_contract-07c1f26426.md)　検査式 10 箇所

## QA-144

独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement](items/tests-architecture-test_frontend_coverage_report-py--test_native_pyodide_unit_rejects_missing_or_mix-78689ce551.md)　検査式 37 箇所

## QA-145

公開時も実モデルの識別子と順位・誤案内・回答保留を別の指標として照合し、不足や改変を拒む。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_distribution.py::test_encoder_journey_archive_guard](items/tests-architecture-test_distribution-py--test_encoder_journey_archive_guard-f1d7c2ea0c.md)　検査式 7 箇所

## QA-146

合成の本文保護・キュー再受信の実測が欠けたり旧版関数を指したりした場合を拒否し、本番G6を代用しない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract](items/tests-architecture-test_infrastructure-py--test_synthetic_redelivery_contract-0c6a8703ec.md)　検査式 19 箇所

## QA-147

作業版・閲覧状況のページ、作成復帰、整形原文の各業務案内と実追試の同時欠落や誤リンクを拒む。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_portal.py::test_recent_product_guide_guard](items/tests-architecture-test_portal-py--test_recent_product_guide_guard-7bf9b058ed.md)　検査式 8 箇所

## QA-150

artifactのraw入力契約と台帳を独立照合し、正式生成前の欠測・余剰・誤分類を拒否する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers](items/tests-architecture-test_quality_gates-py--test_raw_evidence_inputs_match_verified_producers-e858a0c25a.md)　検査式 35 箇所

## QA-151

実ZIPの展開量と関数当たりのレイヤー数を分け、用途タグ欠落・重複、境界超過と破損ZIPを拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/test_capacity.py::test_capacity_layer_and_tag_guard](items/tests-test_capacity-py--test_capacity_layer_and_tag_guard-4ea13317a0.md)　検査式 14 箇所

## QA-157

引用原文を見出し・箇条書き・表・コード・添付の表示位置へ一意に対応させ、曖昧な引用は節だけを示す。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_structured_quote_projection](items/tests-architecture-test_portal-py--test_structured_quote_projection-e4e47fac56.md)　検査式 23 箇所

## QA-159

明示型・validator・DOM操作から当時の条件を逆引きし、無関係な型・普通のメソッド・コメントを候補にしない。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_typed_and_browser_history_candidates](items/tests-architecture-test_history_impact-py--test_typed_and_browser_history_candidates-da7920078b.md)　検査式 7 箇所

## QA-160

編集時の安全なHTTPリンクだけを原文と対応づけて表示し、認証情報・危険形式・コード・画像は文字として保つ。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_reader_external_link_contract](items/tests-architecture-test_portal-py--test_reader_external_link_contract-771e6a2d42.md)　検査式 9 箇所

## QA-166

安全リンクを実際の執筆操作から同じ公開版へ保存し、案内の画面・役割・試験の欠落を拒否する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_writer_external_link_guide_contract](items/tests-architecture-test_portal-py--test_writer_external_link_guide_contract-7c1cea52e1.md)　検査式 6 箇所

## QA-170

条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract](items/tests-architecture-test_portal-py--test_guide_report_image_and_role_entry_contract-0f193737e1.md)　検査式 16 箇所

## QA-175

認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88](items/tests-architecture-test_expanded_unit88-py--test_catalog_independent_unit88-33298cc289.md)　検査式 41 箇所

## QA-177

明示登録した分岐なし正本だけを実Coverage.pyと静的解析で照合し、C0不足・偽の0分岐・欠落を拒む。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_registered_branchless_unit](items/tests-architecture-test_quality_gates-py--test_registered_branchless_unit-33e3c62d3a.md)　検査式 20 箇所

## QA-178

本物のNodeで案内の観測点を計測し、未実行分岐・重複の一部・未読込・別ソースを成功範囲から区別する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_guide_range_probe](items/tests-architecture-test_quality_gates-py--test_guide_range_probe-d363c311b1.md)　検査式 13 箇所

## QA-180

性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries](items/tests-architecture-test_expanded_unit88-py--test_native_perf_receipt_boundaries-9ed50603b0.md)　検査式 31 箇所

## QA-181

表示用の表根拠と保存入力を、固定原本・非表示・破損・上限・型の独立単体で検証する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_evidence_and_input_unit](items/tests-architecture-test_expanded_unit88-py--test_native_evidence_and_input_unit-ed42a19835.md)　検査式 43 箇所

## QA-183

通知・問い合わせ・名簿・本人連絡先・監査・組織変更は現在の権限、正確な範囲、世代を照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units](items/tests-architecture-test_expanded_unit88-py--test_governance_services_independent_units-153f8a6172.md)　検査式 57 箇所

## QA-186

表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit](items/tests-architecture-test_expanded_unit88-py--test_spreadsheet_storage_contract_unit-151651ee68.md)　検査式 50 箇所

## QA-188

公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle](items/tests-architecture-test_expanded_unit88-py--test_api_wiki_independent_lifecycle-be7cdef50f.md)　検査式 148 箇所

## QA-189

全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。　[DEV-007](development-rules.md#dev-007) [DEV-016](development-rules.md#dev-016)

- 合格　[tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory](items/tests-architecture-test_expanded_unit88-py--test_full_source_scope_inventory-860c0b9ebf.md)　検査式 26 箇所

## QA-191

配備障害の起票再試行・受入条件の重複と欠落・掲載画像の機密検査を独立した外部境界で確認する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_incident_objective_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_incident_objective_independent_unit-cd956e2674.md)　検査式 18 箇所

## QA-193

配布版の再確認・月次実績の未確定・隔離印刷の漏えい・検証利用者の限定削除を独立単体で拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit](items/tests-architecture-test_expanded_unit88-py--test_release_monthly_evidence_unit-4267024bf5.md)　検査式 32 箇所

## QA-195

開発規則・配備画像・隔離復元の証跡を実ファイル、同版の指紋と独立した欠測・改変例で検査する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_assurance_image_recovery_independent_unit-5c89e86907.md)　検査式 31 箇所

## QA-196

リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_formatted_link196](items/tests-architecture-test_portal-py--test_formatted_link196-f2fec0aeba.md)　検査式 40 箇所

## QA-197

規程の判定照合・競合結果・公開再生・認可モデルの入出力境界で、欠落・誤判定・変異の見逃しを拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_formal_adapter_independent_units](items/tests-architecture-test_expanded_unit88-py--test_formal_adapter_independent_units-7439c9d004.md)　検査式 24 箇所

## QA-199

配備前後の公開版・切戻し床と検証利用者の一時作成・削除を隔離したSDKとHTTP境界で検査する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit](items/tests-architecture-test_expanded_unit88-py--test_alias_auth_lifecycle_unit-879c54e46f.md)　検査式 34 箇所

## QA-201

ブラウザー取得の限定再試行と案内観測範囲の実計測で、別資材・不正通信・未観測を成功から除く。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit](items/tests-architecture-test_expanded_unit88-py--test_guide_and_download_source_unit-581089462a.md)　検査式 18 箇所

## QA-203

画面操作の独立受領検査が区間の欠落・重複、別画面の照会条件と認可正本の欠損を成功扱いしない。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions](items/tests-architecture-test_screen_routes99-py--test_screen_receipt_unit_exclusions-02e014b56d.md)　検査式 5 箇所

## QA-204

実合成の購読・起動・SNS配送権限を一続きで確認し、複数障害の再送と秘密の非転載を検証する。　[DEV-048](development-rules.md#dev-048)

- 合格　[tests/architecture/test_infrastructure.py::test_incident_delivery_binding](items/tests-architecture-test_infrastructure-py--test_incident_delivery_binding-d5c7368323.md)　検査式 16 箇所

## QA-205

Cedarとの比較用の全役割・段階・公開履歴のJUnit受領で属性欠落・拒否時更新・別版・二重計測を拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units](items/tests-architecture-test_expanded_unit88-py--test_cedar_receipt_independent_units-25b83bcde8.md)　検査式 11 箇所

## QA-206

合成の混在バッチと隔離キューの実測を欠測にせず、本文・キューのTLS限定参照が崩れた構成を拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract](items/tests-architecture-test_infrastructure-py--test_synthetic_partial_batch_contract-7957d05e35.md)　検査式 13 箇所

## QA-207

保存先の実SQLite単体観測とページ計測の証跡受領で、未確定更新・物理版・未登録SQL・別条件と不足を拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit](items/tests-architecture-test_expanded_unit88-py--test_storage_and_paging_receipt_unit-15361c1806.md)　検査式 61 箇所

## QA-208

実CDK合成の関数・レイヤー資材をバケットとキーで照合し、保持用途・設定予約数と実アカウント割当を区別する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope](items/tests-architecture-test_infrastructure-py--test_capacity_asset_bucket_scope-3bd639485d.md)　検査式 15 箇所

## QA-209

画面操作のSQL観測・証跡の集約・配布版切戻しを独立したASGIと局所ファイルから検証し、未知の記録・誤公開を拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_browser_observer_release_independent_unit-c367bca6a6.md)　検査式 24 箇所

## QA-211

通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit](items/tests-architecture-test_expanded_unit88-py--test_native_distribution_guide_unit-785939e403.md)　検査式 47 箇所

## QA-213

本番検証の同版・失敗時片付け、引継ぎ案内、型検査の誤検出や起動失敗を独立境界で検査する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit](items/tests-architecture-test_expanded_unit88-py--test_lifecycle_rollout_types_unit-ace5285b1f.md)　検査式 22 箇所

## QA-215

全形式シャード・実装観測の版固定、固定依存監査の入力と取得失敗の拒否を独立した実ファイルと実行境界で検査する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_quint_and_dependency_execution_unit](items/tests-architecture-test_expanded_unit88-py--test_quint_and_dependency_execution_unit-e99e704786.md)　検査式 17 箇所

## QA-217

検索モデルの配布を固定ロック・取得元とバイト指紋で照合し、誤取得やサイズ超過を独立した資材で拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_encoder_builder_unit](items/tests-architecture-test_expanded_unit88-py--test_encoder_builder_unit-2f2fb1ce3a.md)　検査式 6 箇所

## QA-219

Gitの実CLI正常・拒否・局面別測定の受領と画面配布の再生成、異なるソースの誤採用を独立単体で検査する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit](items/tests-architecture-test_expanded_unit88-py--test_cli_build_receipt_orchestration_unit-15fa8a5ed9.md)　検査式 20 箇所

## QA-220

同じ合成業務の判断票・取消・失敗再試行を実復元で確認し、隔離外の親リンクとRPO/RTO・未実行記録の改変を拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_recovery_checkpoint_integrity](items/tests-architecture-test_infrastructure-py--test_recovery_checkpoint_integrity-66ca584739.md)　検査式 14 箇所

## QA-221

Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。　[DEV-043](development-rules.md#dev-043)

- 合格　[tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit](items/tests-architecture-test_expanded_unit88-py--test_lambda_builder_receipt_unit-00cfc927ae.md)　検査式 23 箇所

## QA-222

通常撮影の全バイト・実行試行・生成元を照合し、実OCRの未完了や配布原本の変更を拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_core_capture_independent_unit-c4316078fb.md)　検査式 41 箇所

## QA-223

CDK用途・保持タグ・実ZIP展開量と資源上限を独立した合成資材で照合し、未取得実績と偽の余裕を区別する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_capacity_inventory_independent_unit-ab4e69f7cb.md)　検査式 38 箇所

## QA-225

SQLiteの合成件数・索引・検索順序・権限・ページ・予算とCLIの失敗境界を独立照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_scale_and_log_inventory_independent_unit-875e21b47e.md)　検査式 25 箇所

## QA-226

初回登録から廃止・復元不能版をまたぐ固定IDの再利用を拒否し、同名検査や重複IDの誤帰属を防ぐ。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_history_condition_identity_lifetime](items/tests-architecture-test_history_impact-py--test_history_condition_identity_lifetime-9b7f5682e8.md)　検査式 16 箇所

## QA-227

専用ブラウザー計測器は隔離起動・固定資材・全導線の証跡を拒否条件込みで一件ずつ処理する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_browser_coverage_orchestration_unit](items/tests-architecture-test_expanded_unit88-py--test_browser_coverage_orchestration_unit-dc2a8d250e.md)　検査式 24 箇所

## QA-229

表計算専用計測のすべての分割・局面・幅・試行の配送と、別観測の取り違え拒否を照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit](items/tests-architecture-test_expanded_unit88-py--test_native_coverage_collection_unit-bca5cfe611.md)　検査式 14 箇所

## QA-230

推論の分割ごとの件数と次元を照合し、壊れた対応の索引を根拠に使わない。　[DEV-044](development-rules.md#dev-044)

- 合格　[tests/test_embeddings.py::test_encoder_batch_alignment](items/tests-test_embeddings-py--test_encoder_batch_alignment-b765aa8e70.md)　検査式 22 箇所

## QA-231

隔離表計算の全工程、各幅、共同OFF、配布指紋と失敗時の証跡拒否を単体で独立照合する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_native_browser_runner_independent_unit-ba8267048b.md)　検査式 26 箇所

## QA-233

受入項目の全収集・正しい対応・同じSHAの目次を、別版・余分・不正画像・CLIでも拒否確認する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_item_evidence_cli_independent_unit](items/tests-architecture-test_expanded_unit88-py--test_item_evidence_cli_independent_unit-35d82b0237.md)　検査式 15 箇所

## QA-235

変異実行器は新しい隔離コピーの正常→指定assert失敗を実pytestで観測し、別失敗・欠測を拒否する。　[DEV-004](development-rules.md#dev-004)

- 合格　[tests/architecture/test_mutation_runner_unit.py::test_mutation_runner_independent_unit](items/tests-architecture-test_mutation_runner_unit-py--test_mutation_runner_independent_unit-5b08e56a48.md)　検査式 16 箇所

## QA-236

並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_cedar_policy_unit_registration](items/tests-architecture-test_expanded_unit88-py--test_cedar_policy_unit_registration-980cbe404b.md)　検査式 10 箇所

## QA-237

実Gitの同版資材・型import分離・配布源・欠落と改変の拒否を照合する。　[DEV-015](development-rules.md#dev-015)

- 合格　[tests/architecture/test_reachability_unit.py::test_reachability_inventory_independent_unit](items/tests-architecture-test_reachability_unit-py--test_reachability_inventory_independent_unit-899e3e8d92.md)　検査式 26 箇所

## QA-238

要求ID索引と原本の矛盾や旧判断の別版混線を拒み、正しい旧形式を保持する。　[DEV-022](development-rules.md#dev-022)

- 合格　[tests/test_storage.py::test_audit_index_and_legacy_binding](items/tests-test_storage-py--test_audit_index_and_legacy_binding-d8aadd329b.md)　検査式 30 箇所

## QA-239

純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit](items/tests-architecture-test_pyodide_runner_unit-py--test_pyodide_runner_independent_unit-be3d8618e9.md)　検査式 50 箇所

## QA-240

実API・SQL・物理行から画面通信を区別し、異型・非正規・偽造した証跡を集約時に拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_browser_matrix_receipt_contract](items/tests-architecture-test_screen_routes99-py--test_browser_matrix_receipt_contract-b6daa1fd15.md)　検査式 33 箇所

## QA-241

正常の配布一覧と実位置正規化、別位置・欠測・再開finallyをCPython host境界で確認する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_browser_boot_unit.py::test_frontend_coverage_boot_independent_unit](items/tests-architecture-test_browser_boot_unit-py--test_frontend_coverage_boot_independent_unit-e5c312322f.md)　検査式 16 箇所

## QA-243

専用source3本の分母・SHA・実モデル原本と別実行・欠測・水増しを拒否する。　[DEV-043](development-rules.md#dev-043)

- 合格　[tests/architecture/test_encoder_tools_guard.py::test_encoder_tools_receipt_guard](items/tests-architecture-test_encoder_tools_guard-py--test_encoder_tools_receipt_guard-54d6371900.md)　検査式 7 箇所

## QA-244

実行SQL全体と固定のSQL・DDLを照合し、未登録の結合・別種別・直接更新を拒否する。　[DEV-020](development-rules.md#dev-020)

- 合格　[tests/test_storage.py::test_storage_sql_full_statement_boundaries](items/tests-test_storage-py--test_storage_sql_full_statement_boundaries-82ff219da1.md)　検査式 19 箇所

## QA-245

履歴の実親不一致・当時の不明定義・明示対応の誤帰属を成功扱いしない。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_invariants_unit.py::test_history_and_impact_independent_unit](items/tests-architecture-test_history_invariants_unit-py--test_history_and_impact_independent_unit-0c4094e81d.md)　検査式 16 箇所

## QA-246

全入力台帳の実ソース箇所を部品・入力・イベントの抽出表と照合し、欠落した補助入力を拒否する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_screen_routes99.py::test_screen_source_input_controls](items/tests-architecture-test_screen_routes99-py--test_screen_source_input_controls-657816eb2a.md)　検査式 28 箇所

## QA-247

画像・受入ID・案内の別目的を混同せず、重複・不明条件・未登録画像を拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_associations_unit.py::test_guide_associations_independent_unit](items/tests-architecture-test_guide_associations_unit-py--test_guide_associations_independent_unit-7eb0249d42.md)　検査式 11 箇所

## QA-248

受入条件の直接検査は正本と実観測位置へ接続し、例外観測を迂回した条件や直接検査なしを拒否する。　[DEV-049](development-rules.md#dev-049)

- 合格　[tests/architecture/test_quality_gates.py::test_registered_exception_observation_inventory](items/tests-architecture-test_quality_gates-py--test_registered_exception_observation_inventory-7386551234.md)　検査式 6 箇所

## QA-249

合成の既知位置・原本で同一実行と共同床の登録・活性前の実Git互換を照合する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard](items/tests-architecture-test_compatibility_tools_guard-py--test_compatibility_tools_receipt_guard-2c37d47b2b.md)　検査式 49 箇所

## QA-251

HTTP証跡の掲載範囲と業務観測の型を、実アプリから独立した入力で検査する。　[DEV-052](development-rules.md#dev-052)

- 合格　[tests/architecture/test_http_evidence.py::test_http_trace_independent_scope](items/tests-architecture-test_http_evidence-py--test_http_trace_independent_scope-5814449f94.md)　検査式 15 箇所

## QA-253

合成復元の実行CLIは確定した隔離先と同じソースの実測だけをファイルに封印する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_recovery_cli_independent_record](items/tests-architecture-test_infrastructure-py--test_recovery_cli_independent_record-4daf280adc.md)　検査式 7 箇所

## QA-254

未指定の閲覧条件を保持した試行が実保存と一致し、進行中の公開・閲覧承認と別文書を混同しない。　[DEV-025](development-rules.md#dev-025)

- 合格　[tests/test_approval_graph.py::test_graph_partial_settings_preview_matches_save](items/tests-test_approval_graph-py--test_graph_partial_settings_preview_matches_save-cb52d79492.md)　検査式 43 箇所

## QA-255

架空の位置明細は検査器の単体期待値。実Motoの実測合格を表さない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_synthetic_tools_guard.py::test_synthetic_tool_coverage_guard](items/tests-architecture-test_synthetic_tools_guard-py--test_synthetic_tool_coverage_guard-d2faf4e407.md)　検査式 9 箇所

## QA-256

全受入条件から案内・撮影元・操作名・実行計画・結果原本への対応を照合し、誤結合と未実行を拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_associations_unit.py::test_full_guide_operation_and_result_binding](items/tests-architecture-test_guide_associations_unit-py--test_full_guide_operation_and_result_binding-896f86985f.md)　検査式 20 箇所

## QA-257

設計生成の配布・直接依存・保護・容量を独立の既知入力と実正本の双方で確認する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_design_docs.py::test_design_source_independent_boundaries](items/tests-architecture-test_design_docs-py--test_design_source_independent_boundaries-86f3b6c73e.md)　検査式 12 箇所

## QA-259

公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs](items/tests-architecture-test_verification-py--test_verify_orchestration_independent_inputs-6710f39a72.md)　検査式 24 箇所

## QA-261

フィルターの取り違え・通知実測欠損・実メールの混同・別版を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_failure_tools_guard.py::test_failure_tool_coverage_guard](items/tests-architecture-test_failure_tools_guard-py--test_failure_tool_coverage_guard-574e009b14.md)　検査式 24 箇所

## QA-264

正式の全体計測は独立単体・専用の未登録を拒否し、全生産元・成果物を必須検証へ接続する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_registered_coverage_scope_is_required](items/tests-architecture-test_expanded_unit88-py--test_registered_coverage_scope_is_required-ae97bde464.md)　検査式 15 箇所

## QA-266

合成経路の入口権限・配備資材・索引起動を正本から照合し、実モック成功とは別に構成不一致を拒否する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding](items/tests-architecture-test_infrastructure-py--test_synthetic_entry_worker_binding-1dda5ab570.md)　検査式 10 箇所

## QA-268

二幅の部分強調・同版・値と実PDFの照合、旧案内分母を保った独立stageを欠測・偽観測から守る。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_native_emphasis_required_receipt](items/tests-architecture-test_expanded_unit88-py--test_native_emphasis_required_receipt-becae43ab5.md)　検査式 12 箇所

## QA-270

実出力ログの行ID・外側実行ID・時刻が対立した場合は別実行に結び付けず、正規原本・通知の再送識別子を維持する。　[DEV-048](development-rules.md#dev-048)

- 合格　[tests/test_operations.py::test_incident_conflicting_origin_and_timestamp](items/tests-test_operations-py--test_incident_conflicting_origin_and_timestamp-85b01fe026.md)　検査式 17 箇所

## QA-272

実CPythonのパッケージimportと実行環境固有の分岐を同一正本で計測し、Wasmとは合算しない。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_pyodide_runner_unit.py::test_native_data_model_package_import_contract](items/tests-architecture-test_pyodide_runner_unit-py--test_native_data_model_package_import_contract-8294cf837c.md)　検査式 25 箇所

## QA-276

同じ版・試行でも別撮影の案内を混ぜず、producerダイジェスト表記差とHTTP断片の欠損を拒む。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary](items/tests-architecture-test_browser_python_trace-py--test_guide_capture_producer_boundary-b0e4c30c6a.md)　検査式 10 箇所

## QA-282

構築パスの独立記録・資源種別・実参照・厳密な計測分母を照合し、既定枠を実アカウント残量に置き換えない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding](items/tests-test_capacity-py--test_capacity_construct_reference_and_quota_binding-c7710f7a2d.md)　検査式 39 箇所

## QA-288

案内と撮影を別工程で実行しても、全HTTP・全遷移・全5工程を同じ版・試行・撮影原本からだけ結合する。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source](items/tests-architecture-test_browser_python_trace-py--test_guide_capture_rejoins_same_source-bafd390dd5.md)　検査式 15 箇所

## QA-296

文書一覧の他文書版混入と索引由来の本文偽引用を拒み、原本照合後の失効も確認する。　[DEV-045](development-rules.md#dev-045)

- 合格　[tests/test_storage.py::test_public_reference_and_indexed_citation_binding［index］](items/tests-test_storage-py--test_public_reference_and_indexed_citation_binding-index--17368505e1.md)　検査式 19 箇所
- 合格　[tests/test_storage.py::test_public_reference_and_indexed_citation_binding［listing］](items/tests-test_storage-py--test_public_reference_and_indexed_citation_binding-listing--fca4632bf5.md)　検査式 10 箇所

## QA-298

表・グラフ・ファイル取込だけで使う必須項目は本文の保存契約を変えず、誤入力を保持し該当欄へ戻す。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_optional_tool_required_fields](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md)　検査式 16 箇所

## QA-302

全画面APIを応答項目・区間実通信・別保存先契約に結び付け、未実測を合格へ流用しない。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_screen_route_complete_index](items/tests-architecture-test_screen_routes99-py--test_screen_route_complete_index-f0b37915f9.md)　検査式 21 箇所

## QA-304

全案内の登録観測点を実Nodeの分割工程で計測し、未実行範囲・別版・欠測・改変を区別する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_associations_unit.py::test_split_guide_range_evidence](items/tests-architecture-test_guide_associations_unit-py--test_split_guide_range_evidence-a4adfcd126.md)　検査式 9 箇所

## QA-306

表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md)　検査式 29 箇所

## QA-310

検査の相対・関数内importとfixtureの間接変更をPRに対応付け、歴史的未追跡を現況と混同しない。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_pr_dependency_change_and_current_history_scope](items/tests-architecture-test_history_impact-py--test_pr_dependency_change_and_current_history_scope-b32cf600cf.md)　検査式 17 箇所

## QA-312

タブを非表示にして消去した会話は遅れて届いた回答で復活せず、表示に戻ると操作終了後に再確認する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_reader_visibility_request_boundary](items/tests-architecture-test_portal-py--test_reader_visibility_request_boundary-bf080e6884.md)　検査式 3 箇所

## QA-316

数式・検索・連続入力・別シート参照と損失同意は、実行時だけ必須にし、訂正する欄と入力原本を保持する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_grid_action_and_loss_inputs](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md)　検査式 31 箇所

## QA-318

レビュー規程の承認・引用拒否/確定・同版判定再現・資格拒否の区間と確定行を欠測や誤更新から守る。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_review_action_receipt](items/tests-architecture-test_screen_routes99-py--test_review_action_receipt-865f0f3fdf.md)　検査式 9 箇所

## QA-330

シート名と行列数は操作別の項目へ誤りを戻し、未保存の表の取消を確認しない限り原本と編集中内容を保持する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_axis_sheet_and_discard_action_contract](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md)　検査式 21 箇所

## QA-332

本人履歴から受付・再送・競合拒否・引継・回答・本人確認の区間と確定物理行を欠測や誤更新から守る。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt](items/tests-architecture-test_screen_routes99-py--test_inquiry_action_receipt-96cac1727f.md)　検査式 11 箇所

## QA-334

組織作成と入力拒否、閲覧集計・所属失効拒否、監査・公開通知を確定行と全通信の欠測から守る。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt](items/tests-architecture-test_screen_routes99-py--test_dashboard_action_receipt-767440e1a7.md)　検査式 11 箇所

## QA-336

保存値と抽出・並べ替えの誤入力を業務拒否から区別し、既存正本で拒否した値と元版を保持する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_value_filter_and_sort_action_inputs](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md)　検査式 34 箇所

## QA-338

全画面APIの成功区間を正式集約で必須とし、契約と証跡の同時欠落・未タグの成功を拒否する。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_screen_routes99.py::test_screen_complete_gate](items/tests-architecture-test_screen_routes99-py--test_screen_complete_gate-e4bfedb675.md)　検査式 8 箇所

## QA-342

回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position](items/tests-architecture-test_portal-py--test_reader_answer_preserves_reading_position-483801a604.md)　検査式 7 箇所

## QA-346

旧168認可ケースの実属性取得元・物理行版・拒否時差分を受領し、欠落・付替え・過剰変更を拒否する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_expanded_unit88.py::test_operations96_receipt_facts](items/tests-architecture-test_expanded_unit88-py--test_operations96_receipt_facts-9a0d0fd479.md)　検査式 3 箇所

## QA-356

再質問で閲覧できなくなった引用を消し、表示中の文書への質問に別の版で回答しない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_reader_citation_reauthorization](items/tests-architecture-test_portal-py--test_reader_citation_reauthorization-c384c7371e.md)　検査式 4 箇所

## QA-358

罫線・色・集計・グラフ・印刷の入力誤りを対象欄に結び付け、訂正前の元値と公開版を変更しない。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_native_style_chart_print_action_inputs](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md)　検査式 24 箇所

## QA-360

全変異の原本位置は実ソースで一意とし、複数の欠測や重複を全件報告して実行前に拒否する。　[DEV-004](development-rules.md#dev-004)

- 合格　[tests/architecture/test_mutation_runner_unit.py::test_mutation_anchor_preflight](items/tests-architecture-test_mutation_runner_unit-py--test_mutation_anchor_preflight-bbe16fbe9f.md)　検査式 11 箇所

## QA-362

製品の16msタイマーを実CPython loopで実行し、取消・順序・例外をWasm実UIとは独立に観測する。　[DEV-007](development-rules.md#dev-007)

- 合格　[tests/architecture/test_pyodide_runner_unit.py::test_native_cell_calculation_timer_contract](items/tests-architecture-test_pyodide_runner_unit-py--test_native_cell_calculation_timer_contract-cf3fbe9a87.md)　検査式 4 箇所

## QA-368

全明暗の案内原画・赤枠は対象の外周に新たな不透明赤画素がある場合だけ採用し、別部位の変化・既存赤色・透明色・寸法不一致を拒否する。管理数式結合の4操作も両幅の実画像定義に結ぶ。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_guide_target_red_pixels](items/tests-architecture-test_portal-py--test_guide_target_red_pixels-b4c0eb9a85.md)　検査式 2 箇所

## QA-376

入口の生成秘密値への参照と、設定不良時も認証入口で拒否する実HTTP境界を独立照合する。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding](items/tests-architecture-test_infrastructure-py--test_synthetic_origin_secret_binding-622ce1bc76.md)　検査式 22 箇所

## QA-384

既存リンクは入れ子にせず、変更・拒否・取消・履歴・保存と公開同一性を実際の編集導線で照合する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_existing_writer_link_edit_contract](items/tests-architecture-test_portal-py--test_existing_writer_link_edit_contract-1f574e9953.md)　検査式 12 箇所

## QA-388

ページ取得の旧新比較と作業版・利用状況の同版証跡を必須化し、原標本・p95・計測漏れ・退行を拒否する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_design_docs.py::test_paging_receipts_are_required](items/tests-architecture-test_design_docs-py--test_paging_receipts_are_required-3ccf27f342.md)　検査式 15 箇所

## QA-394

実公開OpenAPIの認証契約と入力訂正の実関数を独立観測し、要件影響の明示候補を保つ。　[DEV-028](development-rules.md#dev-028)

- 合格　[tests/architecture/test_history_impact.py::test_observed_session_and_field_history_boundaries](items/tests-architecture-test_history_impact-py--test_observed_session_and_field_history_boundaries-d53c8928d3.md)　検査式 12 箇所

## QA-408

固定版の全OS依存を独立照合し、未導入の署名済み導入と実Chromium起動を必須にする。未知・欠落は成功にしない。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_quality_gates.py::test_browser_dependency_preflight](items/tests-architecture-test_quality_gates-py--test_browser_dependency_preflight-a548a341c9.md)　検査式 34 箇所

## QA-409

既存表の実削除に必要な案内・撮影・保存結果を削除や誤リンクから守る。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_associations_unit.py::test_managed_removal_guide_unit](items/tests-architecture-test_guide_associations_unit-py--test_managed_removal_guide_unit-a27567c2ca.md)　検査式 3 箇所

## QA-413

並列承認・表計算の独立合成HTTP観測を版・試行・利用者・実結果に拘束し、旧証跡や本番への転用を拒否する。　[DEV-054](development-rules.md#dev-054)

- 合格　[tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract［False-False］](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-False-False--b4fde952ba.md)　検査式 8 箇所
- 合格　[tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract［False-True］](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-False-True--0cfc9a7f32.md)　検査式 8 箇所
- 合格　[tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract［True-False］](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-True-False--75fad97eef.md)　検査式 8 箇所
- 合格　[tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract［True-True］](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-True-True--34415896cb.md)　検査式 8 箇所

## QA-428

開発者は分割した全導線の通信・原画・赤枠と実行範囲を同じ版と試行で漏れなく照合できる。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_portal_shards.py::test_portal_shards](items/tests-architecture-test_portal_shards-py--test_portal_shards-4e11fbcb3e.md)　検査式 37 箇所

## QA-511

検証担当者は主張から検査式・実通信・SQL・移行・変異・モデルを逆引きし、古い試行や未実行を拒否できる。　[DEV-032](development-rules.md#dev-032)

- 合格　[tests/architecture/test_obligations.py::test_obligation_graph](items/tests-architecture-test_obligations-py--test_obligation_graph-10ae3c9602.md)　検査式 29 箇所

## QA-512

検証担当者はテスト本体の関数・SQL発行と保存操作をケース単位で観測し、引数や別ケースの混入を防げる。　[DEV-032](development-rules.md#dev-032) [DEV-049](development-rules.md#dev-049)

- 合格　[tests/architecture/test_obligations.py::test_obligation_runtime](items/tests-architecture-test_obligations-py--test_obligation_runtime-ce295931cb.md)　検査式 28 箇所

## QA-513

開発者は全入口、物理スキーマと収集ケースから主張の適用範囲を照合し、仮定のすり替えや検査式の削除を検出できる。　[DEV-032](development-rules.md#dev-032)

- 合格　[tests/architecture/test_obligations.py::test_obligation_scope](items/tests-architecture-test_obligations-py--test_obligation_scope-e3f1feb8ec.md)　検査式 36 箇所

## QA-514

設計者は承認・取消・所属・版の有限領域で許可と拒否の証人、矛盾、未分類、空虚な規則を区別できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/architecture/test_decision_space.py::test_decision_space](items/tests-architecture-test_decision_space-py--test_decision_space-dbe5ef1f3e.md)　検査式 15 箇所

## QA-515

検証者は共通の誤りと片側だけの誤りを判別し、実測の転記・副作用確認の削除・常成功への置換を拒否できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/architecture/test_decision_space.py::test_decision_examples](items/tests-architecture-test_decision_space-py--test_decision_examples-fdfdfaa3f0.md)　検査式 17 箇所

## QA-516

検証者は許可と拒否の全有限入力について実際の承認、取消、版と保存結果・送信待ちを独立の業務例と照合できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/test_business_decisions.py::test_business_decisions［grant］](items/tests-test_business_decisions-py--test_business_decisions-grant--3984619ed9.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［publish］](items/tests-test_business_decisions-py--test_business_decisions-publish--0a2d9e9b78.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［read］](items/tests-test_business_decisions-py--test_business_decisions-read--753bdf86ce.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［retire］](items/tests-test_business_decisions-py--test_business_decisions-retire--2b89d8f6da.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［revise］](items/tests-test_business_decisions-py--test_business_decisions-revise--1c59e8f796.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［revoke］](items/tests-test_business_decisions-py--test_business_decisions-revoke--d73db2feee.md)　検査式 8 箇所
- 合格　[tests/test_business_decisions.py::test_business_decisions［sheet］](items/tests-test_business_decisions-py--test_business_decisions-sheet--0537daf37c.md)　検査式 8 箇所

## QA-517

検証者はIDと版の所属、必須項目と型、NULL、参照先、削除済み添付枠への書き戻しを検査できる。　[DEV-032](development-rules.md#dev-032)

- 合格　[tests/architecture/test_operation_contract.py::test_record_fields](items/tests-architecture-test_operation_contract-py--test_record_fields-cdc3aba0c4.md)　検査式 10 箇所

## QA-518

検証者は実SQLiteの読取列と保存内容、返却の過剰や欠落、別経路の代用、禁止された同値更新を検出できる。　[DEV-020](development-rules.md#dev-020)

- 合格　[tests/architecture/test_operation_contract.py::test_operation_contract](items/tests-architecture-test_operation_contract-py--test_operation_contract-7321c6d34f.md)　検査式 18 箇所

## QA-519

受入担当者はHTTP・キュー・再送と全配備入口に必須・許可・禁止を割り当て、欠測や余分な読書きを区別できる。　[DEV-032](development-rules.md#dev-032)

- 合格　[tests/architecture/test_operation_contract.py::test_operation_report](items/tests-architecture-test_operation_contract-py--test_operation_report-c40364d7d8.md)　検査式 14 箇所

## QA-522

同じ物理版を読んだ後発の接続は先発の確定行を上書きできない。　[DEV-020](development-rules.md#dev-020)

- 合格　[tests/test_sql_defects.py::test_sql_stale_version](items/tests-test_sql_defects-py--test_sql_stale_version-f0b5bbce12.md)　検査式 1 箇所

## QA-526

処理が途中で止まれば削除済みの行も他の接続から元のまま見える。　[DEV-019](development-rules.md#dev-019)

- 合格　[tests/test_sql_defects.py::test_sql_rollback](items/tests-test_sql_defects-py--test_sql_rollback-ec52bb3417.md)　検査式 1 箇所

## QA-530

検証担当者はSQLの単独欠陥を狙った検査式と確定行で判定し、別の失敗や未判定を除く。　[DEV-004](development-rules.md#dev-004)

- 合格　[tests/architecture/test_sql_mutations.py::test_sql_mutation_evidence](items/tests-architecture-test_sql_mutations-py--test_sql_mutation_evidence-7983e3e362.md)　検査式 22 箇所

## QA-531

検証担当者は補填と版記録の前後を観測し、未知の読取形式には更新をかけない。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/architecture/test_sql_mutations.py::test_migration_lab](items/tests-architecture-test_sql_mutations-py--test_migration_lab-e76caa4797.md)　検査式 8 箇所

## QA-532

検証者は到達できるすべての連続二遷移を最短の初期化列で再生し、各段階の確定行と照合できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/test_spec_paths.py::test_transition_pairs](items/tests-test_spec_paths-py--test_transition_pairs-530f744912.md)　検査式 2 箇所

## QA-533

開発者は判定の境界と取消の列を欠測させ、同じ入力から生成した二つの回帰を実際に実行できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/test_spec_paths.py::test_generated_regressions](items/tests-test_spec_paths-py--test_generated_regressions-d672667c74.md)　検査式 7 箇所

## QA-534

開発者は正常系の水増しや境界の一致、独立条件、連続二遷移、検査式の欠測を拒否できる。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/architecture/test_spec_coverage.py::test_spec_coverage](items/tests-architecture-test_spec_coverage-py--test_spec_coverage-3cf8af526b.md)　検査式 23 箇所

## QA-535

検証者は違反の種類を保つ最小入力と最短の操作部分列を求め、再現不能・未決・変異を区別する。　[DEV-036](development-rules.md#dev-036)

- 合格　[tests/architecture/test_spec_coverage.py::test_counterexample_reduction](items/tests-architecture-test_spec_coverage-py--test_counterexample_reduction-26cb679735.md)　検査式 8 箇所

## QA-536

業務担当者は双方の確定順で管理者、承認、失効、返却、再配信の同期点と対象外データの不変を確認できる。　[DEV-026](development-rules.md#dev-026) [DEV-037](development-rules.md#dev-037)

- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［admin-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-0--156c826a01.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［admin-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-1--ff41fc3728.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［epoch-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-0--c2d7b34e47.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［epoch-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-1--1aba0fbeca.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［grant-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-0--d953a0503c.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［grant-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-1--af19a05427.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［move-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-move-0--dd74eed035.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［move-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-move-1--7afa6bbc7f.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［publish-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-0--6a139b90c0.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［publish-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-1--54d187d199.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［quote-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-0--c190dab707.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［quote-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-1--b9b4ee93f6.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［search-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-search-0--4860fc3b0a.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［search-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-search-1--c7a7dd8a13.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［worker-0］](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-0--a1c84e8de4.md)　検査式 3 箇所
- 合格　[tests/test_conflict_schedules.py::test_conflict_orders［worker-1］](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-1--0f616c047d.md)　検査式 3 箇所

## QA-537

決定者は承認確定後に応答が届かなくても同じ内容の再送で監査・通知・世代を増やさない。　[DEV-019](development-rules.md#dev-019) [DEV-037](development-rules.md#dev-037)

- 合格　[tests/test_conflict_schedules.py::test_response_loss［grant］](items/tests-test_conflict_schedules-py--test_response_loss-grant--0cb9c41f0b.md)　検査式 4 箇所
- 合格　[tests/test_conflict_schedules.py::test_response_loss［publish］](items/tests-test_conflict_schedules-py--test_response_loss-publish--939b602da6.md)　検査式 4 箇所

## QA-538

運用者は模擬SQLSTATE競合の取消と、送信後の応答消失で重複し得る外部配送を区別できる。　[DEV-037](development-rules.md#dev-037)

- 合格　[tests/test_conflict_schedules.py::test_external_boundary](items/tests-test_conflict_schedules-py--test_external_boundary-00d767a130.md)　検査式 6 箇所

## QA-539

検証担当者は古い判定による許可、競合成功、二重履歴、同期点の欠測、過剰再送と応答消失の誤分類を拒否する。　[DEV-037](development-rules.md#dev-037)

- 合格　[tests/architecture/test_conflict_schedule.py::test_schedule_integrity](items/tests-architecture-test_conflict_schedule-py--test_schedule_integrity-a5c0443d34.md)　検査式 20 箇所

## QA-540

管理担当者は現行のDDLと権限文の前後で停止しても別接続で再開し、元の全行と権限を保持できる。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/test_migration_resumption.py::test_ddl_resumption](items/tests-test_migration_resumption-py--test_ddl_resumption-0eddafeb20.md)　検査式 8 箇所

## QA-541

二重起動で先発と後発が利用ロール未作成を観測しても、重複を失敗として再実行し、補填も一度に保つ。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/test_migration_resumption.py::test_double_migration](items/tests-test_migration_resumption-py--test_double_migration-d60debd7e0.md)　検査式 8 箇所

## QA-542

移行担当者は未補填だけを更新し、全停止位置で補填と版が同時に確定するか旧形式に戻ることを確認できる。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/test_migration_resumption.py::test_format_resumption](items/tests-test_migration_resumption-py--test_format_resumption-036a35a3bd.md)　検査式 10 箇所

## QA-543

利用者は共同読取床と現行版で移行前後の本文と添付を読み、旧画面の再送、権限外の読取を拒否される。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/test_migration_resumption.py::test_app_format_matrix](items/tests-test_migration_resumption-py--test_app_format_matrix-d668fc6eda.md)　検査式 13 箇所

## QA-544

運用担当者は停止・補填・再適用・旧画面再送・権限・共同床の欠落や差替えを検出し、実環境の未測定を区別できる。　[DEV-023](development-rules.md#dev-023)

- 合格　[tests/architecture/test_migration_report.py::test_migration_report](items/tests-architecture-test_migration_report-py--test_migration_report-01dcee8200.md)　検査式 9 箇所

## QA-545

検証者は全モデルの到達数と探索完了を区別し、未登録・除外・未完走・不正な反例を拒否できる。　[DEV-033](development-rules.md#dev-033)

- 合格　[tests/architecture/test_finite_check.py::test_finite_inventory](items/tests-architecture-test_finite_check-py--test_finite_inventory-20e71bca83.md)　検査式 11 箇所

## QA-546

利用者は生成途中のITFによる期待値の改変、名前や操作の入替え、状態欠落を検出できる。　[DEV-033](development-rules.md#dev-033)

- 合格　[tests/architecture/test_finite_check.py::test_finite_named_traces](items/tests-architecture-test_finite_check-py--test_finite_named_traces-18e9895737.md)　検査式 7 箇所

## QA-547

検証者は実行版、試行、コマンド、型検査、ログ、名前付き実行と実装の確定順を再照合できる。　[DEV-033](development-rules.md#dev-033)

- 合格　[tests/architecture/test_finite_check.py::test_finite_producer](items/tests-architecture-test_finite_check-py--test_finite_producer-70c29b5c0a.md)　検査式 10 箇所

## QA-548

検証者は名前付きの閲覧、公開、競合操作を別DBで確定し、Quintの各段階と独立例に照合できる。　[DEV-033](development-rules.md#dev-033)

- 合格　[tests/test_finite_replay.py::test_quint_trace_replay](items/tests-test_finite_replay-py--test_quint_trace_replay-cc61489e44.md)　検査式 3 箇所

## QA-549

審査者は比較元の型や遷移の差替え、結論を前提にする改変、証明の省略を拒否できる。　[DEV-034](development-rules.md#dev-034)

- 合格　[tests/architecture/test_lean_proofs.py::test_lean_floor](items/tests-architecture-test_lean_proofs-py--test_lean_floor-67590334ce.md)　検査式 9 箇所

## QA-550

検証者は公理、依存版、独立カーネル、型の負例の欠落・取違え・実行失敗を検出できる。　[DEV-034](development-rules.md#dev-034)

- 合格　[tests/architecture/test_lean_proofs.py::test_kernel_replay](items/tests-architecture-test_lean_proofs-py--test_kernel_replay-4df8c9a9dd.md)　検査式 8 箇所

## QA-551

審査者は同一SHAの命題・依存ログと実装照合を公開し、旧原本、異なる試行や未実測を拒否できる。　[DEV-034](development-rules.md#dev-034)

- 合格　[tests/architecture/test_lean_proofs.py::test_proof_receipt](items/tests-architecture-test_lean_proofs-py--test_proof_receipt-74673ae7d4.md)　検査式 5 箇所

## QA-552

検証者は実SQLの物理キー、NULL、所属候補、重複、競合と拒否後の全行を独立例と照合できる。　[DEV-035](development-rules.md#dev-035)

- 合格　[tests/architecture/test_sql_meaning.py::test_sql_projection](items/tests-architecture-test_sql_meaning-py--test_sql_projection-3f5fc1193f.md)　検査式 14 箇所

## QA-553

検証者は実装だけ・変換器だけの条件削除、バインドの取違え、未知構文、旧スキーマを拒否できる。　[DEV-020](development-rules.md#dev-020) [DEV-035](development-rules.md#dev-035)

- 合格　[tests/architecture/test_sql_meaning.py::test_sql_model_errors](items/tests-architecture-test_sql_meaning-py--test_sql_model_errors-ccc41ed403.md)　検査式 12 箇所

## QA-554

審査者は証明した発行位置と未証明を区別し、旧SHA、誤った命題、未検査のSQLを公開前に拒否できる。　[DEV-035](development-rules.md#dev-035)

- 合格　[tests/architecture/test_sql_meaning.py::test_sql_proof_receipt](items/tests-architecture-test_sql_meaning-py--test_sql_proof_receipt-b79439f971.md)　検査式 19 箇所

## QA-555

撮影担当者は隔離した新規合成環境でのみ素材を作成でき、禁止入力や異常の後に素材が残らない。　[DEV-041](development-rules.md#dev-041)

- 合格　[tests/architecture/test_tutorial.py::test_tutorial_privacy](items/tests-architecture-test_tutorial-py--test_tutorial_privacy-edbbd4d8a0.md)　検査式 24 箇所

## QA-556

検証者は全手順の時刻、位置、原本、役割と同じ文書・申請世代・公開結果を独立して照合できる。　[DEV-041](development-rules.md#dev-041)

- 合格　[tests/architecture/test_tutorial.py::test_tutorial_manifest](items/tests-architecture-test_tutorial-py--test_tutorial_manifest-98fa23b3a3.md)　検査式 11 箇所

## QA-557

閲覧者は同じ版で照合した二分岐の動画を取得でき、字幕のずれ・復号異常・別原本を検出できる。　[DEV-041](development-rules.md#dev-041)

- 合格　[tests/architecture/test_tutorial.py::test_tutorial_decode](items/tests-architecture-test_tutorial-py--test_tutorial_decode-39b236a36c.md)　検査式 14 箇所

## QA-558

開発者は比較元の全規則と採否を確認し、適用規則の削除や理由・担当の置換を検出できる。　[DEV-011](development-rules.md#dev-011) [DEV-017](development-rules.md#dev-017)

- 合格　[tests/architecture/test_development.py::test_development_registry](items/tests-architecture-test_development-py--test_development_registry-01ab132b9c.md)　検査式 12 箇所

## QA-559

検査担当者は必須工程・追跡ファイルをたどり、実行の迂回や理由のない抑止を拒否できる。　[DEV-011](development-rules.md#dev-011) [DEV-057](development-rules.md#dev-057)

- 合格　[tests/architecture/test_development.py::test_development_scope](items/tests-architecture-test_development-py--test_development_scope-a81776522e.md)　検査式 8 箇所

## QA-560

検査担当者は規則と全開発検査・到達位置を相互にたどり、欠測や再生成との差異を検出できる。　[DEV-011](development-rules.md#dev-011)

- 合格　[tests/architecture/test_development.py::test_development_evidence](items/tests-architecture-test_development-py--test_development_evidence-65016838ef.md)　検査式 13 箇所

## QA-561

開発者は配布する関数・モジュールの規模上限と旧実装の限定範囲を確認し、上限の緩和を拒否できる。　[DEV-056](development-rules.md#dev-056)

- 合格　[tests/architecture/test_python_policy.py::test_delivery_limits](items/tests-architecture-test_python_policy-py--test_delivery_limits-78313bca66.md)　検査式 10 箇所

## QA-562

開発者は規約に合うHTTP処理と例外の報告を保ち、同期入出力・期限なし通信・空の例外処理・曖昧な命名を防げる。　[DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059)

- 合格　[tests/architecture/test_python_policy.py::test_delivery_handlers](items/tests-architecture-test_python_policy-py--test_delivery_handlers-924cbc815d.md)　検査式 4 箇所

## QA-563

開発者は実際のビルド対象から規模を再測定し、配布漏れや理由を失った例外と読取契約の変更を検出できる。　[DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059)

- 合格　[tests/architecture/test_python_policy.py::test_delivery_measurements](items/tests-architecture-test_python_policy-py--test_delivery_measurements-ed365beba4.md)　検査式 15 箇所

## QA-564

配布と開発の各領域を両方の型検査と追加規則で調べ、例外の追加とSDKの不一致を拒否する。　[DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)

- 合格　[tests/architecture/test_static_checks.py::test_static_areas](items/tests-architecture-test_static_checks-py--test_static_areas-b4842ca8b9.md)　検査式 29 箇所

## QA-565

検査器の実出力と診断位置を照合し、正常例の誤検出・対照の見逃し・対象欠落を拒否する。　[DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)

- 合格　[tests/architecture/test_static_checks.py::test_static_diagnostics](items/tests-architecture-test_static_checks-py--test_static_diagnostics-80d642cdc0.md)　検査式 16 箇所

## QA-566

同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。　[DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)

- 合格　[tests/architecture/test_static_checks.py::test_static_record](items/tests-architecture-test_static_checks-py--test_static_record-5a9b338b94.md)　検査式 30 箇所

## QA-567

並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。　[DEV-024](development-rules.md#dev-024) [DEV-026](development-rules.md#dev-026)

- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_http［False-False］](items/tests-architecture-layout-test_boundaries-py--test_layout_http-False-False--b89fad3d7d.md)　検査式 21 箇所
- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_http［False-True］](items/tests-architecture-layout-test_boundaries-py--test_layout_http-False-True--61ea6c84df.md)　検査式 21 箇所
- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_http［True-False］](items/tests-architecture-layout-test_boundaries-py--test_layout_http-True-False--361c4b5185.md)　検査式 21 箇所
- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_http［True-True］](items/tests-architecture-layout-test_boundaries-py--test_layout_http-True-True--3c7a678227.md)　検査式 21 箇所

## QA-568

全HTTP登録を実入口・依存・履歴と突合し、未追跡の登録や受付内のファイル同期操作を見逃さない。　[DEV-013](development-rules.md#dev-013) [DEV-024](development-rules.md#dev-024)

- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_routes](items/tests-architecture-layout-test_boundaries-py--test_layout_routes-1282916819.md)　検査式 9 箇所

## QA-569

検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。　[DEV-026](development-rules.md#dev-026)

- 合格　[tests/architecture/layout/test_boundaries.py::test_indexed_citations](items/tests-architecture-layout-test_boundaries-py--test_indexed_citations-4c37e391b0.md)　検査式 10 箇所

## QA-570

実配布先と同じ階層で全画面の読込みを照合し、旧配置・不足・逆依存・循環・非公開名への越境を拒否する。　[DEV-013](development-rules.md#dev-013)

- 合格　[tests/architecture/layout/test_boundaries.py::test_layout_browser](items/tests-architecture-layout-test_boundaries-py--test_layout_browser-100a0681bb.md)　検査式 12 箇所

## QA-571

閲覧許可を失った引用が一つあれば回答全体を外し、許可が続く別回答と新しい要求を残す。　[DEV-040](development-rules.md#dev-040)

- 合格　[packages/frontend/tests/test_reader_state.py::test_reader_state_scope](items/packages-frontend-tests-test_reader_state-py--test_reader_state_scope-0fb326c8b5.md)　検査式 7 箇所

## QA-572

開発者は目的・名前のないボタン、危険操作の誤分類と、編集専用の例外を汎用画面に追加する変更を検出できる。　[DEV-062](development-rules.md#dev-062)

- 合格　[tests/architecture/test_ui_controls.py::test_ui_control_contract](items/tests-architecture-test_ui_controls-py--test_ui_control_contract-3dd471b730.md)　検査式 9 箇所

## QA-573

開発者は共通の一覧、余白、フォーカス、危険操作の適用漏れと、重ね順や色を直接指定した画面を拒否できる。　[DEV-062](development-rules.md#dev-062)

- 合格　[tests/architecture/test_ui_controls.py::test_ui_control_styles](items/tests-architecture-test_ui_controls-py--test_ui_control_styles-e53ba2918e.md)　検査式 5 箇所

## QA-574

閲覧・実行・危険な変更は名前と役割を失わず、許可された選択肢だけを本来のボタンとして描画する。　[DEV-062](development-rules.md#dev-062)

- 合格　[packages/frontend/tests/test_controls.py::test_control_attributes](items/packages-frontend-tests-test_controls-py--test_control_attributes-7d134985a3.md)　検査式 12 箇所

## QA-575

各受入から実画面と記事へ往復でき、追加画面の未掲載、廃止、誤権限、操作文と条件の誤参照を拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_manual_catalog.py::test_manual_catalog](items/tests-architecture-test_manual_catalog-py--test_manual_catalog-3e0057e5d6.md)　検査式 13 箇所

## QA-576

配備した画面の操作案内を再生成し、古い手順、違う配布物とHTMLへのフォールバックを拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_manual_catalog.py::test_manual_public](items/tests-architecture-test_manual_catalog-py--test_manual_public-4bc47615ee.md)　検査式 9 箇所

## QA-577

許可が変わると案内、開始手順と検索結果から対象の画面を取り除き、別の条件で操作できる手順を残す。　[DEV-030](development-rules.md#dev-030)

- 合格　[packages/frontend/tests/test_articles.py::test_article_permissions](items/packages-frontend-tests-test_articles-py--test_article_permissions-0a9379775d.md)　検査式 18 箇所

## QA-578

実部品の座標・文言番号だけを許可し、操作不能な明暗の例に対象と隣を残して、危険属性や不可視の部品を拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_pages.py::test_guide_components](items/tests-architecture-test_guide_pages-py--test_guide_components-8726ddc38e.md)　検査式 16 箇所

## QA-579

通常ガイドの撮影元、テーマ、SHA、試行、原画・赤枠の対を拘束し、旧画面や欠測、秘密値の持ち込みを拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_pages.py::test_guide_page_sources](items/tests-architecture-test_guide_pages-py--test_guide_page_sources-d975c3c0a5.md)　検査式 6 箇所

## QA-580

配布したHTMLを全件読み戻し、旧SHA、別の画像、危険な要素の追記、異なる形式と余分なページを拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_guide_pages.py::test_guide_page_release](items/tests-architecture-test_guide_pages-py--test_guide_page_release-f779045f53.md)　検査式 8 箇所

## QA-581

比較版の固定証跡と最新実行を照合し、欠測、実行中、失敗、別版・古い試行・原本改変時は全件を実行する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_difference.py::test_difference_source](items/tests-architecture-test_difference-py--test_difference_source-0c962b557f.md)　検査式 8 箇所

## QA-582

実装の依存・共有ソースの実呼出・文書を優先し、不明な差分と定期実行で全件を新規測定する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_difference.py::test_difference_selection](items/tests-architecture-test_difference-py--test_difference_selection-5c8178e0b5.md)　検査式 22 箇所

## QA-583

二つの担当を全件収集・受入と再照合し、未実行、分母の増減・二重実行、計測と合成テンプレートの改変を拒否する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_difference.py::test_difference_execution](items/tests-architecture-test_difference-py--test_difference_execution-1375ad8d00.md)　検査式 23 箇所

## QA-584

本文編集は元のコード検査を打ち切らず、最新の正文と同じPR・同じ版の成功した原本だけを照合する。　[DEV-051](development-rules.md#dev-051)

- 合格　[tests/architecture/test_difference.py::test_edited_review](items/tests-architecture-test_difference-py--test_edited_review-00dcb24962.md)　検査式 16 箇所

## QA-585

全受入条件の個別実行とCIの実入口を生成し、古い手順や書換え・登録漏れを拒否する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_entrypoints.py::test_developer_procedures](items/tests-architecture-test_entrypoints-py--test_developer_procedures-01e0fc934e.md)　検査式 22 箇所

## QA-586

手順の壊れた相対リンク、削除タスクや循環、存在しない実行先と引数を拒否する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_entrypoints.py::test_procedure_targets](items/tests-architecture-test_entrypoints-py--test_procedure_targets-0d5cc7080b.md)　検査式 9 箇所

## QA-587

環境変数と秘密情報は名前だけを列挙し、認証値の直書きや配備先の変更を拒否する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_entrypoints.py::test_procedure_secrecy](items/tests-architecture-test_entrypoints-py--test_procedure_secrecy-be85f588ec.md)　検査式 6 箇所

## QA-588

ローカル起動で合成用サーバーに認証値と外部の保存先を渡さず、終了時に一時データを消去する。　[DEV-029](development-rules.md#dev-029)

- 合格　[tests/architecture/test_entrypoints.py::test_local_portal_isolation](items/tests-architecture-test_entrypoints-py--test_local_portal_isolation-f40c4c05f2.md)　検査式 4 箇所

## QA-589

配布した容量記録と合成結果を同じ統合版に固定し、予約同時実行の残量ゼロと超過を分ける。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_account_capacity.py::test_capacity_account_source](items/tests-architecture-test_account_capacity-py--test_capacity_account_source-991ff4714f.md)　検査式 12 箇所

## QA-590

公式SDKの合成応答で対象アカウントとリージョンを照合し、未予約枠を実行中の関数数と取り違えない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_account_capacity.py::test_capacity_account_observation](items/tests-architecture-test_account_capacity-py--test_capacity_account_observation-cb44fa969c.md)　検査式 6 箇所

## QA-591

明示的な照会だけで非公開の割当記録を保存し、失敗時は前回の残量・認証情報・生のエラーを残さない。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_account_capacity.py::test_capacity_account_local_record](items/tests-architecture-test_account_capacity-py--test_capacity_account_local_record-00cf058df4.md)　検査式 11 箇所

## QA-592

案内の対象とする全操作に正しい画面・役割・操作名・検査区間を結び、別操作へのすり替えを拒む。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_manual_actions.py::test_operation_guide_source](items/tests-architecture-test_manual_actions-py--test_operation_guide_source-9ddcf6457a.md)　検査式 15 箇所

## QA-593

手動更新の実行結果を自動読込や他の同一API、別画面、拒否、確定状態未検査で代用させない。　[DEV-038](development-rules.md#dev-038)

- 合格　[tests/architecture/test_manual_actions.py::test_operation_guide_intervals](items/tests-architecture-test_manual_actions-py--test_operation_guide_intervals-d4ea298219.md)　検査式 6 箇所

## QA-594

入力台帳を通常・隔離の実行範囲と合格した全ケースに結び未接続・未到達・別版を拒否する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_observations.py::test_input_observations](items/tests-architecture-test_input_observations-py--test_input_observations-920b78e808.md)　検査式 17 箇所

## QA-595

全ての通常入力検査が本来のブラウザー工程から一意に到達可能で表計算と混在しない。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_observations.py::test_input_inventory_reachable](items/tests-architecture-test_input_observations-py--test_input_inventory_reachable-71dadcf05b.md)　検査式 4 箇所

## QA-596

本文と添付を版ごとに一度だけ書き、既存の原本を守り読込エラーでも応答を閉じる。　[DEV-019](development-rules.md#dev-019)

- 合格　[packages/database/tests/test_objects.py::test_revision_objects](items/packages-database-tests-test_objects-py--test_revision_objects-1eb3233822.md)　検査式 8 箇所

## QA-597

合成結果の公開割当との差を対象ごとの最大数で算出し、条件分岐や不明な参照先は未判定にする。　[DEV-042](development-rules.md#dev-042)

- 合格　[tests/architecture/test_account_capacity.py::test_capacity_service_estimates](items/tests-architecture-test_account_capacity-py--test_capacity_service_estimates-f1b3121ee9.md)　検査式 20 箇所

## UI-001

文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_required_fields_match_models](items/tests-architecture-test_portal-py--test_required_fields_match_models-ea8ed53e0e.md)　検査式 14 箇所

## UI-002

各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence](items/tests-architecture-test_portal-py--test_guide_steps_have_browser_evidence-0950609b37.md)　検査式 8 箇所

## UI-003

プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。　[DEV-030](development-rules.md#dev-030) [DEV-062](development-rules.md#dev-062)

- 合格　[tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses](items/tests-architecture-test_portal-py--test_purpose_menu_matches_permissions_and_addresses-913357f4eb.md)　検査式 28 箇所

## UI-034

手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images](items/tests-architecture-test_portal-py--test_guide_assets_reject_missing_or_duplicate_images-10364f033d.md)　検査式 33 箇所

## UI-035

表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_editor_table_contract](items/tests-architecture-test_portal-py--test_editor_table_contract-23f811473b.md)　検査式 6 箇所

## UI-036

兼務者のタスク件数と最終ページが一致し、失効した閲覧承認に操作画面を出さない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_task_board](items/tests-architecture-test_portal-py--test_task_board-69fe6ee60a.md)　検査式 8 箇所

## UI-037

閲覧可能な一覧の文書だけをスペースで絞り込み、同名の所属や非表示の上位組織と混同しない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope](items/tests-architecture-test_portal-py--test_space_navigation_preserves_visible_scope-0f50ef55e3.md)　検査式 7 箇所

## UI-052

取り込み先を確認してMarkdownと添付を選び、保存前に文書名・節・同梱した添付と同名を含むファイルごとのエラーを確認できる。　[DEV-055](development-rules.md#dev-055)

- 合格　[tests/architecture/test_markdown_intake.py::test_markdown_intake](items/tests-architecture-test_markdown_intake-py--test_markdown_intake-ee08f9c289.md)　検査式 32 箇所

## UI-053

空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract](items/tests-architecture-test_portal-py--test_rich_editor_roundtrip_contract-72c5c22dbe.md)　検査式 14 箇所

## UI-054

開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。　[DEV-040](development-rules.md#dev-040)

- 合格　[tests/test_api.py::test_reader_citation_scope_and_revision](items/tests-test_api-py--test_reader_citation_scope_and_revision-ee615e80b3.md)　検査式 12 箇所

## UI-055

本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。　[DEV-040](development-rules.md#dev-040)

- 合格　[tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision](items/tests-architecture-test_portal-py--test_attachment_failure_then_retry_uses_same_revision-a75a5b006b.md)　検査式 8 箇所

## UI-056

日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_header_search_uses_committed_text](items/tests-architecture-test_portal-py--test_header_search_uses_committed_text-da230f4820.md)　検査式 4 箇所

## UI-057

共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_portal.py::test_field_validation_accessible_description](items/tests-architecture-test_portal-py--test_field_validation_accessible_description-538f308a82.md)　検査式 7 箇所

## UI-058

役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。　[DEV-030](development-rules.md#dev-030)

- 合格　[tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions](items/tests-architecture-test_portal-py--test_guide_followups_match_registered_steps_and_conditions-9ea320702d.md)　検査式 43 箇所

## UI-059

移管先は移管のときだけ必須とし、未入力と中止では組織を変えない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_admin_move_destination_follows_action](items/tests-architecture-test_portal-py--test_admin_move_destination_follows_action-316185b77c.md)　検査式 7 箇所

## UI-060

管理者だけが移管の影響範囲と取り消しの案内を読み、対応する実画面の証拠を開ける。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_organization_move_guide_matches_preview](items/tests-architecture-test_portal-py--test_organization_move_guide_matches_preview-3baaa2cdbe.md)　検査式 5 箇所

## UI-061

通知画面を開くと未読と要対応が別に見え、取得できない場合は件数を出さず再試行できる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry](items/tests-architecture-test_portal-py--test_notice_feed_is_visible_on_entry-166f83e32a.md)　検査式 6 箇所

## UI-062

同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader](items/tests-architecture-test_portal-py--test_notice_tabs_share_receipts_only_for_same_reader-d296563fd7.md)　検査式 7 箇所

## UI-063

招待の形式を送信前に検査し、中止や形式違反では送信せず、失敗後は同じ入力で一度だけ再試行できる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_invitation_input_contract](items/tests-architecture-test_portal-py--test_invitation_input_contract-e4fd32b61f.md)　検査式 8 箇所

## UI-064

不足した添付はファイル選択を案内し、同じ名前へのあいまいな参照はMarkdownの行で知らせる。　[DEV-055](development-rules.md#dev-055)

- 合格　[tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery](items/tests-architecture-test_markdown_intake-py--test_intake_missing_attachment_recovery-5b72d2b99a.md)　検査式 6 箇所

## UI-065

保存前のプレビューは引継ぎ・取込み・追加から選んだ添付にだけMarkdownのリンクを結び付ける。　[DEV-055](development-rules.md#dev-055)

- 合格　[tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names](items/tests-architecture-test_markdown_intake-py--test_intake_preview_attachment_names-66cafe770f.md)　検査式 4 箇所

## UI-066

文書の質問で回答待ちと時間切れが操作位置から見え、同じ入力を保って再試行できる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_reader_deadline_feedback](items/tests-architecture-test_portal-py--test_reader_deadline_feedback-ebe5d58b8e.md)　検査式 3 箇所

## UI-067

狭い画面の質問パネルで待機と時間切れを読み、閉じても入力と本文の位置を保つ。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_drawer_deadline_feedback](items/tests-architecture-test_portal-py--test_drawer_deadline_feedback-713adc0825.md)　検査式 4 箇所

## UI-068

周知の対象と内容だけを入力欄に結び付け、必須・文字数はAPI定義に従う。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_bulletin_inputs_use_the_api_contract](items/tests-architecture-test_portal-py--test_bulletin_inputs_use_the_api_contract-f2cadcbb85.md)　検査式 6 箇所

## UI-069

氏名と表示名だけを更新入力に結び、必須・文字数はAPI定義に従う。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract](items/tests-architecture-test_portal-py--test_profile_inputs_use_the_api_contract-a9e41b3940.md)　検査式 7 箇所

## UI-070

回答時だけ本文を必須とし、回答の文字数をAPI定義から取り出す。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_inquiry_answer_uses_conditional_api_contract](items/tests-architecture-test_portal-py--test_inquiry_answer_uses_conditional_api_contract-e17726ee6f.md)　検査式 7 箇所

## UI-071

改訂理由を任意とし、下書きと改訂申請の共通の長さに従う。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract](items/tests-architecture-test_portal-py--test_revision_reason_uses_optional_api_contract-aeaf2186e7.md)　検査式 5 箇所

## UI-072

管理者が新規属性のキーを切り詰めずに検証し、編集では既存キーの公開範囲を更新できる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract](items/tests-architecture-test_portal-py--test_metadata_inputs_use_the_api_contract-769cb3c5df.md)　検査式 12 箇所

## UI-073

執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_document_creation_requires_member_project](items/tests-architecture-test_portal-py--test_document_creation_requires_member_project-00ec96a63e.md)　検査式 13 箇所

## UI-074

規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting](items/tests-architecture-test_portal-py--test_rule_proposal_can_discard_without_submitting-8272d54c19.md)　検査式 4 箇所

## UI-075

規程の観点が件数・1行の上限を超えるか重複するとき、修正欄を示し、送信せず入力を保つ。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract](items/tests-architecture-test_portal-py--test_rule_checks_follow_list_size_contract-bfd84206e9.md)　検査式 11 箇所

## UI-076

管理者が項目名を直す間、入力と公開範囲を保ち、修正前は送信しない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction](items/tests-architecture-test_portal-py--test_metadata_label_keeps_over_limit_value_for_correction-2342c3d448.md)　検査式 5 箇所

## UI-077

管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract](items/tests-architecture-test_portal-py--test_approval_policy_orders_use_the_route_contract-ce59d231d0.md)　検査式 10 箇所

## UI-078

差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length](items/tests-architecture-test_portal-py--test_review_return_uses_vote_reason_length-27aa115655.md)　検査式 6 箇所

## UI-079

閲覧差戻し理由は任意のまま、文字数はAccessVoteの定義に従う。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_access_return_reason_uses_optional_api_contract](items/tests-architecture-test_portal-py--test_access_return_reason_uses_optional_api_contract-835d2651db.md)　検査式 4 箇所

## UI-080

公開文書への質問が上限を超えたら入力を保って送信せず、修正した質問だけを一度送る。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_public_question_preserves_over_limit_input](items/tests-architecture-test_portal-py--test_public_question_preserves_over_limit_input-1752c7c1a8.md)　検査式 5 箇所

## UI-081

文書内の質問が上限を超えたら入力と会話を保持し、修正後は同じ文書に一度だけ質問する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input](items/tests-architecture-test_portal-py--test_document_question_preserves_over_limit_input-0959bbed3a.md)　検査式 5 箇所

## UI-082

保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings](items/tests-architecture-test_portal-py--test_group_cancel_preserves_saved_settings-6f9371586f.md)　検査式 3 箇所

## UI-083

個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request](items/tests-architecture-test_portal-py--test_personal_draft_body_bytes_before_request-2c36626a51.md)　検査式 4 箇所

## UI-084

2つの検索欄は空欄のまま使え、200文字を超えた入力は保持して通信せず、取得失敗の後も一覧位置を保って再試行できる。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_search_inputs.py::test_search_input_contract](items/tests-architecture-test_search_inputs-py--test_search_input_contract-572f060a5a.md)　検査式 20 箇所

## UI-085

適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract](items/tests-architecture-test_review_inputs-py--test_review_fact_conditional_contract-38e2c53ee0.md)　検査式 18 箇所

## UI-086

閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_collection_inputs.py::test_collection_input_limits](items/tests-architecture-test_collection_inputs-py--test_collection_input_limits-1d706304fe.md)　検査式 28 箇所

## UI-087

公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_editor_limits.py::test_direct_editor_input_contract](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md)　検査式 21 箇所

## UI-088

任意の期間・要求IDを狭めずに検証し、訂正後は実際の集計・出力を行う。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract](items/tests-architecture-test_dashboard_inputs-py--test_dashboard_input_contract-7d398070a1.md)　検査式 11 箇所

## UI-089

種別と管理権限に一致する候補だけを表示し、非管理者は自分をリーダーに含める。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_organization_inputs.py::test_organization_input_contract](items/tests-architecture-test_organization_inputs-py--test_organization_input_contract-039e146fad.md)　検査式 11 箇所

## UI-090

入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations](items/tests-architecture-test_input_inventory-py--test_input_inventory_matches_declarations-a6b55c3862.md)　検査式 23 箇所

## UI-091

規程判定の不一致引用や存在しない判定IDを送信したとき、原因を案内し入力を保持して修正する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_review_inputs.py::test_review_error_input_retention](items/tests-architecture-test_review_inputs-py--test_review_error_input_retention-5ce7a5e5b8.md)　検査式 3 箇所

## UI-092

規程名201文字は送信せず、規程提案・属性更新の失敗後も入力を保持する。　[DEV-053](development-rules.md#dev-053)

- 合格　[tests/architecture/test_form_retry.py::test_form_retry_preserves_input](items/tests-architecture-test_form_retry-py--test_form_retry_preserves_input-6bafab3d25.md)　検査式 5 箇所

## UI-093

認可・公開版の不一致で拒否された根拠は表示を消し、入力を残して現在の候補を取得する。　[DEV-039](development-rules.md#dev-039)

- 合格　[tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof](items/tests-architecture-test_review_inputs-py--test_review_authority_loss_removes_proof-4bb4740513.md)　検査式 5 箇所

## UI-205

APIとブラウザーで単一の副作用なし数式正本を使い、偽の同名コピーを拒否する。　[DEV-050](development-rules.md#dev-050)

- 合格　[tests/architecture/test_browser_python_trace.py::test_browser_formula_uses_exact_shared_source](items/tests-architecture-test_browser_python_trace-py--test_browser_formula_uses_exact_shared_source-77a6a18928.md)　検査式 27 箇所

## 適用ファイル

- .agents/skills/verify-fumitsugi-tests/SKILL.md　[DEV-016](development-rules.md#dev-016)
- .agents/skills/write-fumitsugi-pr/SKILL.md　[DEV-016](development-rules.md#dev-016)
- .editorconfig　[DEV-016](development-rules.md#dev-016)
- .gitattributes　[DEV-016](development-rules.md#dev-016)
- .githooks/commit-msg　[DEV-005](development-rules.md#dev-005) [DEV-016](development-rules.md#dev-016)
- .githooks/pre-commit　[DEV-005](development-rules.md#dev-005) [DEV-016](development-rules.md#dev-016)
- .githooks/pre-push　[DEV-005](development-rules.md#dev-005) [DEV-016](development-rules.md#dev-016)
- .githooks/scan-secrets　[DEV-005](development-rules.md#dev-005) [DEV-016](development-rules.md#dev-016)
- .githooks/secrets.config　[DEV-005](development-rules.md#dev-005) [DEV-016](development-rules.md#dev-016)
- .github/dependabot.yml　[DEV-016](development-rules.md#dev-016)
- .github/pull_request_template.md　[DEV-016](development-rules.md#dev-016) [DEV-028](development-rules.md#dev-028)
- .github/workflows/check.yml　[DEV-003](development-rules.md#dev-003) [DEV-005](development-rules.md#dev-005) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029) [DEV-051](development-rules.md#dev-051)
- .github/workflows/deploy.yml　[DEV-003](development-rules.md#dev-003) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029) [DEV-051](development-rules.md#dev-051)
- .github/workflows/recover-evidence.yml　[DEV-003](development-rules.md#dev-003) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029) [DEV-051](development-rules.md#dev-051)
- .github/workflows/recovery.yml　[DEV-003](development-rules.md#dev-003) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029) [DEV-051](development-rules.md#dev-051)
- .github/workflows/review.yml　[DEV-003](development-rules.md#dev-003) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029) [DEV-051](development-rules.md#dev-051)
- .gitignore　[DEV-016](development-rules.md#dev-016)
- .gitmessage.txt　[DEV-016](development-rules.md#dev-016)
- AGENTS.md　[DEV-016](development-rules.md#dev-016)
- README.md　[DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029)
- Taskfile.yml　[DEV-016](development-rules.md#dev-016) [DEV-029](development-rules.md#dev-029)
- conftest.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- demo/concept.js　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- demo/operation.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-041](development-rules.md#dev-041)
- demo/render.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- demo/safe_clone.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-041](development-rules.md#dev-041)
- deploy/approval-graph.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- deploy/aws/github-actions-oidc.yml　[DEV-015](development-rules.md#dev-015)
- deploy/aws/verify-failure-filter.json　[DEV-015](development-rules.md#dev-015)
- deploy/aws/verify-release-versions.json　[DEV-015](development-rules.md#dev-015)
- deploy/native-spreadsheet.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- deploy/rollback.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- lean-toolchain　[DEV-016](development-rules.md#dev-016)
- packages/agent/src/candidates.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/agent/src/embeddings.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-044](development-rules.md#dev-044) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/agent/src/retrieval.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/agent/src/semantic.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/activity.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/api.py　[DEV-001](development-rules.md#dev-001) [DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-052](development-rules.md#dev-052) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/announcements.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/approvals.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/documents.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/inquiries.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/knowledge.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/organizations.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/profiles.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/publication.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/regulations.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/apis/reports.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/approval_graph.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/authentication.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/browser_session.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/catalog.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-021](development-rules.md#dev-021) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/core/citations.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/cover_image.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/directory.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/errors.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/event_log.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-047](development-rules.md#dev-047) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/governance.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/insights.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/messages.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/native_activation.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/native_evidence.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/native_review.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/office.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/office_letters.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/office_versions.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/operations.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-048](development-rules.md#dev-048) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/organization_changes.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/outbox.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/publication_review_data.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/common.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/documents.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/governance.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/knowledge.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/permissions.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/responses/security.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/reviews.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/schemas.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-024](development-rules.md#dev-024) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/spreadsheet.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/verification_cleanup.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/wiki.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-019](development-rules.md#dev-019) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/backend/src/worker.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-023](development-rules.md#dev-023) [DEV-025](development-rules.md#dev-025) [DEV-026](development-rules.md#dev-026) [DEV-027](development-rules.md#dev-027) [DEV-045](development-rules.md#dev-045) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/database/src/objects.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-019](development-rules.md#dev-019) [DEV-020](development-rules.md#dev-020) [DEV-023](development-rules.md#dev-023) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/database/src/store.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-019](development-rules.md#dev-019) [DEV-020](development-rules.md#dev-020) [DEV-021](development-rules.md#dev-021) [DEV-022](development-rules.md#dev-022) [DEV-023](development-rules.md#dev-023) [DEV-026](development-rules.md#dev-026) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/database/tests/test_objects.py　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/frontend/public/index.html　[DEV-006](development-rules.md#dev-006) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/frontend/public/ui.css　[DEV-006](development-rules.md#dev-006) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/actions/attachment_download.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-040](development-rules.md#dev-040) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/actions/markdown_import.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/actions/reader_ai.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-040](development-rules.md#dev-040) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/apis/session.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/app.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/approval_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-025](development-rules.md#dev-025) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/controls.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_charts.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_controls.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_grid.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_mail.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_paper.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_reader.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_text.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/office_view.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/publication_review.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/shell.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/components/ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/editor.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_batch.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_borders.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_chart_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_data_model.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_data_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_export_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_format.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_formula.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_grid.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_grid_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_import_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_inline_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_merges.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_pivot_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_rule_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_state.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_table_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/native_tables.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/governance_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/intake_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/manual.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/office_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/reader.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-040](development-rules.md#dev-040) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/review_ui.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/pages/workspace.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/rich_editor.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/routing/navigation.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/runtime/articles.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/runtime/dashboard_inputs.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/runtime/guide.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/runtime/organization_inputs.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/src/web_app/runtime/reader_state.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-012](development-rules.md#dev-012) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-040](development-rules.md#dev-040) [DEV-053](development-rules.md#dev-053) [DEV-055](development-rules.md#dev-055) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/frontend/tests/test_articles.py　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/frontend/tests/test_controls.py　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/frontend/tests/test_reader_state.py　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/infra/app.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-042](development-rules.md#dev-042) [DEV-047](development-rules.md#dev-047) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/infra/approval_graph_floor.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-042](development-rules.md#dev-042) [DEV-047](development-rules.md#dev-047) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/encoder/handler.py　[DEV-007](development-rules.md#dev-007) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-043](development-rules.md#dev-043) [DEV-044](development-rules.md#dev-044) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/encoder/pyproject.toml　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-043](development-rules.md#dev-043) [DEV-044](development-rules.md#dev-044)
- packages/model/encoder/uv.lock　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-043](development-rules.md#dev-043) [DEV-044](development-rules.md#dev-044)
- packages/model/src/decision.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-018](development-rules.md#dev-018) [DEV-046](development-rules.md#dev-046) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/fonts/NotoSansMath-Regular.ttf　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/model/src/fonts/OFL.txt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/model/src/office_analysis.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_arrays.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_bibliography.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_book.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_catalog.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_changes.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_chart.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_chartx.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_clipboard.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_comparison.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_compatibility.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_create.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_document.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_drawing.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_elements.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_embedded.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_equation.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_external.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_field_update.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_fields.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_filter.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_footnotes.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_form.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_formula.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_functions.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_index.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_japanese.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_local.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_lookup.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_markdown.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_math_picture.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_media.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_merge.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_notes.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_opc.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_outline.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_package.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_paper.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_paste.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_pdf.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_pdf_page.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_pivot.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_pivot_fields.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_print.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_proof.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_protection.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_raster.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_recipients.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_references.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_review.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_rules.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_search.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_sections.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_sensitivity.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_shapes.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_sheet.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_slicer.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_sources.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_styles.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_table_paper.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_table_style.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_table_text.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_tables.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_template.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_tracking.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_typography.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_word.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_word_catalog.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_word_chart.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_word_paste.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_word_table.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/office_workspace.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_chart.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_data_table.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_display.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_export.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_formula.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_functions.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_import.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_layout.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_limits.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_pivot.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_rules.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/model/src/spreadsheet_workbook.py　[DEV-002](development-rules.md#dev-002) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/build_encoder.py　[DEV-006](development-rules.md#dev-006) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/build_frontend.py　[DEV-006](development-rules.md#dev-006) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/build_lambda.py　[DEV-006](development-rules.md#dev-006) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-043](development-rules.md#dev-043) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/acceptance_verdict.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-051](development-rules.md#dev-051) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/account_capacity.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-042](development-rules.md#dev-042) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/alias_history.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/approval_graph_rollout.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/architecture_matrix.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-051](development-rules.md#dev-051) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/archive_storage.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/artifact_source.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/assurance.py　[DEV-007](development-rules.md#dev-007) [DEV-011](development-rules.md#dev-011) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/auth_smoke.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/browser_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/browser_download.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/browser_runs.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-050](development-rules.md#dev-050) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/browser_trace.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/capacity.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-042](development-rules.md#dev-042) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/capacity_estimates.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-042](development-rules.md#dev-042) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/check_text.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/cognito/index.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-056](development-rules.md#dev-056) [DEV-057](development-rules.md#dev-057) [DEV-058](development-rules.md#dev-058) [DEV-059](development-rules.md#dev-059) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/conflict_schedule.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-037](development-rules.md#dev-037) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/core_capture.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/decision_examples.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-036](development-rules.md#dev-036) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/decision_report.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-036](development-rules.md#dev-036) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/decision_space.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-036](development-rules.md#dev-036) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/dependencies.py　[DEV-007](development-rules.md#dev-007) [DEV-009](development-rules.md#dev-009) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/design_check.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-029](development-rules.md#dev-029) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/developer_guide.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-029](development-rules.md#dev-029) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/development.py　[DEV-007](development-rules.md#dev-007) [DEV-011](development-rules.md#dev-011) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/difference.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-051](development-rules.md#dev-051) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/entrypoints.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-029](development-rules.md#dev-029) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/evidence_inputs.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/feature_receipt.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/finite_check.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-033](development-rules.md#dev-033) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/finite_traces.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-033](development-rules.md#dev-033) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/formal_scope.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-031](development-rules.md#dev-031) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/gates.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-051](development-rules.md#dev-051) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/guide_images.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/guide_pages.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/guide_range_probe.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/guide_stage_ranges.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/guide_traceability.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/history.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-028](development-rules.md#dev-028) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/history_impact.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-028](development-rules.md#dev-028) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/incident.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-048](development-rules.md#dev-048) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/input_observations.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-039](development-rules.md#dev-039) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/lean_proofs.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-034](development-rules.md#dev-034) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/lifecycle.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/manual_catalog.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/migration_report.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/monthly.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_distribution.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_guide_index.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-030](development-rules.md#dev-030) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_perf_receipt.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_print_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_pyodide_unit.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_spreadsheet_browser.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_spreadsheet_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_spreadsheet_floor.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/native_travel_receipt.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/objectives.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-027](development-rules.md#dev-027) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/obligation_scope.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-032](development-rules.md#dev-032) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/obligations.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-032](development-rules.md#dev-032) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/office_report.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/operation_report.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/portal_shards.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-050](development-rules.md#dev-050) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/production_receipt.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/provenance.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/provenance_coverage.ini　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/ci/publish_evidence.sh　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/ci/python_policy.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/quint_checks.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/reachability.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-014](development-rules.md#dev-014) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/readback.sh　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/ci/recover_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/registry.py　[DEV-001](development-rules.md#dev-001) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-027](development-rules.md#dev-027) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/release.py　[DEV-003](development-rules.md#dev-003) [DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/requirements.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/review_check.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-051](development-rules.md#dev-051) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/rollout.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/sanitize_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-010](development-rules.md#dev-010) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/screen_privacy.py　[DEV-007](development-rules.md#dev-007) [DEV-010](development-rules.md#dev-010) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/source_policy.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/spec_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-036](development-rules.md#dev-036) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/sql_proofs.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-035](development-rules.md#dev-035) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/static_checks.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/static_receipt.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/suite_layout.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/ui_controls.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061) [DEV-062](development-rules.md#dev-062)
- packages/tools/ci/video.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-041](development-rules.md#dev-041) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/video_codec.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-041](development-rules.md#dev-041) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/ci/video_manifest.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-041](development-rules.md#dev-041) [DEV-054](development-rules.md#dev-054) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/design_docs.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/log_inventory.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-047](development-rules.md#dev-047) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/access_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/admin_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/approval_graph_compatibility.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/archive_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/audit_scale.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/authorization_cases.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/body_contract.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/browser_actions.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/browser_contract.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/cedar_archive96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_comparison.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_lifecycle96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_native96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_observations.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/cedar_operations96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_parallel96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/cedar_remaining96.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/compare_lean.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-046](development-rules.md#dev-046) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/condition_results.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/coverage_gate.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/crypto_inventory.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/dashboard_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/decision_orders.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-036](development-rules.md#dev-036) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/draft_retry99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/encoder_journey.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/encoder_probe.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/encoder_unit.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/failure_delivery.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/failure_delivery.py.lock　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/frontend_browser_coverage.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/frontend_build_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/frontend_coverage_boot.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/frontend_coverage_report.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/frontend_pyodide_unit.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/frontend_pyodide_unit.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/graph_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/http_contracts.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-052](development-rules.md#dev-052) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/http_trace.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/inquiry_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/interruptions.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/lambda_build_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-043](development-rules.md#dev-043) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/lifecycle_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/local_portal.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-029](development-rules.md#dev-029) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/manual_actions.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/manual_operation_map.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/migration_lab.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-023](development-rules.md#dev-023) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/mutation.py　[DEV-004](development-rules.md#dev-004) [DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/native_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/native_spreadsheet_compatibility.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/obligation_runtime.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/operation_contract.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/operation_contract.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/operations_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/paging_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/parameter_contract.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/permission_inventory.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/provenance_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/publication_replay.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/reader_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/reader_journey99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/record_fields.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/recovery.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/recovery_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/regression.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/release_drill.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/remaining_policy96.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/request_contract.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/review_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/screen_routes.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/screen_source.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/settings_actions99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/sql_meaning.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-035](development-rules.md#dev-035) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/sql_mutations.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-035](development-rules.md#dev-035) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/sql_replay.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-035](development-rules.md#dev-035) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/storage_evidence.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/storage_inventory.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/storage_route_cases.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/storage_routes.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/storage_trace.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/synthetic_lifecycle.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/synthetic_lifecycle.py.lock　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/testing/tools_cli_coverage.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/type_detection.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-018](development-rules.md#dev-018) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/version_compatibility.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/wiki_scale.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-022](development-rules.md#dev-022) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/testing/writer_journey99.py　[DEV-007](development-rules.md#dev-007) [DEV-008](development-rules.md#dev-008) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-038](development-rules.md#dev-038) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- packages/tools/vendor/git-secrets/LICENSE.txt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/vendor/git-secrets/NOTICE.txt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/vendor/git-secrets/git-secrets　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- packages/tools/verify.py　[DEV-007](development-rules.md#dev-007) [DEV-013](development-rules.md#dev-013) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-029](development-rules.md#dev-029) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- pyproject.toml　[DEV-007](development-rules.md#dev-007) [DEV-009](development-rules.md#dev-009) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-060](development-rules.md#dev-060) [DEV-061](development-rules.md#dev-061)
- rules/api/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/architecture/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/coding/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/database/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/dependencies/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/deployment/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/documentation/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/formal/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/frontend/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/governance/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/infrastructure/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/models/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/observability/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/reference/comparison.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/repository/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/requirements/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/security/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- rules/testing/policy.toml　[DEV-011](development-rules.md#dev-011) [DEV-016](development-rules.md#dev-016)
- tests/__init__.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/__init__.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/input_inventory.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-039](development-rules.md#dev-039)
- tests/architecture/layout/http_replay.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/layout/test_boundaries.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_account_capacity.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_api.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_browser_boot_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_browser_python_trace.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_collection_inputs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_compatibility_tools_guard.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_conflict_schedule.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_dashboard_inputs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_decision_space.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_dependencies.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_design_docs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_development.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_difference.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_distribution.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-054](development-rules.md#dev-054) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_editor_limits.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_encoder_tools_guard.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_entrypoints.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_expanded_unit88.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_failure_tools_guard.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_feature_receipt_contract.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_finite_check.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_form_retry.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_frontend_coverage_report.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_guide_associations_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_guide_pages.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_history_impact.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_history_invariants_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_http_evidence.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_infrastructure.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_input_inventory.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_input_observations.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_item_evidence.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_lean_proofs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_manual_actions.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_manual_catalog.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_markdown_intake.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-055](development-rules.md#dev-055) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_migration_report.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_mutation_runner_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_obligations.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_operation_contract.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_organization_inputs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_portal.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-053](development-rules.md#dev-053) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_portal_shards.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_pyodide_runner_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_python_policy.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_quality_gates.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_reachability.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_reachability_unit.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_review_inputs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_screen_routes99.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_search_inputs.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_spec_coverage.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_sql_meaning.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_sql_mutations.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_static_checks.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_synthetic_tools_guard.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_tutorial.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_ui_controls.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/architecture/test_verification.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/archive_policy96.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/compatibility_tools_runner.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/conflict_orders418.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/distribution_fixtures.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/authenticated.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/browser_trace.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/browser_trace.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/comparison.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/condition_guide_map.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/cover_reader.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/demo_review.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/deployed.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/evidence-links.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/flows/access_stages116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/access_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/activity119.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/admin_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/approval_graph105.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/approval_graph_layers105.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/approval_preview105.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/approval_preview_input115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/articles421.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/flows/attachment_feedback145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/audit114.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/authorization_gap100.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/background_layers116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/board_expired_access108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/board_role_revoked108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/board_stale_actions108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/bulletin115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/catalog_views141.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/collection_limits115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/controls431.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-062](development-rules.md#dev-062)
- tests/e2e/flows/cover_input115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/dashboard_inputs115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/dashboard_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/dictionary_edit115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/document_guard115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/draft_feedback145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/draft_retry99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/editor_external_link166.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/editor_history145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/editor_limits115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/editor_structure145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/form_retry115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/formatted_link196.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/graph_input_bounds115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/group115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/header_search_ime145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/hidden_parent115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/inline_attachment145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/inquiry_race108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/inquiry_reply108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/inquiry_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/intake_retry145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/invitation115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/knowledge_gap100.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/legacy_route_bounds115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/link_input115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/list_return112.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/markdown_bounds115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/metadata_publication115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/navigation116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/notice_tabs109.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/office454.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/operation_edges94.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/operation_evidence94.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/operation_reader94.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/operation_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/org_delete_actions116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/organization_change_retry115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/organization_inputs115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/paged_entry141.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/profile_cancel116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/profile_conflict111.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/profile_input115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/profile_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication_confirm145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication_control110.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication_integrity100.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication_retry115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/publication_return_cancel115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/question_example113.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_anchor145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_external_link160.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_journey99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_panel.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_publication110.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_reauth356.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_structured_quote157.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/reader_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/review_authority115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/review_diff145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/review_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/revocation145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/rule_review.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/same_document145.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/search_input115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/search_retry115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/settings_trace99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/share_task100.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/shared_palette116.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/stage_selection_cancel115.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/suspension111.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/task_board_return108.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/trace99_policy.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/usage126.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/flows/writer_journey99.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/e2e/guide_capture.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/guide_check.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/guide_followups.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/guide_pages.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030) [DEV-050](development-rules.md#dev-050)
- tests/e2e/guide_scene.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030) [DEV-050](development-rules.md#dev-050)
- tests/e2e/legacy_revision100.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/lifecycle.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/markdown-intake.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/model_fixture100.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/model_fixture100_checks.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/native_atomic_fixture100.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/native_batch193.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_borders190.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_chart198.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_clone188.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_clone188_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_conflict_tab187.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_conflict_tab187_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_coverage.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_data196.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_emphasis188.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_emphasis188_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_evidence200.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_evidence_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_export204.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_export_fixture.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_export_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_format192.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_formula194.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_functions195.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_grid189.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_guide_capture.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_guide_gaps100.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_guide_map.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_import203.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_import_fixture.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_import_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_joint100.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_merge191.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_perf205.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_perf_contract.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_perf_fixture.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_perf_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_pivot197.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_review199.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_review_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_rules201.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_rules_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_sheets202.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_sheets_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_tables.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_travel206.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/native_travel_fixture.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/native_travel_runner.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/operation_snapshot94.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/operation_snapshot99.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/portal.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-038](development-rules.md#dev-038) [DEV-039](development-rules.md#dev-039) [DEV-050](development-rules.md#dev-050)
- tests/e2e/privacy_control.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/reader99_snapshot.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/rich_editor.cjs　[DEV-010](development-rules.md#dev-010) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-050](development-rules.md#dev-050)
- tests/e2e/screen_stages.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/screens.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-030](development-rules.md#dev-030)
- tests/e2e/server.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/trace99_invite.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/trace99_snapshot.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/video_server.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-041](development-rules.md#dev-041) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/e2e/writer99_snapshot.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/encoder_tools_runner.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/failure_tools_runner.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/fixtures/encoder113_baseline.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/Decision.lean　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-046](development-rules.md#dev-046)
- tests/formal/access.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/admin.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/approval_graph.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/approval_graph_layers.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/archive96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/cedar/package-lock.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/cedar/package.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/decision-orders.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/decision_race.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/document.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/document_authorization.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/lifecycle96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/native96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/operations96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/parallel96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/proofs/Audit.lean　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-034](development-rules.md#dev-034)
- tests/formal/proofs/Contracts.lean　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-034](development-rules.md#dev-034)
- tests/formal/proofs/Proofs.lean　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-034](development-rules.md#dev-034)
- tests/formal/proofs/SqlSpec.lean　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-034](development-rules.md#dev-034) [DEV-035](development-rules.md#dev-035)
- tests/formal/publication.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-019](development-rules.md#dev-019) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/remaining96.cedar　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/formal/storage_governance.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/storage_records.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/formal/suspension.qnt　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-031](development-rules.md#dev-031) [DEV-033](development-rules.md#dev-033)
- tests/lifecycle_policy96.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/local/http_assertion_isolation.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/local/office_excel.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_functions.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_input.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_journey.cjs　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_pages.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_release.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_reverse.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_review.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_round.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_source.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_validate.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/local/office_word.ps1　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/migration_apps419.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/migration_stops419.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/notice125.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/notice_coherence125.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/obligations.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-032](development-rules.md#dev-032)
- tests/office_argument_variants.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_arguments.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_boundary.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_browser_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_capacity.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_corruption.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_desktop.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_evidence/arguments.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/boundary.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/browser.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/capacity.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/excel.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/formulas.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/journeys.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/release.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/round.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_evidence/word.json　[DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016)
- tests/office_examples.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_excel_checks.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_excel_returns.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_excel_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_feature_checks.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_feature_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_fixtures.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_forms.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_journeys.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_oracle.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_release_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_rendering.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_round_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_trials.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_word_returns.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/office_workbooks.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/operations_policy96.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/paging125.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/remaining_policy96.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/storage_routes97.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/storage_trace97.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/synthetic_tools_runner.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_api.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_approval_graph.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_approval_preview.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_business_decisions.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_capacity.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_conflict_schedules.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-037](development-rules.md#dev-037) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_controls.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_embeddings.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_finite_replay.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_governance.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_http_contracts.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-052](development-rules.md#dev-052) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_migration_resumption.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_model_authorization.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_capacity.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_evidence.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_grid.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_review.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_rules.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_sheets.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_spreadsheet_floor.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_spreadsheets.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_table_editor.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_native_travel_journey.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_analysis.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_capacity.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_charts.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_data.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_document.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_editing.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_evidence.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_form.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_formula.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_japanese.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_media.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_merge.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_outline.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_package.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_pivot.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_print.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_review.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_rules.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_sections.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_sources.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_tables.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_typography.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_versions.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_word_table.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_office_workbook.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_operations.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_publication.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_publication_scope_journey.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_recovery.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spec_paths.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_chart.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_data_table.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_export.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_formula.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_functions.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_import.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_spreadsheet_pivot.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_sql_defects.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_storage.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_tabular_export_contract.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- tests/test_tabular_import_contract.py　[DEV-004](development-rules.md#dev-004) [DEV-008](development-rules.md#dev-008) [DEV-015](development-rules.md#dev-015) [DEV-016](development-rules.md#dev-016) [DEV-017](development-rules.md#dev-017) [DEV-049](development-rules.md#dev-049) [DEV-057](development-rules.md#dev-057) [DEV-061](development-rules.md#dev-061)
- uv.lock　[DEV-009](development-rules.md#dev-009) [DEV-016](development-rules.md#dev-016) [DEV-060](development-rules.md#dev-060)

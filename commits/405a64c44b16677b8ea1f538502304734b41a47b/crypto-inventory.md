# 暗号技術台帳

配備設定とソースから抽出した方式です。PQCでの接続実測・移行完了は別途判定します。

| 用途 | 方式 | 保護対象 | AWS依存 | 移行判断 | 回帰検査 |
| --- | --- | --- | --- | --- | --- |
| DB接続 | TLS / verify-full | DB認証と文書メタデータ | Aurora DSQL | 接続側のCAとサーバー対応を照合 | OPS-005・本番DB移行 |
| packages/agent/src/embeddings.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/activity.py | HMAC-SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/activity.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/browser_session.py | HMAC-SHA-256 | セッションCookieの結合 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | ACCESS-018・本番ログイン |
| packages/backend/src/event_log.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/governance.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/insights.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/messages.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/native_activation.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/native_evidence.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/native_review.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/operations.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/organization_changes.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/spreadsheet.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/verification_cleanup.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/backend/src/wiki.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/frontend/src/web_app/apis/session.py | SHA-256 | PKCE検証子のチャレンジ | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・本番ログイン |
| packages/model/src/office_changes.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| packages/model/src/office_package.py | SHA-256 | 業務識別子・照合値 | アプリ実装 | 方式変更時に旧値・既存セッションとの互換を検証 | G4・既存保存値の互換 |
| 保存時暗号化 / portal | AES256 | 配信・文書・検証データの該当用途 | S3 | 対称暗号と鍵管理の変更を分けて検証 | OPS-040 |
| 保存時暗号化 / revisions | AES256 | 配信・文書・検証データの該当用途 | S3 | 対称暗号と鍵管理の変更を分けて検証 | OPS-040 |
| 保存時暗号化 / verification | AES256 | 配信・文書・検証データの該当用途 | S3 | 対称暗号と鍵管理の変更を分けて検証 | OPS-040 |
| 公開入口の通信 | TLS（AWS既定） / https-only, redirect-to-https | ブラウザーと配信経路 | CloudFront | 鍵交換の採用はクライアントとの交渉に依存。実通信で確認してから判定 | ACCESS-019・G6 |
| 利用者の署名検証 | RS256（Cognito仕様） | アクセストークン | Cognito・API Gateway | 発行側・検証側の対応と鍵ローテーションを再確認 | ACCESS-018・本番ログイン |
| 添付の取得 | 認証済みHTTPS・署名URLなし | 非公開添付 | API Gateway・S3 | 取消後の取得ごとの再認可を維持 | ACCESS-040 |
| 認可コード交換 | PKCE / S256 | 認可コード | Cognito | ブラウザーとCognitoの双方で検証 | G4・本番ログイン |
| 配信元の署名 | sigv4 / always | 公開サイトのS3取得 | CloudFront・S3 | AWSの署名方式に追随 | OPS-040 |

参考資料　[Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html)、[CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html)、[NISTのPQC標準](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/)

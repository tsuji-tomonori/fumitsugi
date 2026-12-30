# API・Lambdaのログ経路

FastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。

通知対象のロググループ：`Operations993AC38D`。配送関数：`ErrorReporterB18E7FA2`。
発行経路：`FailureDelivery21E3CE4A` → `Failures8A3E1A2F`（合成済みの購読元制限、同一配備アカウントの信頼関係と配送権限を照合）。
この配備定義には通知先の購読設定・トピックポリシーを含めません。
この台帳ではSNSの実購読者・受信やCloudWatchの実利用者の権限を確認していません。

対象ロググループの購読条件（CloudFormation）：

```text
{ ($.level = "ERROR") || ($.record.status = "error") || ($.record.status = "timeout") }
```

状態コード5xxの業務ログはERROR、その他はINFOです。通知の識別子から該当時間帯を確認します。個別のAPIパス、本文、資格情報を検索キーとして転記しません。

| Lambdaの論理ID | ハンドラー | ログ形式の明示設定 | 業務イベント | 障害通知の購読対象 |
| --- | --- | --- | --- | --- |
| `ApiHandler5E7490E8` | `packages.backend.src.api.handler` | JSON | `api`、`publication` | 対象 |
| `BrowserSession5D438D5E` | `packages.backend.src.browser_session.handler` | JSON | 業務イベントなし | 対象 |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536` | `index.handler` | 明示なし | 業務イベントなし | 対象外 |
| `DirectoryInvite3E028A08` | `packages.backend.src.directory.provision` | JSON | 業務イベントなし | 対象 |
| `ErrorReporterB18E7FA2` | `packages.backend.src.operations.notify` | 明示なし | 業務イベントなし | 対象外 |
| `IndexHandler384A1098` | `packages.backend.src.worker.consume` | JSON | `index` | 対象 |
| `JapaneseEncoder65A25017` | `handler.handler` | JSON | 業務イベントなし | 対象 |
| `MigrateD5E6BFF0` | `packages.backend.src.worker.migrate` | JSON | 業務イベントなし | 対象 |
| `TestDataCleanup345DE0C7` | `packages.backend.src.verification_cleanup.handler` | 明示なし | 業務イベントなし | 対象外 |
| `TestIdentity748DD340` | `index.handler` | 明示なし | 業務イベントなし | 対象外 |

APIはLambdaまで到達して実装で処理された操作に限ります。配信入口で拒否されたものは含みません。
公開の業務イベントは個々のルートで常に出る意味ではありません。公開に伴う索引キュー送信・回復での例外時にも記録します。

| OpenAPIの操作 | 配備上の受け口 |
| --- | --- |
| `GET /api/access-requests` | `ApiHandler5E7490E8` |
| `POST /api/access-requests/{key}/revocation` | `ApiHandler5E7490E8` |
| `POST /api/access-requests/{key}/votes` | `ApiHandler5E7490E8` |
| `POST /api/access-requests/{key}/withdrawal` | `ApiHandler5E7490E8` |
| `GET /api/activity` | `ApiHandler5E7490E8` |
| `GET /api/activity/{trace}` | `ApiHandler5E7490E8` |
| `POST /api/activity/{trace}/inquiries` | `ApiHandler5E7490E8` |
| `POST /api/answers` | `ApiHandler5E7490E8` |
| `GET /api/approval-policy` | `ApiHandler5E7490E8` |
| `PUT /api/approval-policy` | `ApiHandler5E7490E8` |
| `POST /api/audit-export` | `ApiHandler5E7490E8` |
| `GET /api/audit-records` | `ApiHandler5E7490E8` |
| `POST /api/bulletins` | `ApiHandler5E7490E8` |
| `GET /api/catalog` | `ApiHandler5E7490E8` |
| `GET /api/documents` | `ApiHandler5E7490E8` |
| `POST /api/documents` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/access-requests` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/approval-preview` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/attachments/{name}` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/audit` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/metrics` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/office` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/personal-draft` | `ApiHandler5E7490E8` |
| `PUT /api/documents/{key}/personal-draft` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/publication` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/revisions` | `ApiHandler5E7490E8` |
| `PUT /api/documents/{key}/settings` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/versions` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/versions/{revision}` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/votes` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/withdrawal` | `ApiHandler5E7490E8` |
| `GET /api/groups` | `ApiHandler5E7490E8` |
| `POST /api/groups` | `ApiHandler5E7490E8` |
| `PUT /api/groups/{key}` | `ApiHandler5E7490E8` |
| `GET /api/groups/{key}/members` | `ApiHandler5E7490E8` |
| `GET /api/inquiries` | `ApiHandler5E7490E8` |
| `GET /api/inquiry-threads` | `ApiHandler5E7490E8` |
| `POST /api/inquiry-threads/{key}` | `ApiHandler5E7490E8` |
| `POST /api/invitations` | `ApiHandler5E7490E8` |
| `GET /api/me` | `ApiHandler5E7490E8` |
| `GET /api/messages` | `ApiHandler5E7490E8` |
| `PUT /api/messages/{key}/read` | `ApiHandler5E7490E8` |
| `GET /api/metadata` | `ApiHandler5E7490E8` |
| `PUT /api/metadata/{key}` | `ApiHandler5E7490E8` |
| `GET /api/notices` | `ApiHandler5E7490E8` |
| `POST /api/organization-changes` | `ApiHandler5E7490E8` |
| `POST /api/organization-changes/preview` | `ApiHandler5E7490E8` |
| `GET /api/profile` | `ApiHandler5E7490E8` |
| `PUT /api/profile` | `ApiHandler5E7490E8` |
| `GET /api/reviews/{key}` | `ApiHandler5E7490E8` |
| `GET /api/rules` | `ApiHandler5E7490E8` |
| `POST /api/rules` | `ApiHandler5E7490E8` |
| `POST /api/rules/{key}/approve` | `ApiHandler5E7490E8` |
| `POST /api/rules/{key}/reviews` | `ApiHandler5E7490E8` |
| `POST /api/search` | `ApiHandler5E7490E8` |
| `GET /api/shelf` | `ApiHandler5E7490E8` |
| `PUT /api/shelf/{key}` | `ApiHandler5E7490E8` |
| `GET /api/usage` | `ApiHandler5E7490E8` |

| API Gatewayのルート | Lambdaの論理ID |
| --- | --- |
| `ANY /api/{proxy+}` | `ApiHandler5E7490E8` |
| `DELETE /login/session` | `BrowserSession5D438D5E` |
| `POST /login/session` | `BrowserSession5D438D5E` |

[業務ログの項目と値](log-dictionary.md)

## 実装の出力条件・重要度・対応

型・実装の出力式・Lambdaの通知購読を照合しました。件数はソース上の出力箇所であり、実運用の発生件数ではありません。

| Lambdaの論理ID | 出力箇所 | イベント | 出力条件 | 重要度 | 調査・対応 | 制御のAST SHA256 |
| --- | --- | --- | --- | --- | --- | --- |
| `ApiHandler5E7490E8` | `api.py:82` `handler` | `api` | LambdaのAPI処理自体が例外（`500`） | ERROR | 同じ実行IDのAPI例外を確認 | `78e0d5bbff8cf9e39c3756f7cee43c5613bd9a6360489116ce3982d60d8de134` |
| `ApiHandler5E7490E8` | `api.py:84` `handler` | `api` | 入口認証後のAPI応答を返す（`result['statusCode']`） | 5xxはERROR、その他INFO | 5xxの要求IDから調査 | `78e0d5bbff8cf9e39c3756f7cee43c5613bd9a6360489116ce3982d60d8de134` |
| `ApiHandler5E7490E8` | `api.py:47` `unexpected` | `api` | 想定外のAPI例外（`500`） | ERROR | 要求IDで失敗分類を確認 | `7e471b7754ea12989f7196427a08c36cbb6be3b1cfbaa443cb87c9ad81d62cbe` |
| `ApiHandler5E7490E8` | `operations.py:17`、`operations.py:19` `api_result` | `api` | API応答の共通出力（相関スコープ既存・新設）（`status`） | 5xxはERROR、その他INFO | 同じ実行の重複行を区別 | `2d99843ede35ce31fad2225ce9081770442b359bce67de00555fc82a3db19f85` |
| `ApiHandler5E7490E8` | `outbox.py:28` `dispatch` | `publication` | 確定後のキュー送信例外（`503`） | ERROR | 相関IDから送信待ちと再送を確認 | `5a1ee7faecf91f72892a2111a2d2977f71102cd70470559eb73a9dfef9354db2` |
| `ApiHandler5E7490E8` | `outbox.py:44` `recover` | `publication` | 索引送信待ちの回復中の例外（`503`） | ERROR | 送信待ちと再送の状態を確認 | `14458161709e1d056a214838ce6133a652b10319cd55d2c3251766fe86fb8d3c` |
| `ApiHandler5E7490E8` | `wiki.py:237` `Wiki.publish` | `publication` | 公開処理が新版を選択し索引送信待ちを登録する前（`200`） | INFO | 相関IDと確定済み公開・索引を別途照合 | `687e58664bb8325769cea55fc6b2b21d3a2285b5e59610afef89a6e579351acd` |
| `IndexHandler384A1098` | `worker.py:60` `consume` | `index` | キューの個別レコードを正常に処理（`200`） | INFO | 公開・索引の経緯を相関IDで照合 | `37ba6f86d666df5ee563a3054f309daab2ac3a38bccaa904552b4fdb6fc65062` |
| `IndexHandler384A1098` | `worker.py:57` `consume` | `index` | キューの個別レコードの索引処理例外（`500`） | ERROR | 実行IDと相関IDで対象レコードを調査 | `37ba6f86d666df5ee563a3054f309daab2ac3a38bccaa904552b4fdb6fc65062` |

業務ログの共通出力と相関生成も意味の変わるAST差分をPRで再確認します。
- `event_log.py:emit`: `18220bc4cd8ff9d8fe55f8abd2c2318e8c00e288b7e1c9b46df4f9dcedb40acb`
- `event_log.py:scope`: `b7ee15e1c7f1b11d04b5796d79a155e7054ce2eced2dc7ab6c5ee38f49e34cba`
- `browser_session.py:origin_allowed`: `f120595cacbce0e1711333490b360dba58222651cf6a2715f83445e29361c4b6`
Lambdaに配布する自社実装の直接ログ出力は禁止し、型付きEventの実装だけを許します。ツール・テスト・ブラウザーとAWS／依存ライブラリーの実行ログ自体はこの静的検査の対象外です。

### 障害通知の調査

購読対象LambdaのAWS実行ログでERROR・error・timeoutも通知対象です。業務ログのないLambdaには業務イベントを仮定しません。
同一実行（索引は実行IDと相関IDの組）を購読配信内でまとめ、重複行を除く件数と確認できた最初・最後の時刻の前後5分を示します。
同じログ行IDの実行・相関・障害分類が対立する場合は除外し、時刻だけ対立する場合はその行の時刻を採用しません。
ログ内とAWSの外側に正しい形式の実行IDがあり、両者が対立する場合は通知に含めません。
API・公開で実行IDと相関IDが異なる業務ログは、不正な相関として先着・後着の順序に関係なく通知から除外します。
別配信の同じ実行は既配送の識別子で重複防止します。通知済みの内容を再送で書き換えません。
絞り込みは実際に記録された要求ID・相関IDに限定します。未記録の識別子を配送重複防止用のハッシュで補いません。
AWS実行ログだけの障害は業務相関ID未記録、実行IDなしの業務ログは要求ID未記録です。確認できるID・時刻だけを示します。
通知のリンク先の原文はCloudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。
Lambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。

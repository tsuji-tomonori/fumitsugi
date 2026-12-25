# API・Lambdaのログ経路

FastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。

通知対象のロググループ：`Operations993AC38D`。配送関数：`ErrorReporterB18E7FA2`。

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
| `GET /api/documents/{key}/personal-draft` | `ApiHandler5E7490E8` |
| `PUT /api/documents/{key}/personal-draft` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/publication` | `ApiHandler5E7490E8` |
| `POST /api/documents/{key}/revisions` | `ApiHandler5E7490E8` |
| `PUT /api/documents/{key}/settings` | `ApiHandler5E7490E8` |
| `GET /api/documents/{key}/versions` | `ApiHandler5E7490E8` |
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

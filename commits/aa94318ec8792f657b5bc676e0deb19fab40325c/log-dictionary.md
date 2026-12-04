# 業務ログ

| 項目 | 和名 | 内容 |
| --- | --- | --- |
| `operation` | 処理 | API処理・公開・索引の種別（api・publication・index） |
| `trace` | 要求相関ID | 要求から公開と索引まで引き継ぐランダム識別子 |
| `requestId` | 実行ID | このLambdaのAWSリクエストID |
| `session` | 認証セッション | 同一利用者の同一認証系列だけを結び付けるハッシュ |
| `status` | 結果 | APIまたは処理結果に対応するHTTPステータス |

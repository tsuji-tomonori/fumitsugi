# QA-029：管理者ではないプロジェクトリーダーが、別タブですでに承認した版を承認しようとすると、最新の状態に更新される。

![QA-029：管理者ではないプロジェクトリーダーが、別タブですでに承認した版を承認しようとすると、最新の状態に更新される。](../screenshots/94-leader-conflict.png)

#### 関連するHTTP検査（別の合成データ）

- [設定・組織・文書・承認の競合理由を操作ごとに応答と照合し、対象や監査を変えない。：`test_concurrent_update_contract`](tests-test_http_contracts-py--test_concurrent_update_contract-5601aedcfb.md)

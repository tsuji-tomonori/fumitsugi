# 文継（Fumitsugi）

社内文書の公開・承認・根拠確認を行うポータル。開発環境は `task setup`、検証は `task verify`。OpenAPI・完成の定義・受入条件はCIの成果物に生成する。

AWSへの初回反映にはCDK bootstrap済みのリージョンを使用する。[OIDCロール](deploy/aws/github-actions-oidc.yml) の出力をGitHub Environment `main` の `AWS_DEPLOY_ROLE_ARN` に、対象リージョンを `AWS_REGION` に設定し、Deploy to AWSを実行する。利用者はCognitoに招待し、監査担当者は `auditors` グループに追加する。

# 文継（Fumitsugi）

社内文書の公開・承認・根拠確認を行うポータル。開発環境は `task setup`、検証は `task verify`。設計資料と受入条件別の証跡は[検証履歴](https://github.com/tsuji-tomonori/fumitsugi/tree/evidence)から参照する。

AWSへの初回反映にはCDK bootstrap済みのリージョンを使用する。[OIDCロール](deploy/aws/github-actions-oidc.yml) の出力をGitHub Environment `main` の `AWS_DEPLOY_ROLE_ARN` に、対象リージョンを `AWS_REGION` に設定し、Deploy to AWSを実行する。利用者はCognitoに招待し、監査担当者は `auditors` グループに追加する。

# 文継（Fumitsugi）

社内文書の公開・承認・根拠確認を行うポータル。

Git・Task・uvを用意して `task setup` を実行する。`task serve` で合成環境を起動し、`task verify` で検証する。個別テストと配備の手順は `task docs` が生成する `build/evidence/developer-guide.md` と[検証履歴](https://github.com/tsuji-tomonori/fumitsugi/tree/evidence)にある。

初回はCDK bootstrap済みのリージョンを使い、[OIDCロール](deploy/aws/github-actions-oidc.yml)の出力と対象リージョンをGitHub Environment `main` の `AWS_DEPLOY_ROLE_ARN` と `AWS_REGION` に設定する。[配備](.github/workflows/deploy.yml)後に利用者をCognitoへ招待し、監査担当者は `auditors` グループに追加する。

# 閲覧申請の実通信と認可担当、確定世代、再申請履歴、理由、監査索引を照合して欠測・誤更新・古い承認を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_access_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L858 query_shape("") == "" → '' == ''
L859 query_shape("catalog=true") == "catalog=true" → 'catalog=true' == 'catalog=true'
期待した例外 ValueError → 閲覧申請の操作区間に未登録の照会条件があります。
L896 "QA-124" in "\n".join(report_rows(events, checks)) → 'QA-124' in '\n## 閲覧申請の作成・承認・失効・再申請・取下げ（QA-124）\n\n同一文書と申請者を用い、閲覧者・承認担当・提供者の実操作による通信全件とSQLを比較する。再申請の旧申請履歴、差戻し理由、監査索引、競合防止用行、本文不変を合...T /api/access-requests/{key}/votes 409  ×1|7|取下げ|404|不変|\n古い画面の承認は409、再取得で取下げ済みを表示し確定行と原本を変更しない。実AWS接続・本番DBへの書込みは行わない。'
期待した例外 ValueError → 閲覧申請の全通信が不一致です。access-stale-vote
期待した例外 ValueError → 閲覧申請の全通信が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の画面起点が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の実SQLが不一致です。access-reject
期待した例外 ValueError → 閲覧申請の実SQLが不一致です。access-stale-vote
期待した例外 ValueError → 閲覧申請の実SQLが不一致です。access-reapply-rejected
期待した例外 ValueError → 閲覧申請の実SQLが不一致です。access-approve
期待した例外 ValueError → 閲覧申請の再読込に更新が混在しています。
期待した例外 ValueError → 閲覧申請の確定行・状態・担当が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の確定行・状態・担当が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の確定行・状態・担当が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の確定行・状態・担当が不一致です。access-apply
期待した例外 ValueError → 閲覧申請の確定行・状態・担当が不一致です。access-apply
```

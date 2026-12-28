# 管理・公開・通知の実通信と確定物理行、原本、外部境界を照合し、欠測・余分な更新・取消後の送信を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_admin_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L599 query_shape("document=" + "a" * 32 + "&page=1&limit=20") == "document=<document>&page=1&limit=20" → 'document=<do...ge=1&limit=20' == 'document=<do...ge=1&limit=20'
L600 (
        query_shape(urlencode(dict(document="a" * 32, as_of="2026-12-25T00:00:00+00:00", snapshot="b" * 64)))
        == "document=<document>&as_of=<time>&snapshot=<snapshot>"
    ) → 'document=<do...ot=<snapshot>' == 'document=<do...ot=<snapshot>'
L604 query_shape("workspace=true") == "workspace=true" → 'workspace=true' == 'workspace=true'
L605 query_shape("catalog=true") == "catalog=true" → 'catalog=true' == 'catalog=true'
期待した例外 ValueError → 管理操作の照会条件が未登録です。
期待した例外 ValueError → 管理操作の照会条件が未登録です。
L635 "招待は合成Lambda応答境界だけを置換" in output → '招待は合成Lambda応答境界だけを置換' in '\n## 管理・公開・通知の追加操作区間（QA-112）\n\n| 操作区間 | 画面 | 全通信（件数） | 確定行の差分 | 本文オブジェクト |\n|---|---|---|---|---|\n|公開履歴の読込|workspac...read 200  ×1|C read-receipt|不変|\n\n招待は合成Lambda応答境界だけを置換し、実HTTP、認可、登録済みとの競合、SQLiteのprofile行は実測する。実Cognito作成・メール送信は行わない。'
L636 "古い組織設定の保存拒否" in output → '古い組織設定の保存拒否' in '\n## 管理・公開・通知の追加操作区間（QA-112）\n\n| 操作区間 | 画面 | 全通信（件数） | 確定行の差分 | 本文オブジェクト |\n|---|---|---|---|---|\n|公開履歴の読込|workspac...read 200  ×1|C read-receipt|不変|\n\n招待は合成Lambda応答境界だけを置換し、実HTTP、認可、登録済みとの競合、SQLiteのprofile行は実測する。実Cognito作成・メール送信は行わない。'
期待した例外 ValueError → 操作区間の通信が不一致です。notice-read
期待した例外 ValueError → 操作区間の通信が不一致です。versions-view
期待した例外 ValueError → 業務更新先が不一致です。bulletin-preview
期待した例外 ValueError → 必要なSQL更新が不足しています。invitation
期待した例外 ValueError → 必要なSQL更新が不足しています。versions-view
期待した例外 ValueError → 必要なSQL更新が不足しています。archive-view
期待した例外 ValueError → 業務更新先が不一致です。archive-view
期待した例外 ValueError → 必要なSQL更新が不足しています。audit-search
期待した例外 ValueError → 業務更新先が不一致です。group-settings
期待した例外 ValueError → 別画面に付け替えられています。versions-view
期待した例外 ValueError → 操作区間の通信が不一致です。publication-cancel
期待した例外 ValueError → 管理画面の保存先検査が未完了です。
期待した例外 ValueError → 管理画面の保存先検査が未完了です。
期待した例外 ValueError → 外部招待境界の呼出し回数が異なります。
期待した例外 ValueError → 確定行の差分が不一致です。invitation
期待した例外 ValueError → 確定行の差分が不一致です。invitation
```

# 組織・全体設定の名簿範囲、設定世代と業務確定行、削除確認を実通信と照合し、欠測・誤更新を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_settings_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1048 query_shape("offset=0&limit=21") == "offset=0&limit=21" → 'offset=0&limit=21' == 'offset=0&limit=21'
L1049 query_shape("offset=20&limit=21") == "offset=20&limit=21" → 'offset=20&limit=21' == 'offset=20&limit=21'
期待した例外 ValueError → 組織・設定の照会条件が未登録です。
L1073 "QA-131" in "\n".join(report_rows(events, checks)) → 'QA-131' in '\n## 本人プロフィール・名簿・全体設定・組織削除の操作区間（QA-131）\n\n合成利用者で本人プロフィールの保存・競合・連絡先確認、合成管理者で名簿の頁、メタデータの世代競合、全体の承認経路、削除影響の確認・取消・確定、旧確認...POST /api/organization-changes 403  ×1|不変|\n連絡先は検証済み合成境界で取得しDBには保存しない。本番・実AWSには接続しない。削除は専用の参照なし合成組織のみ。全体承認経路は試験後に復元する。'
L1092 observed == ["1", "0", "1"] → ['1', '0', '1'] == ['1', '0', '1']
L1102 len(other_checks) == 11 and len(checks) == 18 → (11 == 11 and 18 == 18)
期待した例外 ValueError → 設定の操作区間が欠落または重複しています。 欠落: ['profile-open-first', 'profile-open-second', 'profile-update', 'profile-stale', 'profile-reopen', 'profile-contact-cancel', 'profile-contact']、余剰: []
期待した例外 ValueError → 設定の操作区間が欠落または重複しています。 欠落: []、余剰: ['profile-open-first']
期待した例外 ValueError → 画面通信記録の形式が不正です。
期待した例外 ValueError → 画面通信記録の形式が不正です。
期待した例外 ValueError → 設定の操作区間が欠落または重複しています。 欠落: ['profile-open-first', 'profile-open-second', 'profile-update', 'profile-stale', 'profile-reopen', 'profile-contact-cancel', 'profile-contact']、余剰: []
期待した例外 ValueError → 設定の全通信が不一致です。org-denied-confirm
期待した例外 ValueError → 設定の全通信が不一致です。profile-open-first
期待した例外 ValueError → 設定の全通信が不一致です。roster-first
期待した例外 ValueError → 設定の実SQL更新が不一致です。field-stale
期待した例外 ValueError → 設定の実SQL更新が不一致です。org-preview
期待した例外 ValueError → 設定の実SQL更新が不一致です。org-confirm
期待した例外 ValueError → 設定の実SQL更新が不一致です。org-stale-confirm
期待した例外 ValueError → 設定の実SQL更新が不一致です。org-stale-confirm
期待した例外 ValueError → 設定の個別要求のSQL読取りが不足です。org-stale-confirm
期待した例外 ValueError → 設定の実SQL更新が不一致です。org-denied-confirm
期待した例外 ValueError → 設定の全通信が不一致です。org-denied-confirm
期待した例外 ValueError → 設定の実SQL読取りが不足です。roster-next
期待した例外 ValueError → 設定の画面起点が不一致です。profile-open-first
期待した例外 ValueError → 自動再読込に更新が混在しています。
期待した例外 ValueError → 設定の確定行・読み戻しが不一致です。org-cancel
期待した例外 ValueError → 設定の確定行・読み戻しが不一致です。org-cancel
期待した例外 ValueError → 設定の確定行・読み戻しが不一致です。org-cancel
期待した例外 ValueError → 設定の確定行・読み戻しが不一致です。org-stale-confirm
期待した例外 ValueError → 設定の確定行・読み戻しが不一致です。org-denied-confirm
```

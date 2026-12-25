# 個人下書き復元・属性付き申請・差戻し・取下げ・受付・最終承認の実通信と新版・確定行を照合する。

検査項目 `tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L430 query_shape(query) == query → '' == ''
L430 query_shape(query) == query → 'catalog=true' == 'catalog=true'
L430 query_shape(query) == query → 'workspace=true' == 'workspace=true'
期待した例外 ValueError → 執筆者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 執筆者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 執筆者の操作区間に未登録の照会条件があります。
L451 "最終承認と新版切替" in "\n".join(report_rows(events, checks)) → '最終承認と新版切替' in '\n## 執筆者・審査担当者の追加操作区間（QA-129）\n\n合成ブラウザーで個人下書き復元・属性付き申請・差戻し・取下げ・受付と再公開・最終承認を実行。全通信、確定原本・対象版・監査索引・閲覧承認を独立照合する。旧公開版は最終承...ments/{key}/votes → 200×1|C audit、C audit、C audit-trace、C audit-trace、C outbox、U doc、U group、U group、U policy、U rev|0|'
L452 "旧版の公開履歴を選択復元するUI/APIは未実装" in "\n".join(report_rows(events, checks)) → '旧版の公開履歴を選択復元するUI/APIは未実装' in '\n## 執筆者・審査担当者の追加操作区間（QA-129）\n\n合成ブラウザーで個人下書き復元・属性付き申請・差戻し・取下げ・受付と再公開・最終承認を実行。全通信、確定原本・対象版・監査索引・閲覧承認を独立照合する。旧公開版は最終承...ments/{key}/votes → 200×1|C audit、C audit、C audit-trace、C audit-trace、C outbox、U doc、U group、U group、U policy、U rev|0|'
期待した例外 ValueError → 執筆者の操作区間に欠測・余分な通信があります。writer-publication-approve
期待した例外 ValueError → 執筆者の操作区間に欠測・余分な通信があります。writer-metadata-submit
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-metadata-submit
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-metadata-submit
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-publication-reject
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-withdraw-stale
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-republish
期待した例外 ValueError → 執筆者の画面・読取り・更新範囲が不一致です。writer-publication-approve
期待した例外 ValueError → 執筆者の確定行・公開版・原本の照合が不一致です。writer-personal-restore
期待した例外 ValueError → 執筆者の確定行・公開版・原本の照合が不一致です。writer-publication-approve
期待した例外 ValueError → 執筆者の確定行・公開版・原本の照合が不一致です。writer-intake-reopen
期待した例外 ValueError → 執筆者の確定行・公開版・原本の照合が不一致です。writer-publication-reject
```

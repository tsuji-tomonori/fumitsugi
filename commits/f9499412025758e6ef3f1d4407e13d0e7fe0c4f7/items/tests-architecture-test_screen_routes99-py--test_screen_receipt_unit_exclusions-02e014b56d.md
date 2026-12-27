# 画面操作の独立受領検査が区間の欠落・重複、別画面の照会条件と認可正本の欠損を成功扱いしない。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 閲覧申請の操作区間が欠落または重複しています。
期待した例外 ValueError → 管理画面の操作区間の欠落または重複です。
期待した例外 ValueError → 読者の操作区間が欠落または重複しています。
期待した例外 ValueError → 設定の操作区間が欠落または重複しています。 欠落: ['profile-open-first', 'profile-open-second', 'profile-update', 'profile-stale', 'profile-reopen', 'profile-contact-cancel', 'profile-contact', 'roster-first', 'roster-next',
期待した例外 ValueError → 執筆者の操作区間が欠落または重複しています。
期待した例外 ValueError → 管理操作の照会条件が未登録です。
期待した例外 ValueError → 管理操作の照会条件が未登録です。
期待した例外 ValueError → 管理操作の照会条件が未登録です。
L671 reader_journey99.query_shape("number=1") == "number=1" → 'number=1' == 'number=1'
L672 reader_journey99.query_shape("kind=お気に入り") == "kind=お気に入り" → 'kind=\u304a\...b\u5165\u308a' == 'kind=\u304a\...b\u5165\u308a'
期待した例外 ValueError → 権限条件が未登録です。
```

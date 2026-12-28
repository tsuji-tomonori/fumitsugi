# 別々の床、早すぎる活性化、床の削除・置換・旧版pin、片機能ONの切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → 共同床登録は両機能OFF・切戻しなしで先に配備してください。
期待した例外 ValueError → 同一API版・両形式対応OFFのG6証跡が必要です。
期待した例外 ValueError → 同一API版・両形式対応OFFのG6証跡が必要です。
期待した例外 ValueError → 互換性床の関数版・本番実行番号を確認してください。
期待した例外 ValueError → 互換性床の関数版・本番実行番号を確認してください。
期待した例外 ValueError → 互換性床の関数版・本番実行番号を確認してください。
期待した例外 ValueError → 保存済みの共同床は解除・置換できません。
期待した例外 ValueError → 保存済みの共同床は解除・置換できません。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → 共同床登録後の同一版G6成功を確認できません。
期待した例外 ValueError → 公開中のAPIが共同床を下回るか配備SHAが異なります。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 配備後のAPI版が共同床・指定版と一致しません。
期待した例外 ValueError → 配備後のAPI版が共同床・指定版と一致しません。
期待した例外 ValueError → 配備後の活性状態が一致しません。
```

# 検索・本文・質問引用・個人棚の全通信と版・確定行を照合し、古い引用の取得や別対象の更新を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L734 query_shape("references=" + "a" * 32) == "references=<document>" → 'references=<document>' == 'references=<document>'
L735 query_shape("revision=" + "b" * 32) == "revision=<revision>" → 'revision=<revision>' == 'revision=<revision>'
L736 query_shape("source=%E6%A4%9C%E7%B4%A2") == "source=検索" → 'source=\u691c\u7d22' == 'source=\u691c\u7d22'
L737 query_shape("number=1&metadata=&space=" + "a" * 32) == "number=1&metadata=&space=<group>" → 'number=1&met...space=<group>' == 'number=1&met...space=<group>'
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
期待した例外 ValueError → 読者の操作区間に未登録の照会条件があります。
L779 "最終承認後に旧引用を拒否" in output → '最終承認後に旧引用を拒否' in '\n## 読者の検索・本文・引用・個人棚（QA-125）\n\n同じ合成文書を承認待ちから最終承認後まで操作し、HTTP全通信区間、同一版・節・本文、SQLiteの物理版・監査索引、棚の本人・対象IDと確定行を照合。原本オブジェクトは...本人の閲覧可能版を引用|POST /api/answers → 200×1|C audit、C audit-trace|\n|質問画面の横断質問：所属喪失後の同じ質問は根拠不足|POST /api/answers → 200×1|なし|'
L780 "質問画面の横断質問：所属喪失後の同じ質問は根拠不足" in output → '質問画面の横断質問：所属喪失後の同じ質問は根拠不足' in '\n## 読者の検索・本文・引用・個人棚（QA-125）\n\n同じ合成文書を承認待ちから最終承認後まで操作し、HTTP全通信区間、同一版・節・本文、SQLiteの物理版・監査索引、棚の本人・対象IDと確定行を照合。原本オブジェクトは...本人の閲覧可能版を引用|POST /api/answers → 200×1|C audit、C audit-trace|\n|質問画面の横断質問：所属喪失後の同じ質問は根拠不足|POST /api/answers → 200×1|なし|'
期待した例外 ValueError → 読者の操作区間に欠測・余分な通信があります。global-question-revoked
期待した例外 ValueError → 読者の操作区間に欠測・余分な通信があります。reader-search
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-search
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-search
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-cite-old
期待した例外 ValueError → 読者の操作区間に欠測・余分な通信があります。reader-cite-stale
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-open-space
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-open-space
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-question-new
期待した例外 ValueError → 読者の操作区間に欠測・余分な通信があります。reader-question-old
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-question-new
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。reader-favorite-remove
期待した例外 ValueError → 横断質問の本人・閲覧範囲・対象版の照合が不一致です。
期待した例外 ValueError → 横断質問の本人・閲覧範囲・対象版の照合が不一致です。
期待した例外 ValueError → 横断質問の本人・閲覧範囲・対象版の照合が不一致です。
期待した例外 ValueError → 横断質問の許可時と喪失後の対象を取り違えています。
期待した例外 ValueError → 横断質問の本人・閲覧範囲・対象版の照合が不一致です。
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。global-question-revoked
期待した例外 ValueError → 読者の画面・読取り・更新範囲が不一致です。global-question-revoked
期待した例外 ValueError → 読者の確定行・原本・版の検査が不足または不一致です。
期待した例外 ValueError → 読者の確定行・原本・版の検査が不足または不一致です。
期待した例外 ValueError → 読者の確定行・原本・版の検査が不足または不一致です。
期待した例外 ValueError → 読者の確定行・原本・版の検査が不足または不一致です。
```

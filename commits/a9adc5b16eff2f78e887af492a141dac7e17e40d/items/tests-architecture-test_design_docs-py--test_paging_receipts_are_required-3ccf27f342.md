# ページ取得の旧新比較と作業版・利用状況の同版証跡を必須化し、原標本・p95・計測漏れ・退行を拒否する。

検査項目 `tests/architecture/test_design_docs.py::test_paging_receipts_are_required`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L581 marker in text and "原標本" in text and "実DSQLは未実行" in text → ('reader-notices-middle' in '#### 文書・通知・名簿・検索の旧新SQL比較（QA-138）\n805文書・807名簿、実FastAPIと合成SQLiteの各11回。旧候補取得と同じ応答を照合し、失効も再確認。実DSQLは未実行。\n|操作|比較|SELECT数....0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0]`\n- `roster-middle/after`: `[1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0]`' and '原標本' in '#### 文書・通知・名簿・検索の旧新SQL比較（QA-138）\n805文書・807名簿、実FastAPIと合成SQLiteの各11回。旧候補取得と同じ応答を照合し、失効も再確認。実DSQLは未実行。\n|操作|比較|SELECT数
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
L581 marker in text and "原標本" in text and "実DSQLは未実行" in text → ('workspace/3' in '#### 執筆・審査と利用状況のページ計測（QA-165）\n205文書・許可候補43文書、各11回の合成SQLite実HTTP。執筆・審査は承認優先順と総件数のため許可候補すべての版を取得する。利用状況はプロジェクト別集約と頁キーを...`: `[1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0]`\n- `metrics/3`: `[1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0]`' and '原標本' in '#### 執筆・審査と利用状況のページ計測（QA-165）\n205文書・許可候補43文書、各11回の合成SQLite実HTTP。執筆・審査は承認優先順と総件数のため許可候補すべての版を取得する。利用状況はプロジェクト別集約と頁キーを...`: `[1.
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → 文書・通知・名簿の旧新比較計測が欠落しています。
期待した例外 ValueError → 執筆・審査と利用状況の先頭・中間・末尾の計測が欠落しています。
期待した例外 ValueError → 文書・通知・名簿の旧新比較が退行しています。
期待した例外 ValueError → 執筆・審査と利用状況のページ取得が退行しています。
期待した例外 ValueError → ページ計測の実行計画が欠落または不正です。
期待した例外 ValueError → 候補絞込みの索引実行計画が不正です。
期待した例外 ValueError → 候補絞込みの索引実行計画が不正です。
期待した例外 ValueError → ページ計測の読取行・論理bytesが不正です。
期待した例外 ValueError → ページ計測のSQL発行数・応答量が不正です。
期待した例外 ValueError → ページ計測のSQL発行数・応答量が不正です。
期待した例外 ValueError → ページ計測の観測項目が欠落しています。
期待した例外 ValueError → 旧新のページ比較が欠落しています。
期待した例外 ValueError → 執筆・審査と利用状況のページ計測が欠落しています。
期待した例外 ValueError → ページ計測の物理世代照合が不正です。
期待した例外 ValueError → 旧一覧の比較母集団が不正です。
```

# 移行担当者は未補填だけを更新し、全停止位置で補填と版が同時に確定するか旧形式に戻ることを確認できる。

検査項目 `tests/test_migration_resumption.py::test_format_resumption`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-schema'] == ['before-schema']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...after-schema'] == ['before-sche...after-schema']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...ore-backfill'] == ['before-sche...ore-backfill']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...ter-backfill'] == ['before-sche...ter-backfill']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...before-floor'] == ['before-sche...before-floor']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...'after-floor'] == ['before-sche...'after-floor']
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...r-floor', ...] == ['before-sche...r-floor', ...]
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'ROLLBACK' == 'ROLLBACK'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
期待した例外 Stop → 
L109 interrupted == (complete if point == "after-commit" else before) → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L110 seen == list(lab.POINTS[: lab.POINTS.index(point) + 1]) → ['before-sche...r-floor', ...] == ['before-sche...r-floor', ...]
L111 sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK") → 'COMMIT' == 'COMMIT'
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L116 experiment.snapshot(path) == complete → (1, [('access... 1, None, 0)]) == (1, [('access... 1, None, 0)])
L117 retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L118 retry[3].startswith("UPDATE entries SET version=version+1") → True
L119 retry[4:] == ["PRAGMA user_version=1", "COMMIT"] → ['PRAGMA user...=1', 'COMMIT'] == ['PRAGMA user...=1', 'COMMIT']
L125 initial == before and experiment.snapshot(path) == complete → ((0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L133 len(proofs) == 8 → 8 == 8
```

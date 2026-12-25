# 失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_retry_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1224 len(producers(jobs, 1)) == 3 → 3 == 3
L1226 producers(jobs, 2)["scale"]["attempt"] == "1" → '1' == '1'
L1245 archived(archive, "distribution", item) == 2 → 2 == 2
L1250 select([job], [previous, item], "distribution", "v", "1") == 2 → 2 == 2
```

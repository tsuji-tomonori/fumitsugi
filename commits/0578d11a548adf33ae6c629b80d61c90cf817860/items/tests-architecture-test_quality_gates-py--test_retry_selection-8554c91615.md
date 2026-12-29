# 失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_retry_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1860 len(producers(jobs, 1)) == 3 → 3 == 3
L1862 producers(jobs, 2)["scale"]["attempt"] == "1" → '1' == '1'
期待した例外 ValueError → 生成元の失敗または別試行: distribution
期待した例外 ValueError → 成果物のハッシュ不正: distribution
期待した例外 ValueError → 生成元が重複しています。
期待した例外 ValueError → 生成元の失敗または別試行: distribution
L1881 archived(archive, "distribution", item) == 2 → 2 == 2
期待した例外 ValueError → 集約した配布物と一致しません。
期待した例外 ValueError → 集約した配布物と一致しません。
期待した例外 ValueError → 集約した配布物と一致しません。
L1886 select([job], [previous, item], "distribution", "v", "1") == 2 → 2 == 2
期待した例外 ValueError → 成果物が欠落、重複または失効しています。
期待した例外 ValueError → 成果物が欠落、重複または失効しています。
期待した例外 ValueError → 成果物が欠落、重複または失効しています。
期待した例外 ValueError → 生成ジョブを特定できません。
期待した例外 ValueError → 成果物の実行元が一致しません。
期待した例外 ValueError → 成果物の実行元が一致しません。
```

# 最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u306e\u5206\u5c90\u8a73\u7d30\u91cd\u8907]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → unit-coverage.json: 計測明細の欠落または重複: packages/backend/src/operations.py executed_branches
```

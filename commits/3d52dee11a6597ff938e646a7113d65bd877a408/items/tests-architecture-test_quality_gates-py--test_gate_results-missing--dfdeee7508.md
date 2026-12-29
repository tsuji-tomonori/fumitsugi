# レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。

検査項目 `tests/architecture/test_quality_gates.py::test_gate_results[missing]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G5']
```

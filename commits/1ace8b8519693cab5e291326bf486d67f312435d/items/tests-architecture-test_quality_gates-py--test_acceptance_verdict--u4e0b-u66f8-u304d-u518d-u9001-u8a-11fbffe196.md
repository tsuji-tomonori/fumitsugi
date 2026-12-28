# 最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u4e0b\u66f8\u304d\u518d\u9001\u8a3c\u8de1\u5358\u4f53\u6b20\u6e2c]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → unit-coverage.json: 網羅率ファイル欠落: ['packages/tools/testing/draft_retry99.py']
```

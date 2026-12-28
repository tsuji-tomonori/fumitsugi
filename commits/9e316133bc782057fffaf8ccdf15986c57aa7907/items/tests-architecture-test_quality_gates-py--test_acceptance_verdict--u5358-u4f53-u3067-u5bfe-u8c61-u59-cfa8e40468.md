# 最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u3067\u5bfe\u8c61\u5916\u88dc\u586b]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → unit-coverage.json: 網羅率の対象外ファイル: ['packages/backend/src/unregistered_runtime_fixture.py']
```

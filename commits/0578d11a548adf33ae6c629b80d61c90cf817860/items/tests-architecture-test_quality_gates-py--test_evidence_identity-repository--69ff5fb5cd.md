# 異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。

検査項目 `tests/architecture/test_quality_gates.py::test_evidence_identity[repository]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 版・実行元・内容の不一致: scale
```

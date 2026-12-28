# 掲載版の手編集・欠落・余剰を、空の出力先から再生成した版との差分で特定する。

検査項目 `tests/architecture/test_quality_gates.py::test_reproducible_outputs[\u624b\u7de8\u96c6]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 生成物の差分: ['design.md']
```

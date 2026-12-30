# 各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。

検査項目 `tests/architecture/test_dependencies.py::test_package_dependencies[database]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L266 not errors → not []
```

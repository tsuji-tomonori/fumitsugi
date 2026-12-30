# 配布物の不足・旧資材・内容差と準備済み依存の改変をオフラインで検出する。

検査項目 `tests/architecture/test_distribution.py::test_offline_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 配布物の差異: ['index.html']
期待した例外 ValueError → 配布物の差異: ['extra']
期待した例外 ValueError → 配布物の差異: ['index.html']
期待した例外 ValueError → 配布物のハッシュが一致しません。pyscript
L1891 set(clean) == {"index.html"} → {'index.html'} == {'index.html'}
```

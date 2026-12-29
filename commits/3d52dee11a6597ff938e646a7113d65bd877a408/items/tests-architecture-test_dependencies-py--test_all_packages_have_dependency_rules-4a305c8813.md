# 新しいパッケージを加えるときは依存できる相手を明示する。

検査項目 `tests/architecture/test_dependencies.py::test_all_packages_have_dependency_rules`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L219 {p.name for p in PACKAGES.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))} == set(
        DEPENDENCIES
    ) → {'agent', 'ba... 'model', ...} == {'agent', 'ba... 'model', ...}
```

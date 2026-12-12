# 配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。

検査項目 `tests/architecture/test_dependencies.py::test_source_safety`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L124 inspect_sources() == [] → [] == []
L133 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L133 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L133 list(violations(bad, "example.py")) → [(1, '動的コード')]
L133 list(violations(bad, "example.py")) → [(1, 'HTML直接操作')]
L133 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L133 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L135 list(violations(valid, "example.py")) == [] → [] == []
L135 list(violations(valid, "example.py")) == [] → [] == []
L138 len(parser.errors) == 2 → 2 == 2
```

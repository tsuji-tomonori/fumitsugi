# 配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。

検査項目 `tests/architecture/test_dependencies.py::test_source_safety`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L138 inspect_sources() == [] → [] == []
L147 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L147 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L147 list(violations(bad, "example.py")) → [(1, '動的コード')]
L147 list(violations(bad, "example.py")) → [(1, 'HTML直接操作')]
L147 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L147 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L149 list(violations(valid, "example.py")) == [] → [] == []
L149 list(violations(valid, "example.py")) == [] → [] == []
L152 len(parser.errors) == 2 → 2 == 2
```

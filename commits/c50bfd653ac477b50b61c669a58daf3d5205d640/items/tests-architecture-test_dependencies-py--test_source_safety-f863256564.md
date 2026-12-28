# 配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。

検査項目 `tests/architecture/test_dependencies.py::test_source_safety`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L297 inspect_sources() == [] → [] == []
L306 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L306 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L306 list(violations(bad, "example.py")) → [(1, '動的コード')]
L306 list(violations(bad, "example.py")) → [(1, 'HTML直接操作')]
L306 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L306 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L308 list(violations(valid, "example.py")) == [] → [] == []
L308 list(violations(valid, "example.py")) == [] → [] == []
L314 not list(violations(batch, path)) → not []
L321 list(violations(unsafe, path)) → [(3, 'SQLの組み立て')]
L321 list(violations(unsafe, path)) → [(3, 'SQLの組み立て')]
L321 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L321 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L329 not list(violations(audit_batch, path)) → not []
L337 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L337 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L337 list(violations(unsafe, path)) → [(5, 'SQLの組み立て')]
L337 list(violations(unsafe, path)) → [(5, 'SQLの組み立て')]
L337 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L340 len(parser.errors) == 2 → 2 == 2
```

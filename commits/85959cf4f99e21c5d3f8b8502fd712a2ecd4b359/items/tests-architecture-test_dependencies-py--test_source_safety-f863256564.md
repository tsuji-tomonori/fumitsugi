# 配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。

検査項目 `tests/architecture/test_dependencies.py::test_source_safety`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L292 inspect_sources() == [] → [] == []
L301 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L301 list(violations(bad, "example.py")) → [(1, 'SQLの組み立て')]
L301 list(violations(bad, "example.py")) → [(1, '動的コード')]
L301 list(violations(bad, "example.py")) → [(1, 'HTML直接操作')]
L301 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L301 list(violations(bad, "example.py")) → [(1, 'テスト依存')]
L303 list(violations(valid, "example.py")) == [] → [] == []
L303 list(violations(valid, "example.py")) == [] → [] == []
L309 not list(violations(batch, path)) → not []
L316 list(violations(unsafe, path)) → [(3, 'SQLの組み立て')]
L316 list(violations(unsafe, path)) → [(3, 'SQLの組み立て')]
L316 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L316 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L324 not list(violations(audit_batch, path)) → not []
L332 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L332 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L332 list(violations(unsafe, path)) → [(5, 'SQLの組み立て')]
L332 list(violations(unsafe, path)) → [(5, 'SQLの組み立て')]
L332 list(violations(unsafe, path)) → [(4, 'SQLの組み立て')]
L335 len(parser.errors) == 2 → 2 == 2
```

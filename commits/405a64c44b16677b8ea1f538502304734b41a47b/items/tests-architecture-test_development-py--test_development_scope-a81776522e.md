# 検査担当者は必須工程・追跡ファイルをたどり、実行の迂回や理由のない抑止を拒否できる。

検査項目 `tests/architecture/test_development.py::test_development_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L62 Counter(key for keys in steps.values() for key in keys) == Counter(rules.keys()) → Counter({'DEV...'DEV-041': 1}) == Counter({'DEV...'DEV-062': 1})
期待した例外 ValueError → 必須工程の参照が不正です。DEV-001
期待した例外 ValueError → 必須工程の参照が不正です。DEV-001
期待した例外 ValueError → 検査の実行条件・コマンドが不正です。DEV-001
期待した例外 ValueError → 検査の実行条件・コマンドが不正です。DEV-001
期待した例外 ValueError → 検査の実行条件・コマンドが不正です。DEV-001
期待した例外 ValueError → 検査の実行条件・コマンドが不正です。DEV-001
期待した例外 ValueError → 検査対象のない規則です。DEV-001 packages/backend/src/api.py
期待した例外 ValueError → 適用規則がないファイルです。['tests/test_demo.py']
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_demo.py L1
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_demo.py L2
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_demo.py L1
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_demo.py L1
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_demo.py L1
期待した例外 ValueError → 規則と理由のない抑止: 1
期待した例外 ValueError → 検査の配置に差異があります。
```

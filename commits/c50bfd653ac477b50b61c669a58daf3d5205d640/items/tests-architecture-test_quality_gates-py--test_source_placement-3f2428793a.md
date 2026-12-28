# 未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。

検査項目 `tests/architecture/test_quality_gates.py::test_source_placement`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → テスト配置・登録: ['packages/backend/src/test_misplaced.py']
期待した例外 ValueError → 検査担当の未登録パッケージ: ['unknown']
期待した例外 ValueError → パッケージ配置: packages/unknown/src/start.py
期待した例外 ValueError → パッケージ配置: packages/backend/other/api.py
```

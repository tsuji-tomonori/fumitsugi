# 表全体で式数・深さ・計算量を上限拒否し、未検証旧式の参照を拒否する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 表の管理計算にはシート配置を設定してください。
L527 layout.sheet(calculated, target)["cells"][0]["result"]["value"] == "#REF!" → '#REF!' == '#REF!'
期待した例外 ValueError → 旧検証前の数式をシート間参照として扱えません。
期待した例外 FormulaLimit → 式のセル数が上限を超えました。
期待した例外 FormulaLimit → 表全体の計算量が上限です。
期待した例外 FormulaLimit → シート間の依存関係の深さが上限です。
```

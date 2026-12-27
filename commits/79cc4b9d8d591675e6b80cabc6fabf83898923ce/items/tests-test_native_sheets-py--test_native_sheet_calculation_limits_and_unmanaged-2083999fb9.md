# 表全体で式数・深さ・計算量を上限拒否し、未検証旧式の参照を拒否する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L478 layout.sheet(calculated, target)["cells"][0]["result"]["value"] == "#REF!" → '#REF!' == '#REF!'
```

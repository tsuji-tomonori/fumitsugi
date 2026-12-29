# APIへ保存するセル数・Unicode文字数の直前/一致/超過を拒否境界で検査する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_backend_cells_unicode_limit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L222 len(Sheet.model_validate(data).cells) == count → 4999 == 4999
L222 len(Sheet.model_validate(data).cells) == count → 5000 == 5000
期待した例外 ValidationError → 1 validation error for Sheet
L224 Value.model_validate({"kind": "text", "value": "😀" * n}).value == "😀" * n → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L224 Value.model_validate({"kind": "text", "value": "😀" * n}).value == "😀" * n → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValidationError → 1 validation error for Value
```

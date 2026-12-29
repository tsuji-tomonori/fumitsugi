# Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。

検査項目 `tests/architecture/test_verification.py::test_sdk_type_detection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L408 results.keys() == {"ty", "Pyright"} → dict_keys(['Pyright', 'ty']) == {'Pyright', 'ty'}
L410 {"typed_argument", "typed_result"} <= set(diagnostics) → {'typed_argument', 'typed_result'} <= {'inferred_argument', 'inferred_attribute', 'inferred_result', 'typed_argument', 'typed_attribute', 'typed_result'}
L411 not any("valid" in case for case in diagnostics) → not False
L410 {"typed_argument", "typed_result"} <= set(diagnostics) → {'typed_argument', 'typed_result'} <= {'inferred_argument', 'inferred_attribute', 'inferred_result', 'typed_argument', 'typed_attribute', 'typed_result'}
L411 not any("valid" in case for case in diagnostics) → not False
```

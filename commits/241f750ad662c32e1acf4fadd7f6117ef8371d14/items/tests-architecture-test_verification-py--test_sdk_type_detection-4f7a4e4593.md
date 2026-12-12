# Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。

検査項目 `tests/architecture/test_verification.py::test_sdk_type_detection`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L104 results.keys() == {"ty", "Pyright"} → dict_keys(['Pyright', 'ty']) == {'Pyright', 'ty'}
L106 {"typed_argument", "typed_result"} <= set(diagnostics) → {'typed_argument', 'typed_result'} <= {'typed_argument', 'typed_result'}
L107 not any("valid" in case for case in diagnostics) → not False
L106 {"typed_argument", "typed_result"} <= set(diagnostics) → {'typed_argument', 'typed_result'} <= {'typed_argument', 'typed_result'}
L107 not any("valid" in case for case in diagnostics) → not False
```

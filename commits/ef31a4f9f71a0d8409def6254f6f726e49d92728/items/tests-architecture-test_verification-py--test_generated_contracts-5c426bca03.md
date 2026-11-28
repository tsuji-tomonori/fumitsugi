# 仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。

検査項目 `tests/architecture/test_verification.py::test_generated_contracts`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L42 json.loads((evidence / "openapi.json").read_text(encoding="utf-8")) == app.openapi() → {'openapi': '..., ...}, ...}}} == {'openapi': '..., ...}, ...}}}
L44 requirements[f"{case.as_posix()}::test_example"] == claim → '\u8ffd\u52a0...9\u308b\u3002' == '\u8ffd\u52a0...9\u308b\u3002'
```

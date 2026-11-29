# 仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。

検査項目 `tests/architecture/test_verification.py::test_generated_contracts`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L44 json.loads((evidence / "openapi.json").read_text(encoding="utf-8")) == app.openapi() → {'openapi': '..., ...}, ...}}} == {'openapi': '..., ...}, ...}}}
L46 requirements[f"{case.as_posix()}::test_example"] == claim → '\u8ffd\u52a0...9\u308b\u3002' == '\u8ffd\u52a0...9\u308b\u3002'
L47 "[形式仕様の検証条件](formal.md)" in (evidence / "README.md").read_text(encoding="utf-8") → '[形式仕様の検証条件](formal.md)' in '# 文継の設計資料と検証結果\n\n- [API一覧](api.md)\n- [OpenAPI](openapi.json)\n- [入出力スキーマ](schemas.md)\n- [データベース定義](database.md)\n- [レコードの読み書き](crud.md)\n- [形式仕様の検証条件](formal.md)\n- [受入条件](requirements.json)\n- [完成の定義](completion.md)\n'
```

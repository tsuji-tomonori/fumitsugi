# APIスキーマと正規化保存上限は同一正本を使い、初期候補を拒否する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L135 Sheet.model_json_schema()["properties"]["cells"]["maxItems"] == c["cells"] → 5000 == 5000
L136 Workbook.model_json_schema()["x-normalized-max-bytes"] == c["workbook_bytes"] → 100000 == 100000
期待した例外 ValidationError → 1 validation error for Workbook
L140 (
        len(legal.model_dump_json().encode())
        == json.loads(Path("tests/e2e/native_perf_contract.json").read_text())["normalizedBytes"]
        <= c["workbook_bytes"]
    ) → 97718 <= 100000
```

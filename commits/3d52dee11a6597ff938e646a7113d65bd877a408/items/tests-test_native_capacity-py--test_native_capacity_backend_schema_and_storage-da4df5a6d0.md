# 1,000行の表と集計・グラフは保存でき、追加の入力で正規化後500 KBを超えれば拒否する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L138 Sheet.model_json_schema()["properties"]["cells"]["maxItems"] == c["cells"] → 5000 == 5000
L139 Workbook.model_json_schema()["x-normalized-max-bytes"] == c["workbook_bytes"] → 500000 == 500000
L140 Workbook.model_validate(large).tables[0].sheets[0].rows[-1].id == "r1000" → 'r1000' == 'r1000'
期待した例外 ValidationError → 1 validation error for Workbook
L148 (
        len(legal.model_dump_json().encode())
        == json.loads(Path("tests/e2e/native_perf_contract.json").read_text())["normalizedBytes"]
        <= c["workbook_bytes"]
    ) → 402986 <= 500000
```

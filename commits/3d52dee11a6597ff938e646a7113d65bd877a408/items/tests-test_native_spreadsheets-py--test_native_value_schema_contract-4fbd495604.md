# 値のkind別の制約と正規化後UTF8容量をOpenAPI正本に露出し、型契約を維持する。

検査項目 `tests/test_native_spreadsheets.py::test_native_value_schema_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L777 observed == VALUE_TYPES → {'blank': {'t...oolean'}, ...} == {'blank': {'t...oolean'}, ...}
L778 observed["blank"] == {"type": "null"} → {'type': 'null'} == {'type': 'null'}
L779 observed["text"]["maxLength"] == 8000 and observed["error"]["maxLength"] == 8000 → (8000 == 8000 and 8000 == 8000)
L780 observed["number"] == {"type": "number", "minimum": -(10**15), "maximum": 10**15} → {'maximum': 1...pe': 'number'} == {'type': 'num...0000000000000}
L781 observed["boolean"] == {"type": "boolean"} → {'type': 'boolean'} == {'type': 'boolean'}
L782 observed["time"]["pattern"] == TIME_PATTERN and observed["datetime"]["pattern"] == DATETIME_PATTERN → ('^(?:[01]\\d|...::[0-5]\\d)?$' == '^(?:[01]\\d|...::[0-5]\\d)?$'
L783 observed["date"]["x-calendar-validation"] == "date.fromisoformat" → 'date.fromisoformat' == 'date.fromisoformat'
L784 Value.model_validate({"kind": "date", "value": "20240229"}).value == "20240229" → '20240229' == '20240229'
L785 Workbook.model_json_schema()["x-normalized-max-bytes"] == MAX_BYTES == 500_000 → 500000 == 500000
L789 {tuple(item["if"]["required"]): tuple(item["then"]["required"]) for item in clock["allOf"]} == {
        ("calculation_at",): ("calculation_zone", "calculation_version"),
        ("calculation_zone",): ("calculation_at", "calculation_version"),
        ("table_formula",): ("calculation_version",),
    } → {('calculatio...on_version',)} == {('calculatio...on_version',)}
L795 cross_sheet["if"]["properties"] == {"table_formula": {"const": True}} → {'table_formu...const': True}} == {'table_formu...const': True}}
L796 cross_sheet["then"]["properties"] == {"calculation_version": {"type": "integer", "const": 1}} → {'calculation...': 'integer'}} == {'calculation..., 'const': 1}}
L797 clock["x-clock-formula"]["future_tolerance_seconds"] == 300 → 300 == 300
```

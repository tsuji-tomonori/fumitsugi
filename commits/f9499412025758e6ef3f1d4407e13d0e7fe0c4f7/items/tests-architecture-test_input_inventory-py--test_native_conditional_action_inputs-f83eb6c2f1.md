# 表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。

検査項目 `tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L399 examples == {name: "=" + spec[3] for name, spec in FUNCTIONS.items()} → {'SUM': '=SUM...(A1:A3)', ...} == {'SUM': '=SUM...(A1:A3)', ...}
L406 flow.count(f"[{marker}]") == 1 → 1 == 1
L406 flow.count(f"[{marker}]") == 1 → 1 == 1
L406 flow.count(f"[{marker}]") == 1 → 1 == 1
L406 flow.count(f"[{marker}]") == 1 → 1 == 1
期待した例外 ValueError → セルはA1形式で指定してください。
L442 node.attrs == {"aria-invalid": "true"} and node.focused and node.value == raw → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L444 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L445 not node.attrs → not {}
期待した例外 ValueError → 範囲の前後を確認してください。
L442 node.attrs == {"aria-invalid": "true"} and node.focused and node.value == raw → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L444 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L445 not node.attrs → not {}
L444 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L445 not node.attrs → not {}
L447 checked(optional, lambda: None) is None and not optional.attrs and not optional.focused → (None is None and not {} and not False)
L450 all(name in schema["properties"] for name in ("choices", "minimum", "maximum", "formula")) → True
L452 "destination" in pivot["required"] and pivot["properties"]["values"]["minItems"] == 1 → ('destination' in ['id', 'destination', 'rows', 'columns', 'values', 'scope', ...] and 1 == 1)
期待した例外 ValueError → 条件の数式は=で始まり2,000文字以内です。
L468 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ('' == '' and True and 'true' == 'true'
期待した例外 ValueError → 重複のない選択肢を設定してください。
L468 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ([] == []
期待した例外 ValueError → 下限と上限を同じ型で順に指定してください。
L468 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ({'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'choices'} == {'choices'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'choices'} == {'choices'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'validation-formula'} == {'validation-formula'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'validation-formula'} == {'validation-formula'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'value'} == {'value'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'value'} == {'value'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'format-formula'} == {'format-formula'}
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'format-formula'} == {'format-formula'}
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L515 all(controls[field].value == "未確定" for field in fields) → True
L509 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L513 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L514 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L515 all(controls[field].value == "未確定" for field in fields) → True
L541 (target.attrs.get("aria-required") == "true") is required → ('true' == 'true'
L542 (target.attrs.get("aria-invalid") == "true") is required → ('true' == 'true'
L543 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L541 (target.attrs.get("aria-required") == "true") is required → (None == 'true') is False
L542 (target.attrs.get("aria-invalid") == "true") is required → (None == 'true') is False
L543 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L541 (target.attrs.get("aria-required") == "true") is required → ('true' == 'true'
L542 (target.attrs.get("aria-invalid") == "true") is required → ('true' == 'true'
L543 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L541 (target.attrs.get("aria-required") == "true") is required → (None == 'true') is False
L542 (target.attrs.get("aria-invalid") == "true") is required → (None == 'true') is False
L543 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L555 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
```

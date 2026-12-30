# 表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。

検査項目 `tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L480 examples == {name: "=" + spec[3] for name, spec in FUNCTIONS.items()} → {'SUM': '=SUM...(A1:A3)', ...} == {'SUM': '=SUM...(A1:A3)', ...}
L487 flow.count(f"[{marker}]") == 1 → 1 == 1
L487 flow.count(f"[{marker}]") == 1 → 1 == 1
L487 flow.count(f"[{marker}]") == 1 → 1 == 1
L487 flow.count(f"[{marker}]") == 1 → 1 == 1
期待した例外 ValueError → セルはA1形式で指定してください。
L523 node.attrs == {"aria-invalid": "true"} and node.focused and node.value == raw → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L525 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L526 not node.attrs → not {}
期待した例外 ValueError → 範囲の前後を確認してください。
L523 node.attrs == {"aria-invalid": "true"} and node.focused and node.value == raw → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L525 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L526 not node.attrs → not {}
L525 checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2) → (0, 1, 0, 2) == (0, 1, 0, 2)
L526 not node.attrs → not {}
L528 checked(optional, lambda: None) is None and not optional.attrs and not optional.focused → (None is None and not {} and not False)
L531 all(name in schema["properties"] for name in ("choices", "minimum", "maximum", "formula")) → True
L533 "destination" in pivot["required"] and pivot["properties"]["values"]["minItems"] == 1 → ('destination' in ['id', 'destination', 'rows', 'columns', 'values', 'scope', ...] and 1 == 1)
期待した例外 ValueError → 条件の数式は=で始まり2,000文字以内です。
L549 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ('' == '' and True and 'true' == 'true'
期待した例外 ValueError → 重複のない選択肢を設定してください。
L549 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ([] == []
期待した例外 ValueError → 下限と上限を同じ型で順に指定してください。
L549 node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true" → ({'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'choices'} == {'choices'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'choices'} == {'choices'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'maximum', 'minimum'} == {'maximum', 'minimum'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'validation-formula'} == {'validation-formula'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'validation-formula'} == {'validation-formula'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'value'} == {'value'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'value'} == {'value'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → {'format-formula'} == {'format-formula'}
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → {'format-formula'} == {'format-formula'}
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L596 all(controls[field].value == "未確定" for field in fields) → True
L590 all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        ) → True
L594 {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required → set() == set()
L595 {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required → set() == set()
L596 all(controls[field].value == "未確定" for field in fields) → True
L622 (target.attrs.get("aria-required") == "true") is required → ('true' == 'true'
L623 (target.attrs.get("aria-invalid") == "true") is required → ('true' == 'true'
L624 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L622 (target.attrs.get("aria-required") == "true") is required → (None == 'true') is False
L623 (target.attrs.get("aria-invalid") == "true") is required → (None == 'true') is False
L624 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L622 (target.attrs.get("aria-required") == "true") is required → ('true' == 'true'
L623 (target.attrs.get("aria-invalid") == "true") is required → ('true' == 'true'
L624 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L622 (target.attrs.get("aria-required") == "true") is required → (None == 'true') is False
L623 (target.attrs.get("aria-invalid") == "true") is required → (None == 'true') is False
L624 target.value == "未確定" → '\u672a\u78ba\u5b9a' == '\u672a\u78ba\u5b9a'
L677 control.source == {"table": "details", "source": None} → {'table': 'de...source': None} == {'table': 'de...source': None}
L681 control.source is None and control.confirmed_source is None → (None is None and None is None)
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L674 control.source is None and control.confirmed_source is None and control.confirmed_context is None → (None is None and None is None and None is None)
L684 control.source == {"table": "details", "source": None} and not fields["named"].attrs → ({'table': 'de...source': None} == {'table': 'de...source': None}
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L674 control.source is None and control.confirmed_source is None and control.confirmed_context is None → (None is None and None is None and None is None)
L690 control.source["source_sheet"] == "other" → 'other' == 'other'
L691 control.source["source"] == area → {'first_row':...column': 'c2'} == {'first_row':...column': 'c2'}
L696 fields["preview"].cleared == cleared + 2 → 8 == (6 + 2)
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L674 control.source is None and control.confirmed_source is None and control.confirmed_context is None → (None is None and None is None and None is None)
期待した例外 ValueError → 集計元シートの範囲を確認してください。
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L674 control.source is None and control.confirmed_source is None and control.confirmed_context is None → (None is None and None is None and None is None)
L704 control.source["source"] == area | {"last_row": "r3"} → {'first_row':...column': 'c2'} == {'first_row':...column': 'c2'}
L705 not fields["source-range"].attrs → not {}
L708 control.source["source_sheet"] == "other" → 'other' == 'other'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
期待した例外 ValueError → 集計元を指定してください。
L673 fields[field].focused and fields[field].attrs["aria-invalid"] == "true" → (True and 'true' == 'true'
L674 control.source is None and control.confirmed_source is None and control.confirmed_context is None → (None is None and None is None and None is None)
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
L725 (Path("tests/e2e") / name).read_text().count(marker) == 1 → 1 == 1
```

# 表・グラフ・ファイル取込だけで使う必須項目は本文の保存契約を変えず、誤入力を保持し該当欄へ戻す。

検査項目 `tests/architecture/test_input_inventory.py::test_native_optional_tool_required_fields`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L362 len(helper) == 3 → 3 == 3
L376 labels == [
        ("label", {"for_": "name"}),
        ("span", "* ", {"classes": "required", "title": "必須", "aria_hidden": "true"}),
        ("span", "名前", {}),
    ] → [('label', {'...n', '名前', {})] == [('label', {'...n', '名前', {})]
L402 field in schema["required"] and schema["properties"][field]["maxLength"] == maximum → ('name' in ['id', 'name', 'sheets'] and 200 == 200)
期待した例外 ValueError → 表名を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('' == '' and True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 表名を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\u3000' == '\u3000'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 表名は200文字以内で入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L402 field in schema["required"] and schema["properties"][field]["maxLength"] == maximum → ('title' in ['id', 'table', 'sheet', 'kind', 'category', 'series', ...] and 200 == 200)
期待した例外 ValueError → タイトルを入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('' == '' and True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → タイトルを入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\u3000' == '\u3000'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → タイトルは200文字以内で入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L402 field in schema["required"] and schema["properties"][field]["maxLength"] == maximum → ('alt' in ['id', 'table', 'sheet', 'kind', 'category', 'series', ...] and 500 == 500)
期待した例外 ValueError → 代替説明を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('' == '' and True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 代替説明を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\u3000' == '\u3000'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 代替説明は500文字以内で入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L402 field in schema["required"] and schema["properties"][field]["maxLength"] == maximum → ('name' in ['field', 'name', 'color'] and 200 == 200)
期待した例外 ValueError → 系列名を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('' == '' and True and {'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 系列名を入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\u3000' == '\u3000'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → 系列名は200文字以内で入力してください。
L407 control.value == value and control.focused and control.attrs == {"aria-invalid": "true"} → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L409 namespace["action_text"](control, caption, maximum) == control.value and not control.attrs → ('\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L411 namespace["action_text"](trimmed, "表名", 200, trim=True) == "合成表" and trimmed.value == "  合成表  " → ('\u5408\u6210\u8868' == '\u5408\u6210\u8868'
期待した例外 ValueError → 表名は200文字以内で入力してください。
L415 namespace["action_text"](untrimmed, "表名", 200, trim=True) == "😀" * 200 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValueError → ファイルを選択してください。
L419 missing.attrs == {"aria-invalid": "true"} and missing.focused → ({'aria-invalid': 'true'} == {'aria-invalid': 'true'}
L442 len(labels) == len(controls) == 1 and controls[0]["aria_required"] == "'true'" → (1 == 1 and "'true'" == "'true'"
L443 "required" not in controls[0] → 'required' not in {'id': "'native-name'", 'value': "'表'", 'aria_required': "'true'", 'aria_describedby': "'native-status'"}
L442 len(labels) == len(controls) == 1 and controls[0]["aria_required"] == "'true'" → (1 == 1 and "'true'" == "'true'"
L443 "required" not in controls[0] → 'required' not in {'id': "'native-import-file'", 'type': "'file'", 'accept': "'.xlsx,.csv'", 'on_change': 'self.reset', ...}
L442 len(labels) == len(controls) == 1 and controls[0]["aria_required"] == "'true'" → (1 == 1 and "'true'" == "'true'"
L443 "required" not in controls[0] → 'required' not in {'id': "'native-import-name'", 'type': "'text'", 'aria_required': "'true'", 'aria_describedby': "'native-import-status'"}
L454 any(arg.arg == "required" and ast.unparse(arg.value) == "True" for arg in item.keywords) → True
L455 str(maximum) in ast.unparse(item) → '200' in "field('title', 'タイトル（200文字まで）', value='集計', required=True)"
L454 any(arg.arg == "required" and ast.unparse(arg.value) == "True" for arg in item.keywords) → True
L455 str(maximum) in ast.unparse(item) → '500' in "field('alt', '代替説明（500文字まで）', value='集計の数値・推移を表すグラフ', required=True)"
L462 script.read_text().count(marker) == 1 → 1 == 1
L462 script.read_text().count(marker) == 1 → 1 == 1
L462 script.read_text().count(marker) == 1 → 1 == 1
```

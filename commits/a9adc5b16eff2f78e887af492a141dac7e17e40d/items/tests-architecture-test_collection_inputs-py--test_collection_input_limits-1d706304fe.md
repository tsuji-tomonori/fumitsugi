# 閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。

検査項目 `tests/architecture/test_collection_inputs.py::test_collection_input_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L36 entry["attribute"] == attr → 'viewers' == 'viewers'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'viewers' == 'viewers'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'metadata' == 'metadata'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'metadata' == 'metadata'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'checks' == 'checks'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 24 == 24
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → True is True
L36 entry["attribute"] == attr → 'steps' == 'steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'steps' == 'steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'steps' == 'steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L36 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L37 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L50 stored["maxLength"] == 16384 → 16384 == 16384
L51 {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"] → {'$ref': '#/$defs/ApprovalStage'} in [{'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'type': 'string', ...}, {'$ref': '#/$defs/ApprovalStage'}, {'maxLength': 16384, 'pattern': '^stage:', 'type': 'string'}]
L52 len(items["anyOf"]) == 3 → 3 == 3
L54 entry["maximum_item_length"] == items["maxLength"] == 200 → 200 == 200
L55 entry["required"] is model.model_fields[attr].is_required() → False is False
L58 stage_schema["id"]["pattern"] == r"^[A-Za-z0-9_-]{1,24}$" → '^[A-Za-z0-9_-]{1,24}$' == '^[A-Za-z0-9_-]{1,24}$'
L59 stage_schema["assignee"]["maxLength"] == 200 → 200 == 200
L60 stage_schema["after"]["maxItems"] == 32 → 32 == 32
L61 stage_schema["after"]["items"]["pattern"] == stage_schema["id"]["pattern"] → '^[A-Za-z0-9_-]{1,24}$' == '^[A-Za-z0-9_-]{1,24}$'
L63 stage_schema[attr]["maxItems"] == 32 → 32 == 32
L64 stage_schema[attr]["items"]["maxLength"] == 200 → 200 == 200
L63 stage_schema[attr]["maxItems"] == 32 → 32 == 32
L64 stage_schema[attr]["items"]["maxLength"] == 200 → 200 == 200
L74 getattr(RouteSettings(**{attr: [legacy] * 32}), attr) == [legacy] * 32 → ['字字字字字字字字字字字...字字字字字字字', ...] == ['字字字字字字字字字字字...字字字字字字字', ...]
L75 getattr(RouteSettings(**{attr: [graph]}), attr)[0].model_dump() == graph → {'id': 'aaaaa...字', ...], ...} == {'id': 'aaaaa...字', ...], ...}
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 1 validation error for RouteSettings
期待した例外 ValidationError → 1 validation error for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
L74 getattr(RouteSettings(**{attr: [legacy] * 32}), attr) == [legacy] * 32 → ['字字字字字字字字字字字...字字字字字字字', ...] == ['字字字字字字字字字字字...字字字字字字字', ...]
L75 getattr(RouteSettings(**{attr: [graph]}), attr)[0].model_dump() == graph → {'id': 'aaaaa...字', ...], ...} == {'id': 'aaaaa...字', ...], ...}
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 1 validation error for RouteSettings
期待した例外 ValidationError → 1 validation error for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
期待した例外 ValidationError → 3 validation errors for RouteSettings
L97 valid.auto_values == valid.viewers == values[:32] → ['key-0', 'ke... 'key-5', ...] == ['key-0', 'ke... 'key-5', ...]
期待した例外 ValidationError → 1 validation error for Document
期待した例外 ValidationError → 1 validation error for Document
期待した例外 ValidationError → 1 validation error for PersonalDraft
期待した例外 ValidationError → 1 validation error for Rule
L118 f"[selection-count-{key}]" in flow → '[selection-count-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-create-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-draft-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-edit-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-policy-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-policy-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-group-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L118 f"[selection-count-{key}]" in flow → '[selection-count-group-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L120 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in portal → 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-viewers"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-auto-values"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-metadata"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-policy"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-group-viewers"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L123 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L124 f'"115-selection-{key}"' in flow → '"115-selection-group-auto"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
```

# 閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。

検査項目 `tests/architecture/test_collection_inputs.py::test_collection_input_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L29 entry["attribute"] == attr → 'viewers' == 'viewers'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'viewers' == 'viewers'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'auto_values' == 'auto_values'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'metadata' == 'metadata'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'metadata' == 'metadata'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'checks' == 'checks'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 24 == 24
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → True is True
L29 entry["attribute"] == attr → 'steps' == 'steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'steps' == 'steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'steps' == 'steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L29 entry["attribute"] == attr → 'access_steps' == 'access_steps'
L30 entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32) → 32 == 32
L31 entry["maximum_item_length"] == prop["items"]["maxLength"] == 200 → 200 == 200
L32 entry["required"] is model.model_fields[attr].is_required() → False is False
L35 valid.auto_values == valid.viewers == values[:32] → ['key-0', 'ke... 'key-5', ...] == ['key-0', 'ke... 'key-5', ...]
L47 f"[selection-count-{key}]" in flow → '[selection-count-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L47 f"[selection-count-{key}]" in flow → '[selection-count-create-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L47 f"[selection-count-{key}]" in flow → '[selection-count-draft-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L47 f"[selection-count-{key}]" in flow → '[selection-count-edit-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L49 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in portal → 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L52 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L53 f'"115-selection-{key}"' in flow → '"115-selection-viewers"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L52 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L53 f'"115-selection-{key}"' in flow → '"115-selection-auto-values"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
L52 screens[f"115-selection-{key}"].startswith("UI-086：") → True
L53 f'"115-selection-{key}"' in flow → '"115-selection-metadata"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...saved.id+"/personal-draft")).draft.metadata),sorted(corrected));\n  } finally {\n    await context.close();\n  }\n};\n'
```

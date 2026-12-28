# 保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。

検査項目 `tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L300 (
        '"保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True'
        in source
    ) → '"保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom approval_ui import graph_cards, parse_stage, route_valu...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L304 'return validation(document.getElementById("group-settings"), errors)' in source → 'return validation(document.getElementById("group-settings"), errors)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom approval_ui import graph_cards, parse_stage, route_valu...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L307 f"[group-cancel-{marker}]" in flow → '[group-cancel-keeps-draft]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, guideCapture) => {\n  const title = "入...   }\n    await require("./dictionary_edit115.cjs")(page);\n\n  } finally {\n    page.off("request",watch);\n  }\n};\n'
L307 f"[group-cancel-{marker}]" in flow → '[group-cancel-keeps-saved]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, guideCapture) => {\n  const title = "入...   }\n    await require("./dictionary_edit115.cjs")(page);\n\n  } finally {\n    page.off("request",watch);\n  }\n};\n'
L307 f"[group-cancel-{marker}]" in flow → '[group-cancel-avoids-writes]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, guideCapture) => {\n  const title = "入...   }\n    await require("./dictionary_edit115.cjs")(page);\n\n  } finally {\n    page.off("request",watch);\n  }\n};\n'
```

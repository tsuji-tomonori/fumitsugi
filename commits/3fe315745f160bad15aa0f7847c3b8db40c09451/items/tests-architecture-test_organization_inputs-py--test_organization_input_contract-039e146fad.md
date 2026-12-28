# 種別と管理権限に一致する候補だけを表示し、非管理者は自分をリーダーに含める。

検査項目 `tests/architecture/test_organization_inputs.py::test_organization_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L21 eligible_parents(groups, kind, admin) == [("d1", "部署1"), ("d2", "部署2")] → [('d1', '部署1'), ('d2', '部署2')] == [('d1', '部署1'), ('d2', '部署2')]
L22 eligible_parents(groups, kind, leader) == [("d1", "部署1")] → [('d1', '部署1')] == [('d1', '部署1')]
L21 eligible_parents(groups, kind, admin) == [("d1", "部署1"), ("d2", "部署2")] → [('d1', '部署1'), ('d2', '部署2')] == [('d1', '部署1'), ('d2', '部署2')]
L22 eligible_parents(groups, kind, leader) == [("d1", "部署1")] → [('d1', '部署1')] == [('d1', '部署1')]
L23 eligible_parents(groups, "category", admin) == [("x", "属性1")] → [('x', '属性1')] == [('x', '属性1')]
L24 eligible_parents(groups, "genre", admin) == [("y", "属性2")] → [('y', '属性2')] == [('y', '属性2')]
L25 eligible_parents(groups, "category", leader) == [] → [] == []
L26 leader_error(["a"], admin) == "" → '' == ''
L27 leader_error(["b"], leader) == "" → '' == ''
L28 leader_error(["a"], leader) → '自分をリーダーに含めてください。'
L40 f"[{marker}]" in flow → '[org-parent-candidates]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-parent-cleared]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-parent-immutable]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-existing-parent-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-existing-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L40 f"[{marker}]" in flow → '[org-existing-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L41 (
        'await require("./flows/organization_inputs115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/organization_inputs115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L47 screens[f"115-org-{key}"].startswith("UI-089：") → True
L47 screens[f"115-org-{key}"].startswith("UI-089：") → True
L47 screens[f"115-org-{key}"].startswith("UI-089：") → True
```

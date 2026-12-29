# 任意の期間・要求IDを狭めずに検証し、訂正後は実際の集計・出力を行う。

検査項目 `tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L15 filter_errors(start, end) == {} → {} == {}
L15 filter_errors(start, end) == {} → {} == {}
L15 filter_errors(start, end) == {} → {} == {}
L15 filter_errors(start, end) == {} → {} == {}
L16 "period-end" in filter_errors("2026-12-26", "2026-12-25") → 'period-end' in {'period-end': '終了日は開始日以降にしてください。'}
L17 "period-start" in filter_errors("10000-12-25", "") → 'period-start' in {'period-start': '有効な日付を指定してください。'}
L18 "period-end" in filter_errors("", "2026-02-29") → 'period-end' in {'period-end': '有効な日付を指定してください。'}
L23 filter_errors("", "", valid) == {} → {} == {}
L23 filter_errors("", "", valid) == {} → {} == {}
L23 filter_errors("", "", valid) == {} → {} == {}
L23 filter_errors("", "", valid) == {} → {} == {}
L23 filter_errors("", "", valid) == {} → {} == {}
期待した例外 ValidationError → 1 validation error for uuid
L33 "audit-trace" in filter_errors("", "", invalid) → 'audit-trace' in {'audit-trace': '要求IDはUUID形式で入力してください。'}
期待した例外 ValidationError → 1 validation error for uuid
L33 "audit-trace" in filter_errors("", "", invalid) → 'audit-trace' in {'audit-trace': '要求IDはUUID形式で入力してください。'}
期待した例外 ValidationError → 1 validation error for uuid
L33 "audit-trace" in filter_errors("", "", invalid) → 'audit-trace' in {'audit-trace': '要求IDはUUID形式で入力してください。'}
期待した例外 ValidationError → 1 validation error for uuid
L33 "audit-trace" in filter_errors("", "", invalid) → 'audit-trace' in {'audit-trace': '要求IDはUUID形式で入力してください。'}
期待した例外 ValidationError → 1 validation error for uuid
L33 "audit-trace" in filter_errors("", "", invalid) → 'audit-trace' in {'audit-trace': '要求IDはUUID形式で入力してください。'}
L34 set(filter_errors("2026-12-26", "2026-12-25", "x")) == {"period-end", "audit-trace"} → {'audit-trace', 'period-end'} == {'audit-trace', 'period-end'}
L42 f"[{marker}]" in flow → '[dashboard-period-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[dashboard-trace-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[dashboard-corrected-requests]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[dashboard-filters-optional]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L43 (
        'await require("./flows/dashboard_inputs115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/dashboard_inputs115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L49 screens[f"115-dashboard-{key}-invalid"].startswith("UI-088：") → True
L49 screens[f"115-dashboard-{key}-invalid"].startswith("UI-088：") → True
```

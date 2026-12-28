# 狭い画面の質問パネルで待機と時間切れを読み、閉じても入力と本文の位置を保つ。

検査項目 `tests/architecture/test_portal.py::test_drawer_deadline_feedback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L547 script.count(f"[{marker}]") == 1 → 1 == 1
L547 script.count(f"[{marker}]") == 1 → 1 == 1
L547 script.count(f"[{marker}]") == 1 → 1 == 1
L548 READER_PANEL_VIEWPORTS["drawer-deadline-390"] == (390, 560) → (390, 560) == (390, 560)
L549 READER_PANEL_VIEWPORTS["drawer-deadline-820"] == (820, 600) → (820, 600) == (820, 600)
L550 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in Path(
        "tests/e2e/demo_review.cjs"
    ).read_text(encoding="utf-8") → 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r...rowser); } finally { await browser.close(); }\n})().catch(error => { console.error(error); process.exitCode = 1; });\n'
```

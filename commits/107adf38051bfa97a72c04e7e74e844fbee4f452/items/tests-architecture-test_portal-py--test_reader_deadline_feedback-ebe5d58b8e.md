# 文書の質問で回答待ちと時間切れが操作位置から見え、同じ入力を保って再試行できる。

検査項目 `tests/architecture/test_portal.py::test_reader_deadline_feedback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L534 all(script.count(f"[{key}]") == 1 for key in markers) → True
L535 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in Path(
        "tests/e2e/demo_review.cjs"
    ).read_text(encoding="utf-8") → 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r...rowser); } finally { await browser.close(); }\n})().catch(error => { console.error(error); process.exitCode = 1; });\n'
L538 READER_PANEL_VIEWPORTS["deadline-keeps-question"] == (1440, 600) → (1440, 600) == (1440, 600)
```

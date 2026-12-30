# 表計算の支援技術・編集確定・列削除取消・実横移動を三幅ブラウザーの実導線へ固定する。

検査項目 `tests/test_native_grid.py::test_native_grid189_accessibility_scroll_acceptance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L111 flow.count(f"[grid189-{marker}]") == 1 → 1 == 1
L111 flow.count(f"[grid189-{marker}]") == 1 → 1 == 1
L111 flow.count(f"[grid189-{marker}]") == 1 → 1 == 1
L111 flow.count(f"[grid189-{marker}]") == 1 → 1 == 1
L112 "Accessibility.getFullAXTree" in flow → 'Accessibility.getFullAXTree' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L113 "horizontal.end>horizontal.start" in flow and "horizontal.actualOuter,horizontal.outer" in flow → ('horizontal.end>horizontal.start' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n' and 'horizontal.actualOuter,horizontal.outer' in 'const coverage=require("./native_coverage.cjs");\nconst assert = requir
L114 'page.locator("#grid-value").press("Tab")' in flow → 'page.locator("#grid-value").press("Tab")' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L115 (
        "for(const width of [1280,390,320])gridCases.push(await gridFlow("
        in Path("tests/e2e/native_tables.cjs").read_text()
    ) → 'for(const width of [1280,390,320])gridCases.push(await gridFlow(' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst { chromium }=req...on no-store GET before export; stale/revoked no output; no writes"},exportBrowser:"Chromium "+browser.version()};\n}\n'
```

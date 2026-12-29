# 選択・キー・寸法・本文位置の実ブラウザー観測を登録し、軸と値の取消・未確定入力による行列操作の拒否を照合する。

検査項目 `tests/test_native_grid.py::test_native_grid189_keyboard_axis_acceptance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L96 all(flow.count(f"[grid189-{marker}]") == 1 for marker in markers) → True
L97 (
        "for(const width of [1280,390,320])gridCases.push(await gridFlow("
        in Path("tests/e2e/native_tables.cjs").read_text()
    ) → 'for(const width of [1280,390,320])gridCases.push(await gridFlow(' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst { chromium }=req...on no-store GET before export; stale/revoked no output; no writes"},exportBrowser:"Chromium "+browser.version()};\n}\n'
L101 "Input.imeSetComposition" in flow and "Input.dispatchTouchEvent" in flow → ('Input.imeSetComposition' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n' and 'Input.dispatchTouchEvent' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict")
L130 grid.active == (0, 1) and grid.cell()["input"]["value"] == 15 → ((0, 1) == (0, 1)
L131 grid.sheet["rows"][0]["size"] == 77 → 77 == 77
L133 grid.table == original and grid.active == (1, 1) → ({'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L135 grid.sheet["rows"][1]["hidden"] is True → True is True
L137 grid.table == original and grid.active == (1, 1) → ({'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L139 grid.sheet["rows"][1]["size"] == 36 → 36 == 36
L142 grid.sheet["columns"][1]["size"] == 64 → 64 == 64
L144 grid.table == original → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
```

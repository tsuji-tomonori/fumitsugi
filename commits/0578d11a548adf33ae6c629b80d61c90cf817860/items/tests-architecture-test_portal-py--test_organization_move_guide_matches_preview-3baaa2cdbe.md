# 管理者だけが移管の影響範囲と取り消しの案内を読み、対応する実画面の証拠を開ける。

検査項目 `tests/architecture/test_portal.py::test_organization_move_guide_matches_preview`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1352 page == "組織" → '\u7d44\u7e54' == '\u7d44\u7e54'
L1353 all(
        label in guide for label in ("移管先部署", "「影響範囲を確認」", "「変更を確定」", "「変更を取り消す」")
    ) → True
L1357 receipt["org-transfer"] == ["管理者", "組織", "#/organization", "ACCESS-027"] → ['管理者', '組織',... 'ACCESS-027'] == ['管理者', '組織',... 'ACCESS-027']
L1359 'capture("org-transfer",button("変更を取り消す"))' in script → 'capture("org-transfer",button("変更を取り消す"))' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1361 'assert.equal(await page.locator("[data-step=org-transfer]").count(),0)' in guide → 'assert.equal(await page.locator("[data-step=org-transfer]").count(),0)' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
```

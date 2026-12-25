# 条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1916 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
L1940 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
L1964 'await roleGuideLinks("管理者")' in role_flow → 'await roleGuideLinks("管理者")' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L1965 "await checkImages(step,id)" in role_flow → 'await checkImages(step,id)' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L1966 "await checkRoute(step,id,heading,route)" in role_flow → 'await checkRoute(step,id,heading,route)' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L1967 "await destination.click()" in script → 'await destination.click()' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L1968 "[guide-role-routes-all]" in script → '[guide-role-routes-all]' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L1969 "assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()" in script → 'assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
```

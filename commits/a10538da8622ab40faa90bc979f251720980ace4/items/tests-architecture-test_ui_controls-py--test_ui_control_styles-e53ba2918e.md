# 開発者は共通の一覧、余白、フォーカス、危険操作の適用漏れと、重ね順や色を直接指定した画面を拒否できる。

検査項目 `tests/architecture/test_ui_controls.py::test_ui_control_styles`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 部品の余白が未登録です。
期待した例外 ValueError → 重ね順の直接指定です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 未定義のCSS変数です。['--no-such-color']
期待した例外 ValueError → 未定義のCSS変数です。['--gap-missing']
期待した例外 ValueError → 未定義のCSS変数です。['--layer-missing']
期待した例外 ValueError → 共通のCSS変数を個別に定義または上書きしています。
期待した例外 ValueError → 共通のCSS変数を個別に定義または上書きしています。
期待した例外 ValueError → 共通定義外の色変数です。
期待した例外 ValueError → 共通部品の指定が不足しています。button.danger color
期待した例外 ValueError → 共通部品の指定が不足しています。:focus-visible outline
期待した例外 ValueError → 共通定義外の固定色です。
期待した例外 ValueError → 部品の余白が未登録です。
期待した例外 ValueError → 共通部品の指定が不足しています。button padding
期待した例外 ValueError → 一覧・余白・フォーカスまたは危険操作の指定が不足しています。
期待した例外 ValueError → 一覧・余白・フォーカスまたは危険操作の指定が不足しています。
期待した例外 ValueError → 一覧・余白・フォーカスまたは危険操作の指定が不足しています。
L106 portal.count('await require("./flows/controls431.cjs")(loginPage)') == 1 → 1 == 1
L107 'await button("取消を確定").getAttribute("data-intent"),"danger"' in portal → 'await button("取消を確定").getAttribute("data-intent"),"danger"' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L118 observation in check → '390,1280' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → '"light","dark"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → 'keyboard.press("Escape")' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → 'document.activeElement===node' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → 'page.screenshot()' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → '["purpose",true,"solid"]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
L118 observation in check → 'item.dataset.intent==="view"' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function controls(page) {\n  const before = p....equal(colors.size,2);\n  await page.emulateMedia({colorScheme:"light"});\n  await page.setViewportSize(before);\n};\n'
```

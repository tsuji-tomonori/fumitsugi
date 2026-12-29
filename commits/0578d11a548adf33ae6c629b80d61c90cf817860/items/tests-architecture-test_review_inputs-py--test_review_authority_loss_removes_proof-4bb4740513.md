# 認可・公開版の不一致で拒否された根拠は表示を消し、入力を残して現在の候補を取得する。

検査項目 `tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L95 "except ResourceUnavailable:" in source and "clear_denied_candidates(rule)" in source → ('except ResourceUnavailable:' in 'from apis.session import ResourceUnavailable, request\nfrom components.ui import bubbles_options, button, choices, fi...lif rule["author"] != state["me"]["subject"]:\n                button("規程を承認", approve, rule["id"], style="primary")\n' and 'clear_denied_candidates(rule)' in 'from apis.session import ResourceUnavailable, request\nfrom components.ui import bubb
L96 'state["result"] = None' in source → 'state["result"] = None' in 'from apis.session import ResourceUnavailable, request\nfrom components.ui import bubbles_options, button, choices, fi...lif rule["author"] != state["me"]["subject"]:\n                button("規程を承認", approve, rule["id"], style="primary")\n'
L97 'button("根拠の候補を再取得", refresh_candidates, rule, preserve_on_error=True)' in source → 'button("根拠の候補を再取得", refresh_candidates, rule, preserve_on_error=True)' in 'from apis.session import ResourceUnavailable, request\nfrom components.ui import bubbles_options, button, choices, fi...lif rule["author"] != state["me"]["subject"]:\n                button("規程を承認", approve, rule["id"], style="primary")\n'
L111 f"[{marker}]" in flow → '[review-old-source-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[review-denied-source-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[review-denied-input-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[review-new-source-confirmed-once]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[replay-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[replay-denied-proof-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[replay-denied-id-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[replay-rights-restored]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[review-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L111 f"[{marker}]" in flow → '[review-rights-loss-filtered]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L112 (
        'await require("./flows/review_authority115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/review_authority115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```

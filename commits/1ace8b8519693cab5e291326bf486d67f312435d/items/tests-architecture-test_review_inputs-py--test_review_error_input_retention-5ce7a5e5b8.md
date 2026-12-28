# 規程判定の不一致引用や存在しない判定IDを送信したとき、原因を案内し入力を保持して修正する。

検査項目 `tests/architecture/test_review_inputs.py::test_review_error_input_retention`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L76 attrs["validate"] and attrs["preserve_on_error"] → (True and True)
L76 attrs["validate"] and attrs["preserve_on_error"] → (True and True)
L86 f"[{marker}]" in evidence → '[fact-backend-rejected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L86 f"[{marker}]" in evidence → '[fact-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L86 f"[{marker}]" in evidence → '[replay-empty-no-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L86 f"[{marker}]" in evidence → '[replay-backend-rejected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L86 f"[{marker}]" in evidence → '[replay-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L86 f"[{marker}]" in evidence → '[replay-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L89 screens[key].startswith("UI-091：") → True
L89 screens[key].startswith("UI-091：") → True
```

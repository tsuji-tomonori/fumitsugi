# 適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。

検査項目 `tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L18 quote["model"] == Fact.__name__ and quote["attribute"] == "quote" → ('Fact' == 'Fact'
L19 quote["required"] is False → False is False
L20 quote["request_required"] is Fact.model_fields["quote"].is_required() is True → True is True
L21 quote["send_when"] == "yes-or-no" → 'yes-or-no' == 'yes-or-no'
L22 quote["maximum"] == schema["properties"]["quote"]["maxLength"] == 1500 → 1500 == 1500
L24 source["model"] == Fact.__name__ → 'Fact' == 'Fact'
L25 source["required"] is False and source["request_required"] is True → (False is False and True is True)
L26 source["attributes"] == ("document", "revision", "section") → ('document', ...n', 'section') == ('document', ...n', 'section')
L27 all(attr in schema["required"] for attr in source["attributes"]) → True
L28 source["send_when"] == quote["send_when"] → 'yes-or-no' == 'yes-or-no'
L29 Evaluation(facts=[]).facts == [] → [] == []
L31 Fact(quote="字" * 1500, **fact).quote == "字" * 1500 → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
期待した例外 ValidationError → 1 validation error for Fact
期待した例外 ValidationError → 1 validation error for Fact
期待した例外 ValidationError → 1 validation error for Fact
L45 {kw.arg: ast.literal_eval(kw.value) for kw in confirm.keywords}["validate"] is True → True is True
L53 f"[{marker}]" in evidence → '[fact-conditional-required]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L53 f"[{marker}]" in evidence → '[fact-required-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L53 f"[{marker}]" in evidence → '[fact-over-limit-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L53 f"[{marker}]" in evidence → '[fact-corrected-write-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L55 'await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,' in portal → 'await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L58 screens[key].startswith("UI-085：") → True
L59 f'capture("{key}",' in evidence → 'capture("115-review-required",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L58 screens[key].startswith("UI-085：") → True
L59 f'capture("{key}",' in evidence → 'capture("115-review-quote-invalid",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
```

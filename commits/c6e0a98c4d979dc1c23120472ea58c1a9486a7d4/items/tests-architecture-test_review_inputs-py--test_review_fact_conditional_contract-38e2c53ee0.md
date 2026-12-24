# 適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。

検査項目 `tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L19 quote["model"] == Fact.__name__ and quote["attribute"] == "quote" → ('Fact' == 'Fact'
L20 quote["required"] is False → False is False
L21 quote["request_required"] is Fact.model_fields["quote"].is_required() is True → True is True
L22 quote["send_when"] == "yes-or-no" → 'yes-or-no' == 'yes-or-no'
L23 quote["maximum"] == schema["properties"]["quote"]["maxLength"] == 1500 → 1500 == 1500
L25 source["model"] == Fact.__name__ → 'Fact' == 'Fact'
L26 source["required"] is False and source["request_required"] is True → (False is False and True is True)
L27 source["attributes"] == ("document", "revision", "section") → ('document', ...n', 'section') == ('document', ...n', 'section')
L28 all(attr in schema["required"] for attr in source["attributes"]) → True
L29 source["send_when"] == quote["send_when"] → 'yes-or-no' == 'yes-or-no'
L30 Evaluation(facts=[]).facts == [] → [] == []
L32 Fact(quote="字" * 1500, **fact).quote == "字" * 1500 → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L46 {kw.arg: ast.literal_eval(kw.value) for kw in confirm.keywords}["validate"] is True → True is True
L54 f"[{marker}]" in evidence → '[fact-conditional-required]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
L54 f"[{marker}]" in evidence → '[fact-required-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
L54 f"[{marker}]" in evidence → '[fact-over-limit-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
L54 f"[{marker}]" in evidence → '[fact-corrected-write-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
L56 'await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,' in portal → 'await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L59 screens[key].startswith("UI-085：") → True
L60 f'capture("{key}",' in evidence → 'capture("115-review-required",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
L59 screens[key].startswith("UI-085：") → True
L60 f'capture("{key}",' in evidence → 'capture("115-review-quote-invalid",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n'
```

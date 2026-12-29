# 規程の観点が件数・1行の上限を超えるか重複するとき、修正欄を示し、送信せず入力を保つ。

検査項目 `tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L345 maximum == 24 == contract["maximum_items"] → 24 == 24
L346 definition["uniqueItems"] is contract["unique_items"] is True → True is True
L347 definition["items"]["maxLength"] == contract["maximum_item_length"] == 200 → 200 == 200
L348 len(Rule(project="project-1", title="規程", checks=[str(i) for i in range(maximum)]).checks) == maximum → 24 == 24
期待した例外 ValidationError → 1 validation error for Rule
L351 failure.value.errors()[0]["loc"] == ("checks",) → ('checks',) == ('checks',)
期待した例外 ValidationError → 1 validation error for Rule
期待した例外 ValidationError → 1 validation error for Rule
L356 'multiline=True, required=True, line_unit="件"' in review → 'multiline=True, required=True, line_unit="件"' in 'from apis.session import ResourceUnavailable, request\nfrom components.ui import bubbles_options, button, choices, fi...lif rule["author"] != state["me"]["subject"]:\n                button("規程を承認", approve, rule["id"], style="primary")\n'
L358 "[rule-limit-focus]" in evidence and "[rule-limit-no-mutation]" in evidence → ('[rule-limit-focus]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n' and '[rule-limit-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switch
L359 "[rule-item-length-no-mutation]" in evidence and "[rule-duplicate-no-mutation]" in evidence → ('[rule-item-length-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n' and '[rule-duplicate-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ru
L361 screens["115-rule-checks-duplicate"].startswith("UI-075：") → True
```

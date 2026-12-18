# 規程の観点が上限を超えたとき、件数と修正欄を示し、送信せず入力を保つ。

検査項目 `tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L272 maximum == 24 == editor_contract()["FORM_FIELDS"]["checks"]["maximum_items"] → 24 == 24
L273 len(Rule(project="project-1", title="規程", checks=[str(i) for i in range(maximum)]).checks) == maximum → 24 == 24
L276 failure.value.errors()[0]["loc"] == ("checks",) → ('checks',) == ('checks',)
L278 'multiline=True, required=True, line_unit="件"' in review → 'multiline=True, required=True, line_unit="件"' in 'from puepy import t\nfrom session import request\nfrom ui import button, choices, field, navigate, state, value, word...lif rule["author"] != state["me"]["subject"]:\n                button("規程を承認", approve, rule["id"], style="primary")\n'
L280 "[rule-limit-focus]" in evidence and "[rule-limit-no-mutation]" in evidence → ('[rule-limit-focus]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...alProof);\n  await checkpoint("replayed",page);\n  return {verdict:await result.innerText(),proof:initialProof};\n};\n' and '[rule-limit-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switch
```

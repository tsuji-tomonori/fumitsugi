# 規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。

検査項目 `tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L377 len(buttons) == 1 → 1 == 1
L379 isinstance(button.args[1], ast.Name) and button.args[1].id == "propose" → (True and 'propose' == 'propose'
L380 {
        item.arg for item in button.keywords if isinstance(item.value, ast.Constant) and item.value.value is True
    } == {
        "validate",
        "cancel",
        "preserve_on_error",
    } → {'cancel', 'p...', 'validate'} == {'cancel', 'p...', 'validate'}
L389 assertion in evidence → '[rule-cancel-keeps-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L389 assertion in evidence → '[rule-discard-clears-only-draft]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L389 assertion in evidence → '[rule-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
```

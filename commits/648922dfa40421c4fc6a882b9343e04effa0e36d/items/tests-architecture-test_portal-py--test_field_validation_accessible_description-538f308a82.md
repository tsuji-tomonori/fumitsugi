# 共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。

検査項目 `tests/architecture/test_portal.py::test_field_validation_accessible_description`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1056 'setAttribute("aria-invalid", "true")' in names["field_description"] → 'setAttribute("aria-invalid", "true")' in 'def field_description(item, *, invalid):\n    """修正案内だけを付け外しし、既存の入力ガイドは残す。"""\n    key = field_error_id(item)\n    hi...   item.setAttribute("aria-describedby", " ".join(hints))\n    else:\n        item.removeAttribute("aria-describedby")'
L1057 'removeAttribute("aria-invalid")' in names["field_description"] → 'removeAttribute("aria-invalid")' in 'def field_description(item, *, invalid):\n    """修正案内だけを付け外しし、既存の入力ガイドは残す。"""\n    key = field_error_id(item)\n    hi...   item.setAttribute("aria-describedby", " ".join(hints))\n    else:\n        item.removeAttribute("aria-describedby")'
L1058 'getAttribute("aria-describedby")' in names["field_description"] → 'getAttribute("aria-describedby")' in 'def field_description(item, *, invalid):\n    """修正案内だけを付け外しし、既存の入力ガイドは残す。"""\n    key = field_error_id(item)\n    hi...   item.setAttribute("aria-describedby", " ".join(hints))\n    else:\n        item.removeAttribute("aria-describedby")'
L1059 "field_description(item, invalid=True)" in names["validation"] → 'field_description(item, invalid=True)' in 'def validation(container, extra=None):\n    extra = extra or {}\n    invalid = [\n        item\n        for item in c...summary.appendChild(row)\n        field_description(item, invalid=True)\n    focus_field(invalid[0])\n    return False'
L1060 "field_description(target, invalid=False)" in names["mark_dirty"] → 'field_description(target, invalid=False)' in 'def mark_dirty(event):\n    target = event.target\n    if target.matches("input,textarea,select"):\n        inline_va...rea,select"):\n        state["dirty"] = True\n        target.closest("[data-edit]").setAttribute("data-dirty", "true")'
L1062 route.count("[field-validation-a11y]") == 1 → 1 == 1
L1063 'getAttribute("aria-describedby"),"test-title-guide validation-for-title"' in route → 'getAttribute("aria-describedby"),"test-title-guide validation-for-title"' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```

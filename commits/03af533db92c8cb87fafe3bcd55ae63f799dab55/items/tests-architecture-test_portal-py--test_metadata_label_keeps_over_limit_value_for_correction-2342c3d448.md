# 管理者が項目名を直す間、入力と公開範囲を保ち、修正前は送信しない。

検査項目 `tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L131 label["required"] == ("label" in schema["required"]) → True == ('label' in ['label', 'visibility'])
L132 label["maximum"] == schema["properties"]["label"]["maxLength"] == 200 → 200 == 200
L134 'field("field-label", "項目名", item.get("label", ""), required=True, count_characters=True)' in source → 'field("field-label", "項目名", item.get("label", ""), required=True, count_characters=True)' in 'from js import window\nfrom navigation import access_detail_available, address\nfrom puepy import t\nfrom session imp...teps"])\n        auto_values(state["policy"])\n        button("全体の経路を保存", save_policy, style="primary", cancel=True)\n'
L136 "[metadata-label-keeps-value]" in scenario → '[metadata-label-keeps-value]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L137 "[metadata-label-before-request]" in scenario → '[metadata-label-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```

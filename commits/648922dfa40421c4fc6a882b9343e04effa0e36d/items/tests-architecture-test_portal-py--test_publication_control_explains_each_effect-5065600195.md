# 受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。掲載停止中は承認結果と公開履歴で停止対象の版を旧版と区別できる。通常の改訂では閲覧を続けられ、閲覧範囲の変更後は再承認で同じ版を読める。

検査項目 `tests/architecture/test_portal.py::test_publication_control_explains_each_effect`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2137 len(assignments) == 1 → 1 == 1
L2139 set(messages) == {"受付停止", "掲載停止", "受付再開", "再公開"} → {'再公開', '受付停止...受付再開', '掲載停止'} == {'再公開', '受付停止...受付再開', '掲載停止'}
L2140 len(set(messages.values())) == 4 → 4 == 4
L2141 'window.confirm(action + "を確定しますか？\\n" + PUBLICATION_CONFIRMATIONS[action])' in source → 'window.confirm(action + "を確定しますか？\\n" + PUBLICATION_CONFIRMATIONS[action])' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom actions.attachment_download import UNAVAILABLE, fetch_a...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L2143 script.count('require("./flows/publication_control110.cjs")') == 1 → 1 == 1
L2145 browser.count("[publication-intent]") == 1 → 1 == 1
L2146 browser.count("[publication-cancel]") == 1 → 1 == 1
L2147 browser.count("[intake-close-keeps-access]") == 1 → 1 == 1
L2148 browser.count("[publication-paused-badge]") == 1 → 1 == 1
L2149 browser.count("[publication-history-state]") == 1 → 1 == 1
L2150 browser.count("[revision-keeps-grant]") == 1 → 1 == 1
L2151 browser.count("[scope-needs-approval]") == 1 → 1 == 1
L2153 scenes["110-publication-paused"].startswith("PUB-048：") → True
L2154 scenes["110-revision-grant"].startswith("PUB-048：") → True
```

# 受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。

検査項目 `tests/architecture/test_portal.py::test_publication_control_explains_each_effect`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L481 len(assignments) == 1 → 1 == 1
L483 set(messages) == {"受付停止", "掲載停止", "受付再開", "再公開"} → {'再公開', '受付停止...受付再開', '掲載停止'} == {'再公開', '受付停止...受付再開', '掲載停止'}
L484 len(set(messages.values())) == 4 → 4 == 4
L485 'window.confirm(action + "を確定しますか？\\n" + PUBLICATION_CONFIRMATIONS[action])' in source → 'window.confirm(action + "を確定しますか？\\n" + PUBLICATION_CONFIRMATIONS[action])' in 'import asyncio\nimport base64\n\nfrom attachment_download import UNAVAILABLE, fetch_attachment, transfer_attachment\n...    restrictions(group, False)\n        button("保存", save_group, group, style="primary", validate=True, cancel=True)\n'
L487 script.count('require("./flows/publication_control110.cjs")') == 1 → 1 == 1
L489 browser.count("[publication-intent]") == 1 → 1 == 1
L490 browser.count("[publication-cancel]") == 1 → 1 == 1
L491 browser.count("[intake-close-keeps-access]") == 1 → 1 == 1
```

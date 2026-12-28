# 同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。

検査項目 `tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2093 driver.count('require("./flows/notice_tabs109.cjs")') == 1 → 1 == 1
L2095 case.count("[notice-tab-hides-stale]") == 1 → 1 == 1
L2096 case.count("[notice-tab-refetch]") == 1 → 1 == 1
L2097 case.count("[notice-tab-same-user]") == 1 → 1 == 1
L2098 case.count("[notice-tab-pending-retained]") == 1 → 1 == 1
L2099 case.count("[notice-tab-other-user]") == 1 → 1 == 1
L2101 scenes["109-notice-tab-read"].startswith("UI-062：") → True
```

# 同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。

検査項目 `tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L465 driver.count('require("./flows/notice_tabs109.cjs")') == 1 → 1 == 1
L467 case.count("[notice-tab-hides-stale]") == 1 → 1 == 1
L468 case.count("[notice-tab-refetch]") == 1 → 1 == 1
L469 case.count("[notice-tab-same-user]") == 1 → 1 == 1
L470 case.count("[notice-tab-pending-retained]") == 1 → 1 == 1
L471 case.count("[notice-tab-other-user]") == 1 → 1 == 1
L473 scenes["109-notice-tab-read"].startswith("UI-062：") → True
```

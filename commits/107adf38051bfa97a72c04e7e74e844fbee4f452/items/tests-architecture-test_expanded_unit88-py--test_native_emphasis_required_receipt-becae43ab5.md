# 二幅の部分強調・同版・値と実PDFの照合、旧案内分母を保った独立stageを欠測・偽観測から守る。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_emphasis_required_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 部分強調の幅別実測が不足・余剰です。
期待した例外 ValueError → 部分強調の幅別実測が不足・余剰です。
期待した例外 ValueError → 部分強調の幅別実測が不足・余剰です。
期待した例外 ValueError → 部分強調の幅別実測が不足・余剰です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の実PDF・抽出原本と幅別観測が不一致です。
期待した例外 ValueError → 部分強調の実PDF・抽出原本と幅別観測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の元文字列・表示・保存・印刷実測が不一致です。
期待した例外 ValueError → 部分強調の別幅実測を重複した版で代用できません。
期待した例外 ValueError → 部分強調の別幅実測を重複した版で代用できません。
L10262 "python -m packages.tools.ci.native_spreadsheet_browser" in source → 'python -m packages.tools.ci.native_spreadsheet_browser' in 'name: Verify\non:\n  schedule:\n    - cron: \'18 17 * * 1\'\n  push:\n    branches: [main]\n  pull_request:\n    type...ER_TEMP/pulls.json" . > "$RUNNER_TEMP/verification/merge.json"\n          bash packages/tools/ci/publish_evidence.sh\n'
L10263 jobs["native-browser"]["timeout-minutes"] == 25 → 25 == 25
L10264 "native-browser" in jobs["distribution"]["needs"] → 'native-browser' in ['distribution-core', 'native-browser']
L10265 "distribution" in jobs["reports"]["needs"] → 'distribution' in ['acceptance', 'distribution', 'scale', 'architecture', 'replay', 'references', ...]
L10266 {"native-browser", "distribution"} <= set(GATES["G4"]) → {'distribution', 'native-browser'} <= {'acceptance', 'distribution', 'distribution-capture', 'distribution-core', 'distribution-guides', 'native-browser', ...}
L10267 (
        json.loads(Path("tests/e2e/native_guide_map.json").read_text())["UI-262"]["cases"][-2:]
        == native.EMPHASIS_CASES
    ) → ['emphasis-12...emphasis-320'] == ['emphasis-12...emphasis-320']
```

# 基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_lines]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L764 any("100.00％" in row for row in coverage_report()) → True
L766 any("frontend/ covered_lines 未計測" in row for row in rows) → True
L767 "## CPython全体の追加観測（全体下限の対象外）" in rows → '## CPython全体の追加観測（全体下限の対象外）' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L772 any(f"{counts[metric]}.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → infra line: 89/100 が 90％を下回っています。
期待した例外 ValueError → infra line: 測定の分母がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/agent/src/candidates.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', 'packages/backen
L856 results["line"]["passed"] is False and results["line"]["missing"] == [9, 10] → (False is False and [9, 10] == [9, 10]
L857 results["branch"]["passed"] is True → True is True
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 網羅率の対象外ファイル: ['packages/backend/src/workflow.py']
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/build_lambda.py']
期待した例外 ValueError → 計測明細と件数が不一致: packages/tools/build_lambda.py covered_branches / num_branches
期待した例外 ValueError → 単体・専用計測の未分類ソース: packages/frontend/not_browser.py
L812 f"| `{tool}` | 0 / 1 | 分岐なし |" in rows → '| `packages/tools/unexecuted.py` | 0 / 1 | 分岐なし |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L813 f"| `{valid_frontend}` | 1 / 1 | 分岐なし |" in rows → '| `packages/frontend/src/web_app/pages/reader.py` | 1 / 1 | 分岐なし |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L814 any("ブラウザー実測を含まない" in row for row in rows) → True
L815 f"| `{tool}` | 検査・生成処理の全体観測のみ・独立単体未登録 |" in rows → '| `packages/tools/unexecuted.py` | 検査・生成処理の全体観測のみ・独立単体未登録 |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
期待した例外 ValueError → 独立単体または専用計測に未登録の正本: ['packages/tools/unexecuted.py']
L818 f"| `{valid_frontend}` | ブラウザー配布版の専用計測・CPython単体未登録 |" in rows → '| `packages/frontend/src/web_app/pages/reader.py` | ブラウザー配布版の専用計測・CPython単体未登録 |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u30d6\u30e9...a\u767b\u9332' == '\u30d6\u30e9...a\u767b\u9332'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u5c02\u7528...3\u8a08\u6e2c' == '\u5c02\u7528...3\u8a08\u6e2c'
L837 unit_scope(file, coverage_inventory(True)) == scope → 'Lambda\u30fb...9\u8a08\u6e2c' == 'Lambda\u30fb...9\u8a08\u6e2c'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u753b\u9762...8\u8a08\u6e2c' == '\u753b\u9762...8\u8a08\u6e2c'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u914d\u5e03...b\u3080\uff09' == '\u914d\u5e03...b\u3080\uff09'
L837 unit_scope(file, coverage_inventory(True)) == scope → 'Git\u691c\u6...b\u3080\uff09' == 'Git\u691c\u6...b\u3080\uff09'
L837 unit_scope(file, coverage_inventory(True)) == scope → 'Git\u691c\u6...b\u3080\uff09' == 'Git\u691c\u6...b\u3080\uff09'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u5358\u4f53...e\u5bfe\u8c61' == '\u5358\u4f53...e\u5bfe\u8c61'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u5358\u4f53...3\u8a08\u6e2c' == '\u5358\u4f53...3\u8a08\u6e2c'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u8868\u8a08...a\u767b\u9332' == '\u8868\u8a08...a\u767b\u9332'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u88fd\u54c1...a\u767b\u9332' == '\u88fd\u54c1...a\u767b\u9332'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u5358\u4f53...8\u8a08\u6e2c' == '\u5358\u4f53...8\u8a08\u6e2c'
L837 unit_scope(file, coverage_inventory(True)) == scope → '\u5358\u4f53...e\u5bfe\u8c61' == '\u5358\u4f53...e\u5bfe\u8c61'
```

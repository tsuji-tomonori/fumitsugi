# 基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_lines]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L701 any("100.00％" in row for row in coverage_report()) → True
L702 any("frontend/ covered_lines 未計測" in row for row in coverage_report()) → True
L707 any(f"{counts[metric]}.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → infra line: 89/100 が 90％を下回っています。
期待した例外 ValueError → infra line: 測定の分母がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/backend/src/event_log.py', 'packages/backend/src/reviews.py', 'packages/infra/unmeasured.py']
L760 results["line"]["passed"] is False and results["line"]["missing"] == [9, 10] → (False is False and [9, 10] == [9, 10]
L761 results["branch"]["passed"] is True → True is True
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 網羅率の対象外ファイル: ['packages/backend/src/workflow.py']
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/build_lambda.py']
期待した例外 ValueError → 計測明細と件数が不一致: packages/tools/build_lambda.py covered_branches / num_branches
L739 f"| `{tool}` | 0 / 1 | 分岐なし |" in rows → '| `packages/tools/unexecuted.py` | 0 / 1 | 分岐なし |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L740 f"| `{frontend}` | 1 / 1 | 分岐なし |" in rows → '| `packages/frontend/not_browser.py` | 1 / 1 | 分岐なし |' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L741 any("ブラウザー実測を含まない" in row for row in rows) → True
```

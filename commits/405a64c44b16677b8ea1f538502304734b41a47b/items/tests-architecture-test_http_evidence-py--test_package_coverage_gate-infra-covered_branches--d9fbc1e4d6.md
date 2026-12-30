# 基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_branches]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L768 any("100.00％" in row for row in coverage_report()) → True
L770 any("frontend/ covered_lines 未計測" in row for row in rows) → True
L771 "## ブラウザー専用ファイルのCPython観測（全体下限の対象外）" in rows → '## ブラウザー専用ファイルのCPython観測（全体下限の対象外）' in ['# パッケージ別カバレッジ', '', '| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |', '| --- | --- | ---: | ---: | ---: |', '| backend | C0（行） | 100 / 100 | 100.00％ | 90％ |', '| backend | C1（分岐） | 100 / 100 | 100.00％ | 85％ |', ...]
L772 any(row.startswith("| frontend | C0（行） | 100 / 100 |") for row in rows) → True
L773 any(row.startswith("| tools | C1（分岐） | 100 / 100 |") for row in rows) → True
L778 any(f"{counts[metric]}.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → infra branch: 84/100 が 85％を下回っています。
期待した例外 ValueError → infra branch: 測定の分母がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/agent/src/candidates.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', 'packages/backen
```

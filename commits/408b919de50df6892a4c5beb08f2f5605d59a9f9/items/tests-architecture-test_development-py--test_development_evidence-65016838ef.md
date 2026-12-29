# 検査担当者は規則と全開発検査・到達位置を相互にたどり、欠測や再生成との差異を検出できる。

検査項目 `tests/architecture/test_development.py::test_development_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L122 set(paths) == data["files"].keys() → {'.agents/ski...-commit', ...} == dict_keys(['....', 'uv.lock'])
L123 "DEV-050" in data["files"]["packages/tools/ci/portal_shards.py"] → 'DEV-050' in ['DEV-007', 'DEV-013', 'DEV-015', 'DEV-016', 'DEV-017', 'DEV-050', ...]
L124 {r["test"] for r in data["checks"].values()} >= {
        t for t in tests if t.startswith("tests/architecture/")
    } → {'packages/database/tests/test_objects.py::test_revision_objects', 'packages/frontend/tests/test_articles.py::test_art.../test_boundaries.py::test_indexed_citations', 'tests/architecture/layout/test_boundaries.py::test_layout_browser', ...} >= {'tests/architecture/layout/test_boundaries.py::test_indexed_citations', 'tests/architecture/layout/test_boundaries.py..._capacity_account_local_record', 't
L127 {k for row in data["checks"].values() for k in row["rules"]} == data["rules"].keys() → {'DEV-001', '...DEV-006', ...} == dict_keys(['D...', 'DEV-062'])
L128 data["checks"]["QA-558"]["cases"][0]["checks"] == {"assertions": [24]} → {'assertions': [24]} == {'assertions': [24]}
L130 "TS-170" in details and "[QA-558](development-done.md#qa-558)" in details → ('TS-170' in '# 開発規則\n\n対象版 abcd\u3000実行 12\u3000試行 2\n[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)\n[配布Pythonの責務・規模と個別上限](develo...E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)\u3000採用済 [DEV-037](development-rules.md#dev-037)\u3000読取、書込、確定、応答を別の同期点で観測する\n' and '[QA-558](development-done.md#qa-558)' in '# 開発規則\n\n対象版 abcd\u3000実行 12\u3000試行 2\n[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)\n[配布Pythonの
L131 "| danger | revoke |" in details and "編集専用の操作　native_grid_ui.py" in details → ('| danger | revoke |' in '# 開発規則\n\n対象版 abcd\u3000実行 12\u3000試行 2\n[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)\n[配布Pythonの責務・規模と個別上限](develo...E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)\u3000採用済 [DEV-037](development-rules.md#dev-037)\u3000読取、書込、確定、応答を別の同期点で観測する\n' and '編集専用の操作\u3000native_grid_ui.py' in '# 開発規則\n\n対象版 abcd\u3000実行 12\u3000試行 2\n[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)\n[配布
L133 "[DEV-011](development-rules.md#dev-011)" in done and "試行 2" in done → ('[DEV-011](development-rules.md#dev-011)' in '# 開発規則の完了条件\n\n対象版 abcd\u3000実行 12\u3000試行 2\n\n規則 62 件、検査 398 条件、担当工程 19 件、追跡ファイル 672 件。\n担当検査の全ケースで検査式に到達し、適用先と必須工程...V-009](development-rules.md#dev-009) [DEV-016](development-rules.md#dev-016) [DEV-060](development-rules.md#dev-060)\n' and '試行 2' in '# 開発規則の完了条件\n\n対象版 abcd\u3000実行 12\u3000試行 2\n\n規則 62 件、検査 398 条件、担当工程 19 件、追跡ファイル 672 件。\n担当検査の全ケ
期待した例外 ValueError → 生成物の差分: ['development-done.md']
期待した例外 ValueError → 開発検査の規則がありません。tests/architecture/layout/test_boundaries.py::test_indexed_citations
期待した例外 ValueError → 宣言した検査が実在しません。
期待した例外 ValueError → 担当検査の差し替えまたは未実行です。QA-558
期待した例外 ValueError → 担当検査の差し替えまたは未実行です。QA-558
期待した例外 ValueError → 検査式の未観測または参照切れです。tests/architecture/test_development.py::test_development_registry[正常例]
期待した例外 ValueError → 検査式の未観測または参照切れです。tests/architecture/test_development.py::test_development_registry[正常例]
```

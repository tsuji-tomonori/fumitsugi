# どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options0-\u78ba\u5b9a\u30b3\u30df\u30c3\u30c8\u306e\u914d\u5e03Python]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L235 command == [
                "git",
                "ls-tree",
                "-r",
                "-z",
                "--name-only",
                doc["sha"],
                "--",
                "packages/frontend/src/web_app",
            ] → ['git', 'ls-t...aaaaaaa', ...] == ['git', 'ls-t...aaaaaaa', ...]
期待した例外 ValueError → 計測対象が確定コミットの配布Pythonと一致しません。
```

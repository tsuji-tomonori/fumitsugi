# どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options2-\u53d6\u5f97\u3067\u304d\u307e\u305b\u3093]`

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
L246 command == ["git", "cat-file", "--batch=%(objecttype) %(objectsize)"] → ['git', 'cat-...(objectsize)'] == ['git', 'cat-...(objectsize)']
L247 input.decode().splitlines() == [doc["sha"] + ":" + path for path in paths] → ['aaaaaaaaaaa...workspace.py'] == ['aaaaaaaaaaa...workspace.py']
期待した例外 ValueError → 確定コミットのファイルを取得できません: packages/frontend/src/web_app/reader.py
```

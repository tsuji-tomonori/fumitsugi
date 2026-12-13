# どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options1-\u5bfe\u8c61\u306e\u30cf\u30c3\u30b7\u30e5]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L187 command == [
                "git",
                "ls-tree",
                "-r",
                "-z",
                "--name-only",
                doc["sha"],
                "--",
                "packages/frontend/src/web_app",
            ] → ['git', 'ls-t...aaaaaaa', ...] == ['git', 'ls-t...aaaaaaa', ...]
L198 command[:3] == ["git", "cat-file", "blob"] → ['git', 'cat-file', 'blob'] == ['git', 'cat-file', 'blob']
L199 command[-1] in {doc["sha"] + ":" + path for path in paths} → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py' in {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py'}
期待した例外 ValueError → 確定コミットと計測対象のハッシュが不一致です: packages/frontend/src/web_app/reader.py
```

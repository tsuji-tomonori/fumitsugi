# 集計結果に実行した局面を記録し、すでにある結果を上書きしない。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L212 command == [
                "git",
                "ls-tree",
                "-r",
                "-z",
                "--name-only",
                doc["sha"],
                "--",
                "packages/frontend/src/web_app",
            ] → ['git', 'ls-t...aaaaaaa', ...] == ['git', 'ls-t...aaaaaaa', ...]
L223 command[:3] == ["git", "cat-file", "blob"] → ['git', 'cat-file', 'blob'] == ['git', 'cat-file', 'blob']
L224 command[-1] in {doc["sha"] + ":" + path for path in paths} → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py' in {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py'}
L223 command[:3] == ["git", "cat-file", "blob"] → ['git', 'cat-file', 'blob'] == ['git', 'cat-file', 'blob']
L224 command[-1] in {doc["sha"] + ":" + path for path in paths} → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py' in {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py'}
L193 json.loads(before)["stages"] == [["閲覧", "single"]] → [['閲覧', 'single']] == [['閲覧', 'single']]
L212 command == [
                "git",
                "ls-tree",
                "-r",
                "-z",
                "--name-only",
                doc["sha"],
                "--",
                "packages/frontend/src/web_app",
            ] → ['git', 'ls-t...aaaaaaa', ...] == ['git', 'ls-t...aaaaaaa', ...]
L223 command[:3] == ["git", "cat-file", "blob"] → ['git', 'cat-file', 'blob'] == ['git', 'cat-file', 'blob']
L224 command[-1] in {doc["sha"] + ":" + path for path in paths} → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py' in {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py'}
L223 command[:3] == ["git", "cat-file", "blob"] → ['git', 'cat-file', 'blob'] == ['git', 'cat-file', 'blob']
L224 command[-1] in {doc["sha"] + ":" + path for path in paths} → 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py' in {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/reader.py', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa:packages/frontend/src/web_app/workspace.py'}
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_browser_coverage_report_c0/combined.json'
L196 dst.read_bytes() == before → b'{\n  "sha":...  }\n  }\n}\n' == b'{\n  "sha":...  }\n  }\n}\n'
```

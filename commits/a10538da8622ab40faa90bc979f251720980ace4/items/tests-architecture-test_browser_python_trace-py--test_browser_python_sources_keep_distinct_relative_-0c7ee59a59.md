# 同名の画面モジュールも配布・実行観測・網羅率で別々の相対パスを使う。

検査項目 `tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L129 files == {
        "/workspace.py": "./workspace.py",
        "/reader/parts.py": "./reader/parts.py",
        "/editor/parts.py": "./editor/parts.py",
    } → {'/editor/par...workspace.py'} == {'/workspace....tor/parts.py'}
L134 not (dest / "parts.py").exists() → not False
L136 set(names) == {"app.py", "workspace.py", *paths} → {'app.py', 'e...workspace.py'} == {'app.py', 'e...workspace.py'}
L137 names[paths[0]]["sha256"] != names[paths[1]]["sha256"] → 'c874569ccc0495b47da569da616515794a542185808dda56d296d331e75a50d8' != 'd656cb795738686eb017f5f3cf8f36522d2a4aec7c3db94ae4a828d5aca61afb'
期待した例外 ValueError → ブラウザーPythonの計測対象が配布元の正本と一致しません。
L158 source["sha"] == valid_source(measurement)["sha"] → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValueError → 計測対象のパスまたはハッシュが不正です。
L202 listed == {
        name: {"source": (SOURCE / name).as_posix(), "sha256": digest} for name, digest in hashes.items()
    } → {'app.py': {'...becfbb5f373'}} == {'app.py': {'...becfbb5f373'}}
L213 invalid.returncode == 1 and "読込設定が不一致" in invalid.stderr → (1 == 1 and '読込設定が不一致' in "配布モジュールの読込設定が不一致\n+ actual - expected\n\n  {\n    '/editor/parts.py': './editor/parts.py',\n    '/editor_contract.py'....json': './manual.json',\n    '/reader/parts.py': './reader/parts.py',\n    '/workspace.py': './workspace.py'\n  }\n\n")
L213 invalid.returncode == 1 and "読込設定が不一致" in invalid.stderr → (1 == 1 and '読込設定が不一致' in "配布モジュールの読込設定が不一致\n+ actual - expected\n\n  {\n    '/editor/parts.py': './editor/parts.py',\n    '/editor_contract.py'....json': './manual.json',\n    '/reader/parts.py': './reader/parts.py',\n    '/workspace.py': './workspace.py'\n  }\n\n")
L217 missing.returncode == 1 and "操作案内" in missing.stderr → (1 == 1 and '操作案内' in '配布先に操作案内がない\n')
L221 missing.returncode == 1 and "配布Python在庫の不一致" in missing.stderr → (1 == 1 and '配布Python在庫の不一致' in "配布Python在庫の不一致\n+ actual - expected\n\n  [\n    'app.py',\n-   'editor/parts.py',\n    'editor_contract.py',\n    'reader/parts.py',\n    'workspace.py'\n  ]\n\n")
```

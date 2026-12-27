# 相対・別名・短縮importを解決し、実際の登録以外を入口として扱わない。

検査項目 `tests/architecture/test_reachability.py::test_packaged_aliases_and_registrations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L50 {
        "packages.backend.src.worker.ignored",
        "packages.backend.src.worker.isolated",
        "packages.backend.src.worker.recursive",
        "packages.backend.src.worker.merely_decorated",
    } <= orphan → {'packages.backend.src.worker.ignored', 'packages.backend.src.worker.isolated', 'packages.backend.src.worker.merely_decorated', 'packages.backend.src.worker.recursive'} <= {'packages.backend.src.worker.ignored', 'packages.backend.src.worker.isolated', 'packages.backend.src.worker.merely_decorated', 'packages.backend.src.worker.recursive'}
L56 not {"panel.render", "packages.backend.src.worker.handle", "packages.backend.src.helper.func"} & orphan → not ({'packages.backend.src.helper.func', 'packages.backend.src.worker.handle', 'panel.render'} & {'packages.backend.src.worker.ignored', 'packages.backend.src.worker.isolated', 'packages.backend.src.worker.merely_decorated', 'packages.backend.src.worker.recursive'})
L57 cycles == set() → set() == set()
L58 not private → not set()
L59 "packages.backend.src.type_only" in unused → 'packages.backend.src.type_only' in {'packages.backend.src.type_only'}
L65 "panel.render" in orphaned → 'panel.render' in ['panel.render']
L66 ("app", "panel") in loops and ("panel", "app") in loops → (('app', 'panel') in [('app', 'panel'), ('panel', 'app')] and ('panel', 'app') in [('app', 'panel'), ('panel', 'app')])
L67 ("app", "panel._hidden") in hidden → ('app', 'panel._hidden') in [('app', 'panel._hidden')]
L68 regression(files, files | {browser + "panel.py": "\n\n" + files[browser + "panel.py"]}, entry) == [
        [],
        [],
        [],
        [],
    ] → [[], [], [], []] == [[], [], [], []]
```

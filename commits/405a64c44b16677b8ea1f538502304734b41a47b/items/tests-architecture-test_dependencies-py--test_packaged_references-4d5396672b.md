# 画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。

検査項目 `tests/architecture/test_dependencies.py::test_packaged_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L406 regression(before, before | {feature: "\n\n" + before[feature]}, {"app"}) == [[], [], [], []] → [[], [], [], []] == [[], [], [], []]
L412 {"feature.first", "feature.second"} <= set(lost) → {'feature.first', 'feature.second'} <= {'feature._hidden', 'feature.first', 'feature.second'}
L413 ("feature", "app") in cycles and ("app", "feature._hidden") in private → (('feature', 'app') in [('app', 'feature'), ('feature', 'app')] and ('app', 'feature._hidden') in [('app', 'feature._hidden')])
L414 not unused → not []
L415 regression(before, before | {entry: "pass"}, {"app"})[-1] == ["feature"] → ['feature'] == ['feature']
L432 shared_browser_paths(explicit) == {model} → {'packages/mo...rc/shared.py'} == {'packages/mo...rc/shared.py'}
L434 "packages.model.src.shared.used" not in lost → 'packages.model.src.shared.used' not in {'packages.model.src.shared.unused', 'packages.model.src.unregistered.used'}
L435 "packages.model.src.shared.unused" in lost → 'packages.model.src.shared.unused' in {'packages.model.src.shared.unused', 'packages.model.src.unregistered.used'}
L436 "packages.model.src.unregistered.used" in lost → 'packages.model.src.unregistered.used' in {'packages.model.src.shared.unused', 'packages.model.src.unregistered.used'}
L437 not cycles and not private and "packages.model.src.unregistered" in orphan → (not set() and not set() and 'packages.model.src.unregistered' in {'packages.model.src.unregistered'})
L438 model in resource_graph(explicit)[0][bridge] → 'packages/model/src/shared.py' in {'packages/model/src/shared.py'}
L440 "packages.model.src.shared.used" in analyze(modules, {"app"})[0] → 'packages.model.src.shared.used' in {'packages.model.src.shared.unused', 'packages.model.src.shared.used', 'packages.model.src.unregistered.used'}
L442 "packages.model.src.shared.used" in analyze(invalid, {"app"}, shared={model})[0] → 'packages.model.src.shared.used' in {'bridge.local', 'packages.model.src.shared.unused', 'packages.model.src.shared.used', 'packages.model.src.unregistered.used'}
L444 "packages.model.src.shared.used" in analyze(wrong, {"app"}, shared={model})[0] → 'packages.model.src.shared.used' in {'packages.model.src.shared.unused', 'packages.model.src.shared.used', 'packages.model.src.unregistered.used'}
```

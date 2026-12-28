# CDK appの実在する兄弟モジュールを両起動経路からたどり、任意のスクリプト名や不一致の別名を入口にしない。

検査項目 `tests/architecture/test_dependencies.py::test_cdk_script_import_resolution`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L403 not lost and not cycles and not private and not orphan → (not set() and not set() and not set() and not set())
L413 analyze(base, {"packages.infra.app"}) == (set(), set(), set(), set()) → (set(), set(), set(), set()) == (set(), set(), set(), set())
L420 {"packages.infra.unrelated.anything", "packages.infra.script.start"} <= inactive → {'packages.infra.script.start', 'packages.infra.unrelated.anything'} <= {'packages.infra.script.start', 'packages.infra.unrelated.anything'}
L421 {"packages.infra.unrelated", "packages.infra.script"} <= modules → {'packages.infra.script', 'packages.infra.unrelated'} <= {'packages.infra.script', 'packages.infra.unrelated'}
L425 "packages.infra.floor.deploy" in analyze(mismatch, {"packages.infra.app"})[0] → 'packages.infra.floor.deploy' in {'packages.infra.floor.check', 'packages.infra.floor.deploy'}
L427 analyze(unused_function, {"packages.infra.app"})[0] == {"packages.infra.floor.unused"} → {'packages.in...floor.unused'} == {'packages.in...floor.unused'}
L428 (
        "packages.infra.floor"
        in analyze({key: value for key, value in base.items() if key != entry}, {"packages.infra.app"})[-1]
    ) → 'packages.infra.floor' in {'packages.infra.floor'}
L433 "packages.infra.floor.deploy" in analyze(wrong_module, {"packages.infra.script"})[0] → 'packages.infra.floor.deploy' in {'packages.infra.floor.check', 'packages.infra.floor.deploy'}
```

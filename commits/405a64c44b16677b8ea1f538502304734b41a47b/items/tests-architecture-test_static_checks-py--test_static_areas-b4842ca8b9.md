# 配布と開発の各領域を両方の型検査と追加規則で調べ、例外の追加とSDKの不一致を拒否する。

検査項目 `tests/architecture/test_static_checks.py::test_static_areas`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L19 set(areas.values()) == {
        "model",
        "encoder",
        "agent",
        "backend",
        "frontend",
        "infra",
        "database",
        "tools",
        "cognito",
    } → {'agent', 'ba...rontend', ...} == {'agent', 'ba...rontend', ...}
L38 {"conftest.py", "packages/frontend/tests/test_reader_state.py"} <= tests → {'conftest.py', 'packages/frontend/tests/test_reader_state.py'} <= {'conftest.py', 'packages/database/tests/test_objects.py', 'packages/frontend/tests/test_articles.py', 'packages/frontend/tests/test_controls.py', 'packages/frontend/tests/test_reader_state.py', 'tests/__init__.py', ...}
L39 set(areas) == {p for p in files if p.startswith("packages/") and p.endswith(".py")} - tests → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L40 set(lint) == set(areas) | tests → {'conftest.py...vity.py', ...} == {'conftest.py...vity.py', ...}
L41 not set(areas) & tests → not ({'packages/agent/src/candidates.py', 'packages/agent/src/embeddings.py', 'packages/agent/src/retrieval.py', 'packages/agent/src/semantic.py', 'packages/backend/src/activity.py', 'packages/backend/src/api.py', ...} & {'conftest.py', 'packages/database/tests/test_objects.py', 'packages/frontend/tests/test_articles.py', 'packages/frontend/tests/test_controls.py', 'packages/frontend/tests/test_re
L42 len(lint) == len(set(lint)) → 542 == 542
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 静的検査の担当領域が欠落しています。
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 型の迂回です。rule.py L1
期待した例外 ValueError → 静的検査の個別抑止です。rule.py L1
期待した例外 ValueError → 静的検査の個別抑止です。rule.py L1
期待した例外 ValueError → 静的検査の個別抑止です。rule.py L1
期待した例外 ValueError → 静的検査の個別抑止です。rule.py L1
期待した例外 ValueError → 静的検査の個別抑止です。rule.py L1
L71 checks.validate_versions(tmp_path) == versions → {'mypy': '2.4... '1.0.0', ...} == {'mypy': '2.4... '1.0.0', ...}
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → 検査器・SDK・型スタブがロックまたは互換系列と異なります。
期待した例外 ValueError → 検査器・SDK・型スタブがロックまたは互換系列と異なります。
L95 paths == (lint if tool == "ruff" else sorted(areas)) → ['packages/ag.../api.py', ...] == ['packages/ag.../api.py', ...]
L96 len(controls) == 9 → 9 == 9
L97 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L95 paths == (lint if tool == "ruff" else sorted(areas)) → ['packages/ag.../api.py', ...] == ['packages/ag.../api.py', ...]
L96 len(controls) == 9 → 9 == 9
L97 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L95 paths == (lint if tool == "ruff" else sorted(areas)) → ['conftest.py...vity.py', ...] == ['conftest.py...vity.py', ...]
L96 len(controls) == 9 → 9 == 9
L97 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L101 {"B", "S307", "UP", "PT", "S608"} <= set(options[options.index("--select") + 1].split(",")) → {'B', 'PT', 'S307', 'S608', 'UP'} <= {'B', 'PT', 'S102', 'S103', 'S104', 'S108', ...}
L102 options[options.index("--ignore") + 1] == "PT018" → 'PT018' == 'PT018'
L104 settings["typeCheckingMode"] == "basic" → 'basic' == 'basic'
L105 {str((folder / path).resolve().relative_to(tmp_path)) for path in settings["strict"]} == set(
        checks.STRICT
    ) → {'packages/ba.../decision.py'} == {'packages/ba.../decision.py'}
L109 f"mypy_path = {folder / 'deployed'}" in mypy → 'mypy_path = /tmp/pytest-of-runner/pytest-0/test_static_areas0/config/deployed' in '[mypy]\nmypy_path = /tmp/pytest-of-runner/pytest-0/test_static_areas0/config/deployed\npython_version = 3.14\nexplici...ackend.src.responses.knowledge]\ndisallow_untyped_defs = True\ndisallow_untyped_calls = True\nwarn_return_any = True\n'
L112 {
        p.relative_to(folder / "deployed").as_posix()[:-4] for p in (folder / "deployed").rglob("*.pyi")
    } == set(expected_modules) → {'actions/att...oval_ui', ...} == {'actions/att...oval_ui', ...}
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ad import *\n' == 'from package...ad import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...rt import *\n' == 'from package...rt import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ai import *\n' == 'from package...ai import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...on import *\n' == 'from package...on import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...pp import *\n' == 'from package...pp import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ls import *\n' == 'from package...ls import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ts import *\n' == 'from package...ts import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ls import *\n' == 'from package...ls import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...id import *\n' == 'from package...id import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...il import *\n' == 'from package...il import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...er import *\n' == 'from package...er import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...er import *\n' == 'from package...er import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...xt import *\n' == 'from package...xt import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ew import *\n' == 'from package...ew import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ew import *\n' == 'from package...ew import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ll import *\n' == 'from package...ll import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...or import *\n' == 'from package...or import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ch import *\n' == 'from package...ch import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...rs import *\n' == 'from package...rs import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...el import *\n' == 'from package...el import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...at import *\n' == 'from package...at import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...la import *\n' == 'from package...la import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...id import *\n' == 'from package...id import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...es import *\n' == 'from package...es import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...te import *\n' == 'from package...te import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...es import *\n' == 'from package...es import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...al import *\n' == 'from package...al import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...er import *\n' == 'from package...er import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ui import *\n' == 'from package...ui import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ce import *\n' == 'from package...ce import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...or import *\n' == 'from package...or import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...on import *\n' == 'from package...on import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...es import *\n' == 'from package...es import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ts import *\n' == 'from package...ts import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...de import *\n' == 'from package...de import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...ts import *\n' == 'from package...ts import *\n'
L117 binding == f"from {path[:-3].replace('/', '.')} import *\n" → 'from package...te import *\n' == 'from package...te import *\n'
L118 all(
        flag + " = True" in mypy
        for flag in (
            "check_untyped_defs",
            "disallow_any_explicit",
            "disallow_untyped_defs",
            "disallow_untyped_calls",
            "warn_return_any",
        )
    ) → True
L128 all(path[:-3].replace("/", ".") in mypy for path in checks.STRICT) → True
L131 (
        "uv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json"
        in run
    ) → 'uv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json' in '\n\nuv sync --locked --all-groups\nuv run --locked python -m packages.tools.ci.requirements\npython packages/tools/ci...ion\n\nuv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json\n\n'
L135 all(
        c in run for c in ("ruff check .", "mypy --strict", "pyright packages", "ty check", "type_detection")
    ) → True
L138 any(s.get("env", {}).get("STATIC_PRODUCER_REQUIRED") == "1" for s in jobs["reports"]["steps"]) → True
L139 any(
        'static-analysis.json --check-attempt "$PRODUCER_ATTEMPT"' in s.get("run", "")
        for s in jobs["reports"]["steps"]
    ) → True
```

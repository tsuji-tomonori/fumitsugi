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
L30 set(areas) == {p for p in files if p.startswith("packages/") and p.endswith(".py")} → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L31 set(lint) == set(areas) | {p for p in files if p.startswith("tests/") and p.endswith(".py")} → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L32 len(lint) == len(set(lint)) → 380 == 380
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
L61 checks.validate_versions(tmp_path) == versions → {'mypy': '2.4... '1.0.0', ...} == {'mypy': '2.4... '1.0.0', ...}
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → Ruffの既存規則または対象範囲の変更です。
期待した例外 ValueError → 検査器・SDK・型スタブがロックまたは互換系列と異なります。
期待した例外 ValueError → 検査器・SDK・型スタブがロックまたは互換系列と異なります。
L85 paths == (lint if tool == "ruff" else sorted(areas)) → ['packages/ag.../api.py', ...] == ['packages/ag.../api.py', ...]
L86 len(controls) == 9 → 9 == 9
L87 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L85 paths == (lint if tool == "ruff" else sorted(areas)) → ['packages/ag.../api.py', ...] == ['packages/ag.../api.py', ...]
L86 len(controls) == 9 → 9 == 9
L87 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L85 paths == (lint if tool == "ruff" else sorted(areas)) → ['packages/ag.../api.py', ...] == ['packages/ag.../api.py', ...]
L86 len(controls) == 9 → 9 == 9
L87 all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        ) → True
L91 {"B", "S307", "UP", "PT", "S608"} <= set(options[options.index("--select") + 1].split(",")) → {'B', 'PT', 'S307', 'S608', 'UP'} <= {'B', 'PT', 'S102', 'S103', 'S104', 'S108', ...}
L92 options[options.index("--ignore") + 1] == "PT018" → 'PT018' == 'PT018'
L94 settings["typeCheckingMode"] == "basic" → 'basic' == 'basic'
L95 {str((folder / path).resolve().relative_to(tmp_path)) for path in settings["strict"]} == set(
        checks.STRICT
    ) → {'packages/ba.../decision.py'} == {'packages/ba.../decision.py'}
L99 all(
        flag + " = True" in mypy
        for flag in (
            "check_untyped_defs",
            "disallow_any_explicit",
            "disallow_untyped_defs",
            "disallow_untyped_calls",
            "warn_return_any",
        )
    ) → True
L109 all(path[:-3].replace("/", ".") in mypy for path in checks.STRICT) → True
L112 (
        "uv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json"
        in run
    ) → 'uv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json' in '\n\nuv sync --locked --all-groups\nuv run --locked python -m packages.tools.ci.requirements\npython packages/tools/ci...ion\n\nuv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json\n\n'
L116 all(
        c in run for c in ("ruff check .", "mypy --strict", "pyright packages", "ty check", "type_detection")
    ) → True
L119 any(s.get("env", {}).get("STATIC_PRODUCER_REQUIRED") == "1" for s in jobs["reports"]["steps"]) → True
L120 any(
        'static-analysis.json --check-attempt "$PRODUCER_ATTEMPT"' in s.get("run", "")
        for s in jobs["reports"]["steps"]
    ) → True
```

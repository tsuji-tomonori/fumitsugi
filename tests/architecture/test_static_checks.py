import json
import subprocess
from copy import deepcopy
from pathlib import Path

import yaml

from packages.tools.ci import static_checks as checks
from packages.tools.ci import static_receipt as receipt
from packages.tools.ci.artifact_source import report_sources

ROOT = Path.cwd()


def test_static_areas(tmp_path, expected_error, monkeypatch):
    """配布と開発の各領域を両方の型検査と追加規則で調べ、例外の追加とSDKの不一致を拒否する。"""
    files = receipt.tracked("HEAD")
    areas, lint = checks.scope(files)
    assert set(areas.values()) == {
        "model",
        "encoder",
        "agent",
        "backend",
        "frontend",
        "infra",
        "database",
        "tools",
        "cognito",
    }
    tests = {
        p
        for p in files
        if p.endswith(".py")
        and (
            p == "conftest.py" or p.startswith("tests/") or len(Path(p).parts) > 3 and Path(p).parts[2] == "tests"
        )
    }
    assert {"conftest.py", "packages/frontend/tests/test_reader_state.py"} <= tests
    assert set(areas) == {p for p in files if p.startswith("packages/") and p.endswith(".py")} - tests
    assert set(lint) == set(areas) | tests
    assert not set(areas) & tests
    assert len(lint) == len(set(lint))
    for missing in ("infra", "encoder", "cognito", "tools", "agent"):
        with expected_error(ValueError, match="担当領域"):
            checks.scope([p for p in lint if areas.get(p) != missing])
    with expected_error(ValueError, match="担当領域"):
        checks.scope([p for p in lint if p != "packages/model/src/decision.py"])
    checks.review("def add(x: int) -> int:\n    return x + 2\n", "rule.py")
    for defect in (
        "from typing import Any as Escape",
        "x: typing.Any",
        "x: Any",
        "from typing import cast",
        "x = typing.cast(float, None)",
        "def f(x: 'list[Any]'): return x",
        "def f() -> 'Any': return None",
        "x = 1 # type: ignore[arg-type]",
        "x = 1 # noqa: F841 # 動的に使用",
        "# pyright: ignore",
        "# mypy: ignore-errors",
        "# ruff: noqa",
    ):
        with expected_error(ValueError, match="rule.py L1"):
            checks.review(defect, "rule.py")
    config = (ROOT / "pyproject.toml").read_text()
    lock = (ROOT / "uv.lock").read_text()
    (tmp_path / "uv.lock").write_text(lock)
    (tmp_path / "pyproject.toml").write_text(config)
    versions = checks.validate_versions(tmp_path, installed=False)
    monkeypatch.setattr(checks, "version", versions.__getitem__)
    assert checks.validate_versions(tmp_path) == versions
    for changed in (
        config.replace('"I"]', '"I", "A"]'),
        config.replace('"py314"', '"py313"'),
        config.replace("line-length = 115", 'extend = "other.toml"'),
        config.replace("line-length = 115", "line-length = 220"),
        config.replace('"dist", "cdk.out"', '"dist", "packages", "cdk.out"'),
    ):
        (tmp_path / "pyproject.toml").write_text(changed)
        with expected_error(ValueError, match="Ruff"):
            checks.validate_versions(tmp_path)
    (tmp_path / "pyproject.toml").write_text(config)
    monkeypatch.setattr(checks, "version", lambda key: "2.1.4" if key == "boto3" else versions[key])
    with expected_error(ValueError, match="固定|ロック"):
        checks.validate_versions(tmp_path)
    installed = 'name = "boto3"\nversion = "' + versions["boto3"] + '"'
    (tmp_path / "uv.lock").write_text(lock.replace(installed, 'name = "boto3"\nversion = "2.1.4"'))
    with expected_error(ValueError, match="互換系列"):
        checks.validate_versions(tmp_path)
    folder = tmp_path / "config"
    folder.mkdir()
    plan = checks.plan(tmp_path, areas, lint, folder)
    for tool in ("mypy", "pyright", "ruff"):
        options, paths, controls = plan[tool]
        assert paths == (lint if tool == "ruff" else sorted(areas))
        assert len(controls) == 9
        assert all(
            (tmp_path / file).read_text() == (checks.LINT_PROBE if tool == "ruff" else checks.PROBE)
            for file in controls
        )
    assert {"B", "S307", "UP", "PT", "S608"} <= set(options[options.index("--select") + 1].split(","))
    assert options[options.index("--ignore") + 1] == "PT018"
    settings = json.loads((folder / "pyright.json").read_text())
    assert settings["typeCheckingMode"] == "basic"
    assert {str((folder / path).resolve().relative_to(tmp_path)) for path in settings["strict"]} == set(
        checks.STRICT
    )
    mypy = (folder / "mypy.ini").read_text()
    assert f"mypy_path = {folder / 'deployed'}" in mypy
    browser = "packages/frontend/src/web_app/"
    expected_modules = {p.removeprefix(browser)[:-3]: p for p in areas if p.startswith(browser)}
    assert {
        p.relative_to(folder / "deployed").as_posix()[:-4] for p in (folder / "deployed").rglob("*.pyi")
    } == set(expected_modules)
    for module, path in expected_modules.items():
        binding = (folder / "deployed" / (module + ".pyi")).read_text()
        assert binding == f"from {path[:-3].replace('/', '.')} import *\n"
    assert all(
        flag + " = True" in mypy
        for flag in (
            "check_untyped_defs",
            "disallow_any_explicit",
            "disallow_untyped_defs",
            "disallow_untyped_calls",
            "warn_return_any",
        )
    )
    assert all(path[:-3].replace("/", ".") in mypy for path in checks.STRICT)
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    run = "\n".join(s.get("run", "") for s in jobs["quality"]["steps"])
    assert (
        "uv run --locked --all-groups python -m packages.tools.ci.static_receipt build/evidence/static-analysis.json"
        in run
    )
    assert all(
        c in run for c in ("ruff check .", "mypy --strict", "pyright packages", "ty check", "type_detection")
    )
    assert any(s.get("env", {}).get("STATIC_PRODUCER_REQUIRED") == "1" for s in jobs["reports"]["steps"])
    assert any(
        'static-analysis.json --check-attempt "$PRODUCER_ATTEMPT"' in s.get("run", "")
        for s in jobs["reports"]["steps"]
    )


def test_static_diagnostics(tmp_path, expected_error, monkeypatch):
    """検査器の実出力と診断位置を照合し、正常例の誤検出・対照の見逃し・対象欠落を拒否する。"""
    sample = tmp_path / "lint_backend.py"
    sample.write_text(checks.LINT_PROBE)
    src = tmp_path / "src.py"
    src.write_text("from typing import List\n")
    job = checks.plan(tmp_path, {"src.py": "backend"}, [src.name], tmp_path)["ruff"]
    result = checks.inspect(tmp_path, "ruff", job)
    assert result["files"] == [src.name]
    assert result["probes"] == {
        "lint_backend": [[1, "UP035"], [6, "B006"], [9, "UP006"], [13, "S307"], [16, "PT009"]]
    }
    assert result["diagnostics"][0][0:3] == ["src.py", 1, "UP035"]
    sample.write_text(checks.LINT_PROBE.replace("eval(text)", "str(text)"))
    with expected_error(ValueError, match="検出漏れ"):
        checks.inspect(tmp_path, "ruff", job)
    sample.write_text(checks.LINT_PROBE.replace("return value + 1", "return eval('1')"))
    with expected_error(ValueError, match="正常例"):
        checks.inspect(tmp_path, "ruff", job)
    valid = {"severity": "error", "file": str(src), "line": 1, "code": "arg-type", "message": "wrong"}
    mypy = json.dumps(valid) + "\n" + json.dumps(valid | {"severity": "note"})
    logs = "LOG: Found source: BuildSource(path='src.py', module='src')"
    assert list(checks.diagnostics(tmp_path, "mypy", (mypy, logs), [src.name])) == [
        ("src.py", 1, "arg-type", "wrong")
    ]
    with expected_error(ValueError, match="mypyの対象"):
        list(checks.diagnostics(tmp_path, "mypy", (mypy, logs + logs), [src.name]))
    item = valid | {"range": {"start": {"line": 0}}, "rule": "reportCallIssue"}
    pyright = json.dumps(
        {"summary": {"filesAnalyzed": 1}, "generalDiagnostics": [item, item | {"severity": "warning"}]}
    )
    assert list(checks.diagnostics(tmp_path, "pyright", (pyright, ""), [src.name])) == [
        ("src.py", 1, "reportCallIssue", "wrong")
    ]
    for files, warning in (([src.name], "config"), ([], "")):
        with expected_error(ValueError, match="Pyright"):
            list(checks.diagnostics(tmp_path, "pyright", (pyright, warning), files))
    paths = receipt.tracked("HEAD")
    intercepted = []

    def invalid(command, **options):
        intercepted.append(options)
        return subprocess.CompletedProcess(command, 2, "", "bad configuration")

    monkeypatch.setenv("MYPYPATH", "wrong")
    monkeypatch.setattr(subprocess, "run", invalid)
    with expected_error(ValueError, match="status=2"):
        checks.execute(tmp_path, "mypy", [])
    assert intercepted[0]["timeout"] == 600
    assert "MYPYPATH" not in intercepted[0]["env"]
    monkeypatch.setattr(checks, "execute", lambda *args: ("", ""))
    with expected_error(ValueError, match="Ruffの対象"):
        checks.inspect(tmp_path, "ruff", job)
    monkeypatch.setattr(checks, "diagnostics", lambda *args: [("other.py", 1, "attr", "bad")])
    with expected_error(ValueError, match="診断位置"):
        checks.inspect(tmp_path, "pyright", ([], [src.name], []))
    monkeypatch.setattr(checks, "inspect", lambda root, tool, plan: plan[1])
    area, files = checks.scope(paths)
    assert checks.measure(tmp_path, paths) == {"ruff": files, "mypy": sorted(area), "pyright": sorted(area)}
    assert not list(tmp_path.glob("static_probe_*"))


def controls(root, paths):
    areas, files = checks.scope(paths)
    return {
        tool: {
            "files": files if tool == "ruff" else sorted(areas),
            "probes": {
                ("lint_" if tool == "ruff" else "types_") + role: [
                    [line, sorted(codes)[0]] for line, codes in checks.EXPECTED[tool].items()
                ]
                for role in areas.values()
            },
            "diagnostics": [[checks.STRICT[0], 1, "old", "1" * 64]],
        }
        for tool in checks.TOOLS
    }


def test_static_record(tmp_path, expected_error, monkeypatch, capsys):
    """同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。"""
    areas, _ = checks.scope(receipt.tracked("HEAD"))
    paths = sorted(
        set(checks.STRICT) | {next(p for p, r in areas.items() if r == area) for area in areas.values()}
    )
    source = {"sha": "HEAD", "run": "test"}
    target = tmp_path / receipt.RECORD
    monkeypatch.setattr(checks, "REFERENCE", "HEAD")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    monkeypatch.setattr(receipt, "identity", lambda: source)
    monkeypatch.setattr(receipt, "tracked", lambda ref: paths)
    versions = checks.validate_versions(ROOT, installed=False)
    monkeypatch.setattr(checks, "version", versions.__getitem__)
    monkeypatch.setattr(checks, "measure", controls)
    receipt.main([str(target)])
    output = capsys.readouterr().out
    assert all(name in output for name in ("mypy", "pyright", "ruff"))
    receipt.main([str(target), "--check-attempt", "2"])
    with expected_error(ValueError, match="生成元試行"):
        receipt.main([str(target), "--check-attempt", "3"])
    original = receipt.load(target)
    assert original["files"] == {name: checks.sha(Path(name).read_text()) for name in paths}
    assert original["after"] == original["before"]
    receipt.write(tmp_path, {"attempt": 2, "source": source})
    article = (tmp_path / "static-analysis.md").read_text()
    assert all(name in article for name in (*paths, "mypy", "Pyright", "Ruff", "ty", "PT018"))
    with expected_error(ValueError, match="未来"):
        receipt.write(tmp_path, {"attempt": 1, "source": source})
    for changed in (
        {"source": source | {"run": "another"}},
        {"attempt": 1},
        {"baseline": "another"},
        {"extra": 0},
        {"attempt": True},
    ):
        with expected_error(ValueError, match="実行・対象版"):
            receipt.validate(original | changed, source, 2)
    with expected_error(ValueError, match="変更されています"):
        receipt.validate(original | {"files": {}}, source, 2)
    for key in ("tools", "versions", "files"):
        changed = original | {key: {}}
        changed["digest"] = receipt.digest({k: v for k, v in changed.items() if k != "digest"})
        with expected_error(ValueError, match="対象ファイル"):
            receipt.validate(changed, source, 2)
    before = receipt.inspect_measurements(original["before"], paths)
    assert receipt.compare(before, before) is None
    from collections import Counter

    first = "packages/frontend/src/web_app/example.py"
    second = first.replace("example.py", "pages/example.py")
    other = second.replace("pages/", "actions/")
    moves = receipt.browser_moves({first, "packages/backend/src/example.py"}, {second})
    assert moves == {first: second}
    assert not receipt.browser_moves({first}, {first, second})
    assert not receipt.browser_moves({first}, {second, other})
    assert not receipt.browser_moves({first, second}, {second})
    baseline = {"mypy": Counter([(first, "code", "point")])}
    current = {"mypy": Counter([(second, "code", "point")])}
    assert receipt.compare(baseline, current, moves) is None
    for code, word in (("extra", "point"), ("code", "other")):
        with expected_error(ValueError, match="追加された"):
            receipt.compare(baseline, {"mypy": Counter([(second, code, word)])}, moves)
    with expected_error(ValueError, match="追加された"):
        receipt.compare(baseline, current, {})
    for tool in checks.TOOLS:
        for field, value in ((0, paths[-1]), (2, "new"), (3, "2" * 64)):
            data = deepcopy(original["after"])
            data[tool]["diagnostics"][0][field] = value
            with expected_error(ValueError, match="追加された"):
                receipt.compare(before, receipt.inspect_measurements(data, paths))
        data = deepcopy(original["after"])
        data[tool]["diagnostics"].append(data[tool]["diagnostics"][0])
        with expected_error(ValueError, match="追加された"):
            receipt.compare(before, receipt.inspect_measurements(data, paths))
        for field, value in ((0, "other.py"), (1, 0), (1, True), (2, ""), (3, "v")):
            data = deepcopy(original["after"])
            data[tool]["diagnostics"][0][field] = value
            with expected_error(ValueError, match="診断位置"):
                receipt.inspect_measurements(data, paths)
        data = deepcopy(original["after"])
        data[tool]["files"].pop()
        with expected_error(ValueError, match="対象の欠落"):
            receipt.inspect_measurements(data, paths)
        data = deepcopy(original["after"])
        sample = next(iter(data[tool]["probes"].values()))
        sample[0][1] = "other"
        with expected_error(ValueError, match="検出した"):
            receipt.inspect_measurements(data, paths)
        sample.pop()
        with expected_error(ValueError, match="検出した"):
            receipt.inspect_measurements(data, paths)
        data[tool]["probes"].popitem()
        with expected_error(ValueError, match="対象の欠落"):
            receipt.inspect_measurements(data, paths)
        del data[tool]
        with expected_error(ValueError, match="実行原本"):
            receipt.inspect_measurements(data, paths)
    link = tmp_path / paths[0]
    link.parent.mkdir(parents=True)
    link.symlink_to(ROOT / paths[0])
    with expected_error(ValueError, match="リンク"):
        receipt.input_hashes(tmp_path, paths)
    jobs = {
        name: {"result": "success", "outputs": {"artifact": str(i), "attempt": "1", "digest": f"{i:064x}"}}
        for i, name in enumerate(
            ("architecture", "references", "acceptance", "distribution", "scale", "replay", "quality"), 1
        )
    }
    metadata = report_sources(jobs, 1, require_static=True)
    assert set(metadata["jobs"]) == {"acceptance", "distribution", "scale"}
    assert metadata["static_analysis"] == jobs["quality"]["outputs"]
    with expected_error(ValueError, match="静的解析の過去試行"):
        report_sources(jobs, 2, require_static=True)
    del jobs["quality"]
    with expected_error(ValueError, match="静的解析の生成元"):
        report_sources(jobs, 1, require_static=True)

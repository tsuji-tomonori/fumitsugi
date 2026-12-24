import json
from hashlib import sha256

import pytest

from packages.tools.ci.browser_runs import PORTS
from packages.tools.ci.browser_trace import SOURCE, BrowserTrace, check_report, inventory, summary, traced_app


@pytest.fixture
def trace(tmp_path):
    root = tmp_path / SOURCE
    root.mkdir(parents=True)
    for name in ("app.py", "workspace.py"):
        (root / name).write_text("def start():\n    return 1\n")
    sources = inventory(tmp_path)
    hashes = {name: row["sha256"] for name, row in sources.items()}
    source = {"sha": "a" * 40, "run": "fixture"}
    stages = {
        stage: {
            "source": source.copy(),
            "stage": stage,
            "port": port,
            "injections": 2,
            "errors": 0,
            "versions": ["3.12.7"],
            "arcs": {name: [[-1, 2], [2, -1]] for name in sources},
        }
        for stage, port in PORTS.items()
    }
    return (
        tmp_path,
        source,
        hashes,
        {
            "format": "chromium-pyodide-line-transitions-v1",
            "source": source,
            "inventory": sources,
            "stages": stages,
        },
    )


def test_browser_python_trace_rejects_stale_or_incomplete_measurements(trace):
    """画面の計測は同じ版・全工程の実行明細だけを受け入れ、空や別版を拒否する。"""
    root, source, hashes, report = trace
    check_report(report, source, root, hashes, PORTS)
    rejected = (
        ("stage_missing", lambda r: r["stages"].pop("demo")),
        ("stage_no_app", lambda r: r["stages"]["portal"]["arcs"].pop("app.py")),
        ("stage_wrong_sha", lambda r: r["stages"]["intake"]["source"].update(sha="b" * 40)),
        ("stage_bundle_error", lambda r: r["stages"]["lifecycle"].update(errors=1)),
        ("stage_runtime", lambda r: r["stages"]["intake"].update(versions=["3.14.10"])),
        ("stage_duplicate_arc", lambda r: r["stages"]["demo"]["arcs"]["app.py"].append([-1, 2])),
        ("stage_non_source_arc", lambda r: r["stages"]["demo"]["arcs"]["app.py"].append([2, 99])),
        ("stage_bool_arc", lambda r: r["stages"]["demo"]["arcs"]["app.py"].append([2, True])),
    )
    for title, change in rejected:
        candidate = json.loads(json.dumps(report))
        change(candidate)
        with pytest.raises(ValueError, match="ブラウザーPython"):
            check_report(candidate, source, root, hashes, PORTS)
        assert candidate != report, title
    with pytest.raises(ValueError, match="配布元の正本"):
        check_report(report, source, root, hashes | {"app.py": "b" * 64}, PORTS)


def test_browser_python_trace_keeps_source_and_runtime_separate(trace, monkeypatch):
    """4工程の計測を独立に記録し、生成物や空の計測を合格に混ぜない。"""
    root, source, _, report = trace
    monkeypatch.chdir(root)
    dist = root / "packages/frontend/dist"
    dist.mkdir(parents=True)
    for name in report["inventory"]:
        (dist / name).write_bytes((root / SOURCE / name).read_bytes())
    (dist / "editor_contract.py").write_text("GENERATED = True\n")
    bootstrap = root / "tests/e2e/browser_trace.py"
    bootstrap.parent.mkdir(parents=True)
    bootstrap.write_text("def trace_start(names):\n    assert names == ['app.py', 'workspace.py']\n")
    original = (dist / "app.py").read_bytes()
    expected = report["inventory"]["app.py"]["sha256"]
    compiled = traced_app(expected)
    namespace = {}
    exec(compile(compiled, "test-fixture-browser-trace", "exec"), namespace)
    assert namespace["start"]() == 1 and (dist / "app.py").read_bytes() == original
    with pytest.raises(ValueError, match="入口と正本"):
        traced_app("0" * 64)
    raw = root / "raw"
    raw.mkdir()
    recorder = BrowserTrace(raw, source, PORTS)
    for stage, row in report["stages"].items():
        env = recorder.environment(stage, {"NODE_OPTIONS": "--no-warnings"})
        spec = json.loads(env["FUMITSUGI_E2E_TRACE"])
        assert spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage]
        assert env["NODE_OPTIONS"].startswith("--no-warnings --require=")
        assert "editor_contract.py" not in spec["inventory"]
        (raw / (stage + ".json")).write_text(json.dumps(row))
    target = root / "evidence" / "browser-python-trace.json"
    recorder.write(target)
    assert json.loads(target.read_text()) == report
    assert "| portal | 3.12.7 | 2/2 | 4 |" in summary(report)
    assert "C0/C1" in summary(report)
    (raw / "demo.json").unlink()
    with pytest.raises(FileNotFoundError):
        recorder.write(target)
    (dist / "app.py").write_text("different = True\n")
    with pytest.raises(ValueError, match="テスト配布物が正本と一致しません"):
        BrowserTrace(raw, source, PORTS)


def test_browser_python_sources_keep_distinct_relative_paths(trace, expected_error):
    """同名の画面モジュールも配布・実行観測・網羅率で別々の相対パスを使う。"""
    from pathlib import Path
    from shutil import copyfile
    from subprocess import run

    from packages.tools.build_frontend import DIST, copy_python_sources
    from packages.tools.ci.browser_coverage import HARNESS, LOCK, WHEEL_NAMES
    from packages.tools.testing.frontend_coverage_report import valid_source

    root, source, _, report = trace
    paths = ("reader/parts.py", "editor/parts.py")
    for value, name in enumerate(paths, start=2):
        path = root / SOURCE / name
        path.parent.mkdir()
        path.write_text(f"def step():\n    return {value}\n")
    dest = root / DIST
    files = copy_python_sources(dest, root)
    assert files == {
        "/workspace.py": "./workspace.py",
        "/reader/parts.py": "./reader/parts.py",
        "/editor/parts.py": "./editor/parts.py",
    }
    assert not (dest / "parts.py").exists()
    names = inventory(root)
    assert set(names) == {"app.py", "workspace.py", *paths}
    assert names[paths[0]]["sha256"] != names[paths[1]]["sha256"]
    hashes = {name: row["sha256"] for name, row in names.items()}
    report["inventory"] = names
    report["stages"]["portal"]["arcs"].update({name: [[-1, 2], [2, -1]] for name in paths})
    check_report(report, source, root, hashes, PORTS)
    flattened_hashes = hashes.copy()
    flattened_hashes["parts.py"] = flattened_hashes.pop(paths[1])
    with expected_error(ValueError, match="配布元の正本"):
        check_report(report, source, root, flattened_hashes, PORTS)
    measurement = {
        "trace_schema": 2,
        "standard_build_unchanged": True,
        "external_browser_requests": 0,
        "sha": source["sha"],
        "distribution": "b" * 64,
        "browser": "Chromium",
        "source_inventory": {
            name: {"source": (SOURCE / name).as_posix(), "sha256": hashes[name]} for name in paths
        },
        "excluded": {},
    }
    assert source["sha"] == valid_source(measurement)["sha"]
    row = measurement["source_inventory"].pop(paths[1])
    measurement["source_inventory"]["parts.py"] = row
    with expected_error(ValueError, match="計測対象のパス"):
        valid_source(measurement)

    public = root / "packages/frontend/public"
    public.mkdir(parents=True)
    for name in ("index.html", "ui.css"):
        (public / name).write_text(name)
        copyfile(public / name, dest / name)
    (dest / "vendor/puepy").mkdir(parents=True)
    lock = dest / LOCK
    lock.parent.mkdir(parents=True)
    lock.write_text(
        json.dumps({"packages": {name: {"file_name": name + ".whl", "sha256": "c" * 64} for name in WHEEL_NAMES}})
    )
    (dest / "editor_contract.py").write_text("GENERATED = True\n")
    (dest / "pyscript.json").write_text(
        json.dumps(
            {
                "interpreter": "/vendor/pyodide/pyodide.mjs",
                "files": files | {"/editor_contract.py": "./editor_contract.py"},
            }
        )
    )
    for command in (
        ("init", "-q"),
        ("add", "packages/frontend/src", "packages/frontend/public"),
        (
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-qm",
            "fixture",
        ),
    ):
        run(["git", *command], cwd=root, check=True, capture_output=True)
    script = Path(HARNESS).resolve()
    arguments = ["node", str(script), "--check-inventory"]
    ready = run(arguments, cwd=root, check=True, capture_output=True, text=True)
    listed = json.loads(ready.stdout)
    assert listed == {
        name: {"source": (SOURCE / name).as_posix(), "sha256": digest} for name, digest in hashes.items()
    }
    (dest / paths[1]).unlink()
    missing = run(arguments, cwd=root, check=False, capture_output=True, text=True)
    assert missing.returncode == 1 and "配布Python在庫の不一致" in missing.stderr


def test_browser_formula_uses_exact_shared_source(trace, expected_error):
    """APIとブラウザーで単一の副作用なし数式正本を使い、偽の同名コピーを拒否する。"""
    from packages.tools.build_frontend import (
        DIST,
        SHARED_CHART,
        SHARED_DISPLAY,
        SHARED_EXPORT,
        SHARED_FORMULA,
        SHARED_FUNCTIONS,
        SHARED_IMPORT,
        SHARED_LAYOUT,
        SHARED_LIMITS,
        SHARED_PIVOT,
        SHARED_RULES,
        SHARED_TABLES,
        SHARED_WORKBOOK,
        copy_python_sources,
    )

    root, _, _, _ = trace
    (root / SOURCE / "native_formula.py").write_text("import spreadsheet_formula\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    formula = root / SHARED_FORMULA
    formula.parent.mkdir(parents=True)
    formula.write_text("value = 42\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_FUNCTIONS).write_text("value = 43\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_TABLES).write_text("value = 44\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_PIVOT).write_text("value = 45\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_CHART).write_text("value = 46\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_DISPLAY).write_text("value = 47\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_RULES).write_text("value = 48\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_LAYOUT).write_text("value = 49\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_WORKBOOK).write_text("value = 50\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_IMPORT).write_text("value = 51\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_EXPORT).write_text("value = 52\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)
    (root / SHARED_LIMITS).write_text("value = 53\n")
    files = copy_python_sources(root / DIST, root)
    assert files["/spreadsheet_limits.py"] == "./spreadsheet_limits.py"
    assert files["/spreadsheet_export.py"] == "./spreadsheet_export.py"
    assert files["/spreadsheet_import.py"] == "./spreadsheet_import.py"
    assert files["/spreadsheet_layout.py"] == "./spreadsheet_layout.py"
    assert files["/spreadsheet_workbook.py"] == "./spreadsheet_workbook.py"
    assert files["/spreadsheet_rules.py"] == "./spreadsheet_rules.py"
    assert files["/spreadsheet_display.py"] == "./spreadsheet_display.py"
    assert files["/spreadsheet_chart.py"] == "./spreadsheet_chart.py"
    assert files["/spreadsheet_pivot.py"] == "./spreadsheet_pivot.py"
    assert files["/spreadsheet_formula.py"] == "./spreadsheet_formula.py"
    assert files["/spreadsheet_functions.py"] == "./spreadsheet_functions.py"
    assert files["/spreadsheet_data_table.py"] == "./spreadsheet_data_table.py"
    assert (root / DIST / formula.name).read_bytes() == formula.read_bytes()
    assert inventory(root)[formula.name]["sha256"] == sha256(formula.read_bytes()).hexdigest()
    (root / SOURCE / formula.name).write_text("value = 0\n")
    with expected_error(ValueError):
        copy_python_sources(root / DIST, root)

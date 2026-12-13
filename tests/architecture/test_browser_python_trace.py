import json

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

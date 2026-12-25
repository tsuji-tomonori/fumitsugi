"""ブラウザー専用カバレッジ正規化器のホスト境界を独立単体で検査する。"""


def test_frontend_coverage_boot_independent_unit(tmp_path, monkeypatch, expected_error):
    """正常の配布一覧と実位置正規化、別位置・欠測・再開finallyをCPython host境界で確認する。"""
    import hashlib
    import json
    import runpy
    import sys
    import types
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import patch

    import coverage

    root = tmp_path
    source = root / "app.py"
    source.write_text("from pathlib import Path\nPath('executed').write_text('fixture')\n")
    names = root / "_coverage_sources.json"
    names.write_text(json.dumps(["missing.py"]))
    monkeypatch.chdir(root)
    monkeypatch.setenv("COVERAGE_CORE", "pytrace")
    calls = []
    js = types.ModuleType("js")
    js.window = SimpleNamespace()
    pyodide = types.ModuleType("pyodide")
    ffi = types.ModuleType("pyodide.ffi")
    ffi.create_proxy = lambda callback: callback
    mode = "normal"
    rows = {
        "files": {
            "app.py": {
                "executed_lines": [1, 99],
                "missing_lines": [2],
                "executed_branches": [[1, 2], [1, 99], [11, 12]],
                "missing_branches": [[1, -1]],
                "summary": {"num_statements": 2, "covered_lines": 1, "num_branches": 2, "covered_branches": 1},
            }
        }
    }

    class Data:
        def measured_files(self):
            if mode == "outside":
                return {str(root / "foreign.py")}
            return set() if mode == "missing" else {str(source)}

        def arcs(self, name):
            return [(1, 2)] if name.endswith(".py") else []

        def has_arcs(self):
            return mode != "no_arcs"

        def touch_files(self, values):
            assert values == [str(source)]
            calls.append("touch")

    class Recorder:
        def __init__(self, **kwargs):
            assert kwargs == {"branch": True, "include": [str(source)], "data_file": None, "config_file": False}

        def start(self):
            calls.append("start")

        def stop(self):
            calls.append("stop")

        def get_data(self):
            return Data()

        def _analyze(self, filename):
            assert filename == str(source)
            return SimpleNamespace(
                statements={1, 2},
                excluded={99},
                branch_stats=lambda: {1: (2, 1)},
                arc_possibilities=lambda: [(1, 2), (1, -1), (1, 99), (11, 12)],
            )

        def json_report(self, outfile):
            assert outfile == "_poc_browser_coverage.json"
            Path(outfile).write_text(json.dumps(rows))

    monkeypatch.setattr(coverage, "Coverage", Recorder)
    package = "packages.tools.testing.frontend_coverage_boot"
    with patch.dict(sys.modules, {"js": js, "pyodide": pyodide, "pyodide.ffi": ffi}):
        with expected_error(RuntimeError, match="inventory"):
            runpy.run_module(package, run_name="__main__")
        names.write_text(json.dumps(["app.py"]))
        module = runpy.run_module(package, run_name="__main__")
    assert (root / "executed").read_text() == "fixture"
    assert calls == ["start"]
    actual = json.loads(js.window.fumiCoverageReport())
    assert actual["source_hashes"] == {"app.py": hashlib.sha256(source.read_bytes()).hexdigest()}
    assert actual["measured_before_touch"] == ["app.py"]
    assert actual["platform"] == sys.platform and actual["trace_core"] == "pytrace"
    file = actual["coverage"]["files"]["app.py"]
    assert file["executed_lines"] == [1] and file["executed_branches"] == [[1, 2]]
    assert file["missing_lines"] == [2] and file["missing_branches"] == [[1, -1]]
    assert calls == ["start", "stop", "touch", "start"]
    for mode in ("missing", "no_arcs", "outside"):
        calls.clear()
        with expected_error(RuntimeError, match="missing browser measurement|escaped source inventory"):
            js.window.fumiCoverageReport()
        assert calls == ["stop", "start"]
    mode = "normal"
    for key in ("num_statements", "covered_lines", "num_branches", "covered_branches"):
        rows["files"]["app.py"]["summary"][key] += 1
        with expected_error(RuntimeError, match="positions"):
            js.window.fumiCoverageReport()
        assert calls[-1] == "start"
        rows["files"]["app.py"]["summary"][key] -= 1
    for key in ("missing_lines", "missing_branches"):
        previous = rows["files"]["app.py"][key]
        rows["files"]["app.py"][key] = []
        with expected_error(RuntimeError, match="positions"):
            js.window.fumiCoverageReport()
        rows["files"]["app.py"][key] = previous
    assert callable(module["normalize_points"]) and callable(module["measure"])
    assert json.loads(js.window.fumiCoverageReport())["coverage"] == actual["coverage"]

"""独立した変異実行器の合成正常・異常の証跡。"""


def test_mutation_runner_independent_unit(tmp_path, monkeypatch, expected_error, capsys):
    """変異実行器は新しい隔離コピーの正常→指定assert失敗を実pytestで観測し、別失敗・欠測を拒否する。"""
    import json
    from pathlib import Path

    from packages.tools.ci import registry
    from packages.tools.testing import mutation

    root = tmp_path / "source"
    original = root / "packages/backend/src/counter.py"
    for package in ("backend", "model", "agent", "database", "frontend"):
        (root / "packages" / package / "src").mkdir(parents=True)
    (root / "packages/tools").mkdir()
    (root / "packages/tools/source.py").write_text("X = 1\n")
    shared = root / "packages/frontend/src/fixture_shared.py"
    shared.write_text("EXPECTED = 2\n")
    original.write_text("VALUE = 2\n")
    tests = root / "tests"
    tests.mkdir()
    actual = tests / "test_demo.py"
    actual.write_text(
        "from pathlib import Path\n"
        "from packages.frontend.src.fixture_shared import EXPECTED\n"
        "from packages.tools.source import X\n"
        "def test_counter(record_property):\n"
        '    record_property("nodeid", "tests/test_demo.py::test_counter")\n'
        '    assert EXPECTED == 2 and X == 1, "隔離先の画面・検査器依存を保持する"\n'
        '    assert Path("packages/backend/src/counter.py").read_text() == "VALUE = 2\\n", "値は2"\n'
    )
    monkeypatch.chdir(root)
    node = "tests/test_demo.py::test_counter"
    monkeypatch.setattr(registry, "catalog", lambda: {"QA": {"conditions": {"QA-114": "test_counter"}}})
    case = ("QA-114", "backend/src/counter.py", "VALUE = 2", "VALUE = 3", "demo", "値は2")
    monkeypatch.setattr(mutation, "CASES", [case])
    mutation.main()
    assert original.read_text() == "VALUE = 2\n"
    assert shared.read_text() == "EXPECTED = 2\n"
    report = root / "build/evidence/mutations.json"
    [receipt] = json.loads(report.read_text())
    assert receipt["condition"] == "QA-114" and receipt["node"] == node
    assert receipt["baseline"] == "成功" and receipt["mutation"] == "検出"
    assert receipt["comparison"] == {"issue": 97, "case": node, "observation": "値は2", "preserved": 0}
    assert receipt["fixture_scores"]["観測点照合"]["false_accept"] == 0
    assert "検出 QA-114" in capsys.readouterr().out
    # Actual separate command: wrong reason must not count a failed case as a detection.
    with expected_error(RuntimeError, match="期待した検査式"):
        mutation.check(root, node, "値は3")
    original.write_text("VALUE = 3\n")
    with expected_error(RuntimeError, match="変更前"):
        mutation.check(root, node)
    mutation.check(root, node, "値は2")
    with expected_error(RuntimeError, match="受入テストの不一致|実行件数"):
        mutation.check(root, "tests/test_demo.py::missing")
    original.write_text("VALUE = 2\nVALUE = 2\n")
    with expected_error(ValueError, match="一意"):
        mutation.main()
    assert json.loads(report.read_text()) == [receipt]
    assert Path("packages/tools/source.py").read_text() == "X = 1\n"
    # 画面の共有純処理が欠落した隔離コピーは、変異結果を生成せず拒否する。
    original.write_text("VALUE = 2\n")
    hidden = shared.parent.with_name("missing-src")
    shared.parent.rename(hidden)
    try:
        with expected_error(FileNotFoundError, match="frontend/src"):
            mutation.main()
    finally:
        hidden.rename(shared.parent)
    assert json.loads(report.read_text()) == [receipt]
    assert shared.read_text() == "EXPECTED = 2\n"

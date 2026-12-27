"""到達性検査器の配布入口と成果物の独立単体検査。"""


def test_reachability_inventory_independent_unit(tmp_path, monkeypatch, expected_error):
    """実Gitの同版資材・型import分離・配布源・欠落と改変の拒否を照合する。"""
    import ast
    import json
    import subprocess
    import sys
    from pathlib import Path

    from packages.tools.ci import reachability as reach

    model = "packages/model/src/shared.py"
    builder = "packages/tools/build_frontend.py"
    source = 'SHARED = Path("packages/model/src/shared.py")\nSHARED_MODELS = (SHARED,)\n'
    assert reach.shared_browser_paths({builder: source, model: "def f(): pass"}) == {model}
    assert reach.shared_browser_paths({builder: "pass"}) == set()
    for value in ("SHARED_MODELS = MISSING", "SHARED_MODELS = (MISSING,)"):
        with expected_error(ValueError, match="解決"):
            reach.shared_browser_paths({builder: value, model: "pass"})
    for value in (
        source.replace("(SHARED,)", "(SHARED, SHARED)"),
        source.replace("packages/model/src/shared.py", "packages/backend/src/shared.py"),
        source.replace("packages/model/src/shared.py", "packages/model/src/missing.py"),
    ):
        with expected_error(ValueError, match="欠落または重複"):
            reach.shared_browser_paths({builder: value, model: "pass"})
    with expected_error(ValueError, match="欠落または衝突"):
        reach.graph({model: "pass", "packages/frontend/src/web_app/shared.py": "pass"}, shared={model})
    tree = ast.parse(
        "from typing import TYPE_CHECKING as checking\n"
        "if checking:\n import type_only\nelse:\n import runtime\n"
        "def local():\n import lazy\n"
    )
    refs = list(reach.runtime_imports(tree, {"checking": "typing.TYPE_CHECKING"}, module_scope=True))
    assert [ast.unparse(ref) for ref in refs] == ["from typing import TYPE_CHECKING as checking", "import runtime"]
    assert [ast.unparse(ref) for ref in reach.runtime_imports(tree, {"checking": "typing.TYPE_CHECKING"})][
        -1
    ] == "import lazy"
    assert (
        reach.cdk_script_imports(
            ast.parse("if __package__:\n import wrong\nelse:\n import wrong\n"), "packages.infra.app"
        )
        == []
    )
    assert reach.asset("packages/demo/__init__.py") is False
    paths = {
        ".github/workflows/deploy.yml": "on: push\njobs:\n  demo:\n    steps:\n    - run: cat verified-source/packages/file.json\n",
        "packages/file.json": "{}",
        "tests/test_uses.py": 'from pathlib import Path\nPath("packages/tools") / "config.json"\n',
        "tests/conftest.py": "pass",
        "packages/tools/config.json": "{}",
        "packages/tools/cli.py": "pass",
        "packages/tools/cli.py.lock": "fixture",
        "packages/tools/pyproject.toml": "fixture",
        "packages/tools/uv.lock": "fixture",
        "packages/frontend/public/asset.png": None,
    }
    edges, roots = reach.resource_graph(paths)
    assert roots["tests/conftest.py"] == "pytestのfixture登録"
    assert "packages/file.json" in edges[".github/workflows/deploy.yml"]
    assert "packages/tools/config.json" in edges["tests/test_uses.py"]
    assert edges["packages/tools/cli.py"] == {"packages/tools/cli.py.lock"}
    assert edges["packages/tools/pyproject.toml"] == {"packages/tools/uv.lock"}
    assert "packages/frontend/public/asset.png" in reach.asset_analysis(paths)[0]
    assert "packages/frontend/public/index.html" not in reach.asset_analysis(paths)[1]

    root = tmp_path / "checkout"
    root.mkdir()

    def git(*args):
        return subprocess.check_output(
            [
                "git",
                "-c",
                "user.name=fixture",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "core.hooksPath=/dev/null",
                *args,
            ],
            cwd=root,
            encoding="utf-8",
        )

    git("init", "-q")
    for path, value in (
        (
            "packages/backend/src/api.py",
            "@app.get('/api/example')\ndef handler(): pass\ndef for_test_only(): pass",
        ),
        ("tests/test_fixture.py", "from packages.backend.src.api import for_test_only"),
    ):
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(value)
    (root / "binary.data").write_bytes(b"\xff")
    git("add", ".")
    git("commit", "-qm", "source")
    sha = git("rev-parse", "HEAD").strip()
    assert reach.snapshot(sha, git)["binary.data"] is None
    producer = {"repository": "fixture/repo", "sha": sha, "run": "42", "pr": None, "event": "push"}
    with expected_error(ValueError, match="証跡元"):
        reach.create_report(None, git, producer | {"sha": "bad"}, 1)
    with expected_error(ValueError, match="試行"):
        reach.create_report(None, git, producer, 0)
    with expected_error(ValueError, match="証跡元"):
        reach.create_report(None, git, None, 1)
    path = tmp_path / "receipt/reachability.json"
    report = reach.check(sha, git, path, producer=producer, attempt=1)
    assert report["test_only_references"]["packages.backend.src.api.for_test_only"] == ["tests/test_fixture.py"]
    assert all(row["new"] == [] for row in report["checks"].values())
    assert reach.verify_saved(path, git, sha, producer, 1)["source"] == sha
    link = path.with_name("symlink")
    link.symlink_to(path)
    with expected_error(ValueError, match="欠落・余剰"):
        reach.verify_saved(link, git, sha, producer, 1)
    link.unlink()
    monkeypatch.chdir(root)
    monkeypatch.setenv("VERIFIED_COMMIT", sha)
    monkeypatch.setenv("GITHUB_REPOSITORY", "fixture/repo")
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("PR_BASE", sha)
    monkeypatch.delenv("GITHUB_EVENT_PATH", raising=False)
    monkeypatch.delenv("PR_NUMBER", raising=False)
    # Real identity function used by the CLI, not a substituted proof.
    from packages.tools.ci.provenance import identity

    producer = identity()
    reach.check(sha, git, path, producer=producer, attempt=1)
    child = subprocess.run(
        [sys.executable, "-m", "packages.tools.ci.reachability", str(path), "--check-attempt", "1"],
        env=__import__("os").environ | {"PYTHONPATH": str(Path(reach.__file__).resolve().parents[3])},
        capture_output=True,
        text=True,
        check=False,
    )
    assert child.returncode == 0, child.stderr
    assert json.loads(path.read_text())["producer"] == producer

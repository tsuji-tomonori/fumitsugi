"""配布入口に基づくコード・資材の到達性と差分証跡を照合する。"""

import json

from packages.tools.ci.reachability import analyze, asset_analysis, check, evidence, regression, verify_saved


def test_packaged_aliases_and_registrations():
    """相対・別名・短縮importを解決し、実際の登録以外を入口として扱わない。"""
    root = "packages/backend/src/"
    browser = "packages/frontend/src/web_app/"
    files = {
        root + "api.py": """
from . import worker as current
from .worker import dispatch as run
from typing import TYPE_CHECKING as checking
if checking:
    from . import type_only

@app.get("/api/item")
def route():
    current.handle()
    run()
""",
        root + "worker.py": """
from .helper import func as helper
def handle(): helper()
def dispatch(): pass
def ignored(): pass
def isolated(): recursive()
def recursive(): isolated()
@decorate
def merely_decorated(): pass
label = "packages.backend.src.worker.ignored"
""",
        root + "helper.py": "def func(): pass",
        root + "type_only.py": "from . import api",
        browser + "app.py": """
from packages.frontend.src.web_app import panel as p
@app.page()
class Portal:
    def populate(self): p.render()
""",
        browser + "panel.py": "def render(): pass",
    }
    entry = {"app", "packages.backend.src.api"}
    orphan, cycles, private, unused = analyze(files, entry)
    assert {
        "packages.backend.src.worker.ignored",
        "packages.backend.src.worker.isolated",
        "packages.backend.src.worker.recursive",
        "packages.backend.src.worker.merely_decorated",
    } <= orphan
    assert not {"panel.render", "packages.backend.src.worker.handle", "packages.backend.src.helper.func"} & orphan
    assert cycles == set(), cycles
    assert not private
    assert "packages.backend.src.type_only" in unused
    revised = files | {
        browser + "panel.py": "from app import Portal\ndef render(): pass\ndef _hidden(): pass",
        browser + "app.py": files[browser + "app.py"].replace("p.render()", "p._hidden()"),
    }
    orphaned, loops, hidden, _unused = regression(files, revised, entry)
    assert "panel.render" in orphaned
    assert ("app", "panel") in loops and ("panel", "app") in loops
    assert ("app", "panel._hidden") in hidden
    assert regression(files, files | {browser + "panel.py": "\n\n" + files[browser + "panel.py"]}, entry) == [
        [],
        [],
        [],
        [],
    ]


def test_asset_entry_references():
    """CI・Gitフック・HTML/CSS・Nodeの参照を追い、入口を外した資材と未利用画像を検出する。"""
    files = {
        "packages/frontend/public/index.html": '<link href="/ui.css" rel="stylesheet"><script src="/app.py"></script>',
        "packages/frontend/public/ui.css": '.panel{background:url("./image.png")}',
        "packages/frontend/public/image.png": None,
        "packages/frontend/src/web_app/app.py": "pass",
        ".github/workflows/demo.yml": "on: workflow_dispatch\njobs:\n  build:\n    steps:\n      - run: node tests/e2e/portal.cjs\n      - run: npm ci --prefix tests/formal/cedar\n      - uses: ./.github/workflows/reusable.yml",
        ".github/workflows/reusable.yml": "on: workflow_call\njobs:\n  unit:\n    steps:\n      - run: python -m packages.tools.sample",
        "packages/tools/sample.py": "pass",
        ".githooks/pre-commit": "#!/bin/sh\n.githooks/scan-secrets",
        ".githooks/scan-secrets": 'root=$(git rev-parse --show-toplevel)\nconfig="$root/.githooks/secrets.config"',
        ".githooks/secrets.config": "rule = sample",
        "tests/e2e/portal.cjs": 'const flow = require("./flows/normal.cjs");',
        "tests/e2e/flows/normal.cjs": "module.exports = () => 1;",
        "tests/formal/cedar/package.json": "{}",
        "tests/formal/cedar/package-lock.json": "{}",
        "tests/test_sample.py": 'from pathlib import Path\nFIXTURE = Path("tests/fixture.json")',
        "tests/fixture.json": "{}",
    }
    missing, roots = asset_analysis(files)
    assert not missing, missing
    assert roots[".github/workflows/demo.yml"] == "GitHub Actionsの直接トリガー"
    assert ".github/workflows/reusable.yml" not in roots
    change = files | {
        "packages/frontend/public/ui.css": "/* image.png */ .panel { color: red; }",
        "packages/frontend/public/unused.png": None,
        "tests/e2e/portal.cjs": "// require('./flows/normal.cjs')",
        "tests/e2e/flows/unused.cjs": "module.exports = () => 2;",
        ".github/workflows/uninvoked.yml": "on: workflow_call\njobs: {}",
    }
    missing, _roots = asset_analysis(change)
    assert missing == {
        "packages/frontend/public/image.png",
        "packages/frontend/public/unused.png",
        "tests/e2e/flows/normal.cjs",
        "tests/e2e/flows/unused.cjs",
        ".github/workflows/uninvoked.yml",
    }


def test_reachability_same_source_report(tmp_path, expected_error):
    """同一SHAの比較結果と失敗根拠を保存し、未比較の棚卸しを差分合格と混同しない。"""
    base = {
        "packages/frontend/src/web_app/app.py": "from panel import show\nshow()",
        "packages/frontend/src/web_app/panel.py": "def show(): pass",
        "packages/infra/app.py": 'function("Worker", "packages.backend.src.worker.handler")',
        "packages/backend/src/worker.py": "def handler(): pass",
    }
    changed = base | {
        "packages/frontend/src/web_app/app.py": "pass",
        "packages/infra/app.py": 'function("Worker", "packages.backend.src.worker.missing")',
        "packages/frontend/public/new.png": None,
    }
    commits = {"old-sha": base, "new-sha": changed}

    def git(command, *args):
        if command == "rev-parse":
            return "new-sha" if args[0] == "HEAD" else args[0]
        assert command in {"show", "ls-tree"}
        if command == "ls-tree":
            return "\n".join(commits[args[-1]])
        revision, path = args[0].split(":", 1)
        return commits[revision][path]

    path = tmp_path / "reachability.json"
    with expected_error(ValueError, match="未解決登録"):
        check("old-sha", git, path)
    report = json.loads(path.read_text())
    assert (report["source"], report["base"], report["comparison"]) == ("new-sha", "old-sha", "PR差分")
    assert report["checks"]["未到達資材"]["new"] == ["packages/frontend/public/new.png"]
    assert report["checks"]["未解決登録"]["new"] == ["packages.backend.src.worker.missing"]
    assert "panel.show" in report["checks"]["孤立定義"]["new"]
    check(None, git, path)
    report = json.loads(path.read_text())
    assert report["base"] is None and report["checks"]["孤立定義"]["new"] is None
    moved = base | {"packages/frontend/src/web_app/panel.py": "\n\ndef show(): pass"}
    clean = evidence(base, moved, "old-sha", "moved-sha")
    assert all(row["new"] == [] for row in clean["checks"].values())
    commits["new-sha"] = moved
    producer = {"repository": "sample/repo", "sha": "new-sha", "run": "8", "pr": "1", "event": "pull_request"}
    check("old-sha", git, path, producer=producer, attempt=1)
    original = json.loads(path.read_text())
    assert verify_saved(path, git, "old-sha", producer, 1) == original
    for edited in (
        original | {"source": "wrong"},
        original | {"attempt": 2},
        original | {"producer": producer | {"run": "9"}},
        original | {"base": "new-sha"},
        original | {"checks": original["checks"] | {"孤立定義": {"base": [], "current": [], "new": None}}},
    ):
        path.write_text(json.dumps(edited))
        with expected_error(ValueError, match="独立再計算"):
            verify_saved(path, git, "old-sha", producer, 1)
    path.write_text(json.dumps(original))
    with expected_error(ValueError, match="独立再計算"):
        verify_saved(path, git, "old-sha", producer, 2)
    extra = tmp_path / "unexpected.json"
    extra.write_text("{}")
    with expected_error(ValueError, match="余剰"):
        verify_saved(path, git, "old-sha", producer, 1)
    extra.unlink()

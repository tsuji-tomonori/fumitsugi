"""起動・検証・配備の案内と実行元を照合する。"""

import json
import os
import runpy
import shlex
import signal
import subprocess
import sys
from pathlib import Path
from unittest.mock import MagicMock

import yaml

from packages.tools.ci import developer_guide as guide
from packages.tools.ci import entrypoints as entries
from packages.tools.ci.registry import catalog
from packages.tools.testing import local_portal

ROOT = entries.ROOT
TASKS = "Taskfile.yml"
DEPLOY = ".github/workflows/deploy.yml"


def test_developer_procedures(tmp_path, expected_error, monkeypatch):
    """全受入条件の個別実行とCIの実入口を生成し、古い手順や書換え・登録漏れを拒否する。"""
    first = guide.outputs(ROOT)
    assert first["README.md"] == (ROOT / "README.md").read_text()
    data = json.loads(first["entry-points.json"])
    assert set(data["tasks"]) == set(yaml.safe_load(Path(TASKS).read_text())["tasks"])
    assert data["tasks"]["verify"]["requires"] == ["lint", "docs:check"]
    check = data["workflows"][".github/workflows/check.yml"]
    assert set(check["events"]) == {"pull_request", "push", "schedule"}
    assert check["secrets"] == ["GITHUB_TOKEN"] and "GH_TOKEN" in check["env"]
    assert data["workflows"][DEPLOY]["vars"] == ["AWS_DEPLOY_ROLE_ARN", "AWS_REGION"]
    assert {item["path"] for item in check["jobs"]["architecture-tests"]} >= {
        "packages/tools/ci/architecture_matrix.py",
        "pytest",
    }
    assert {"path": "packages/tools/ci/developer_guide.py", "options": ["--check"]} in check["jobs"]["quality"]
    rows = first["developer-guide.md"]
    for path in (
        "packages/tools/testing/failure_delivery.py",
        "packages/tools/testing/synthetic_lifecycle.py",
        "packages/tools/ci/archive_storage.py",
        "packages/tools/ci/publish_evidence.sh",
        "packages/tools/ci/readback.sh",
    ):
        assert path in rows
    assert (
        sum(
            entry["path"] == "packages/tools/ci/archive_storage.py"
            for job in data["workflows"][DEPLOY]["jobs"].values()
            for entry in job
        )
        == 2
    )
    assert "task serve" in rows and local_portal.ADDRESS in rows and "(repository-layout.md)" in rows
    assert "(infrastructure.md)" not in rows and "(infrastructure.md)" in guide.render(data, True)
    names = {key: name for goal in catalog().values() for key, name in goal["conditions"].items() if name}
    assert set(data["tests"]) == set(names)
    for key, cmd in data["tests"].items():
        *args, node = shlex.split(cmd)
        assert args == ["uv", "run", "--locked", "--all-groups", "python", "-m", "pytest", "-q"]
        assert node.endswith("::" + names[key]) and cmd in rows
    with monkeypatch.context() as cli:
        cli.chdir(tmp_path)
        cli.setattr(sys, "argv", ["developer_guide", "--check"])
        runpy.run_path(guide.__file__, run_name="__main__")
    monkeypatch.setattr(guide, "outputs", lambda root, infra: first)
    out = tmp_path / "docs"
    guide.materialize(tmp_path, out, write=True)
    layout = out / "repository-layout.md"
    layout.write_text("# 配置")
    (out / "completion.md").write_text("# 完成の定義")
    guide.materialize(tmp_path, out, check=True)
    for target in [tmp_path / "README.md", out / "entry-points.json", out / "developer-guide.md"]:
        previous = target.read_bytes()
        target.write_text("task old")
        with expected_error(ValueError, match="生成結果"):
            guide.materialize(tmp_path, out, check=True)
        target.write_bytes(previous)
    layout.unlink()
    with expected_error(ValueError, match="参照先"):
        guide.materialize(tmp_path, out, check=True)
    layout.write_text("# 配置")
    (out / "developer-guide.md").unlink()
    with expected_error(ValueError, match="生成結果"):
        guide.materialize(tmp_path, out, check=True)
    (out / "entry-points.json").unlink()
    (out / "README.md").write_text("[手順](developer-guide.md)")
    with expected_error(ValueError, match="生成結果"):
        guide.materialize(tmp_path, out, check=True)
    monkeypatch.setattr(guide, "SUITES", {"test_a.py", "test_b.py"})
    for f in guide.SUITES:
        (tmp_path / f).write_text('def test_developer_procedures():\n    """旧手順を拒否する。"""\n')
    with expected_error(ValueError, match="重複"):
        guide.individual(tmp_path)
    (tmp_path / "test_ a.py").write_text((tmp_path / "test_a.py").read_text())
    monkeypatch.setattr(guide, "SUITES", {"test_ a.py"})
    with expected_error(ValueError, match="パス"):
        guide.individual(tmp_path)
    monkeypatch.setattr(guide, "SUITES", {"test_a.py"})
    with expected_error(ValueError, match="未登録"):
        guide.individual(tmp_path)


def test_procedure_targets(tmp_path, expected_error):
    """手順の壊れた相対リンク、削除タスクや循環、存在しない実行先と引数を拒否する。"""
    index = tmp_path / "README.md"
    doc = tmp_path / "docs/one.md"
    doc.parent.mkdir()
    doc.write_text("[先頭](../README.md#top)")
    index.write_text(
        "# Top\n## One\n[例](docs/one.md) [サイト](https://example.invalid/) [章](#one)\n[一]: docs/one.md"
    )
    files = {"README.md", "docs/one.md"}
    entries.check_links(tmp_path, files)
    index.write_text(
        "# Top\n## [One](docs/one.md)\n[章](#one)\n````text\n```\n[例](missing.md)\n````\n`[例](old.md)`"
    )
    entries.check_links(tmp_path, files)
    index.write_text("```text\n## Example\n```\n[例](#example)")
    with expected_error(ValueError, match="見出し"):
        entries.check_links(tmp_path, files)
    for dest in ("removed.md", "../outside", "%2e%2e/README.md", "#removed"):
        index.write_text(f"[参照]({dest})")
        with expected_error(ValueError):
            entries.check_links(tmp_path, files)
    doc.unlink()
    index.write_text("[参照](docs/one.md)")
    with expected_error(ValueError, match="ありません"):
        entries.check_links(tmp_path, files)
    app = tmp_path / "app.py"
    app.write_text("def example(): return 3")
    with expected_error(ValueError, match="実行入口"):
        entries.commands(tmp_path, {"app.py"}, "python -m app")
    app.write_text('if __name__ == "__main__":\n    parser.add_argument("--current")\n')
    assert entries.commands(tmp_path, {"app.py"}, "python -m app --current") == [
        {"path": "app.py", "options": ["--current"]}
    ]
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests/test_local.py").write_text("def test_present(): pass")
    for cmd in [
        "uv run --locked removed.py",
        'helper="$PWD/verified-source/removed.py"\npython "$helper" verify .',
        'python "$helper" verify .',
        "bash ../verified-source/removed.sh",
        "pytest -q tests/missing",
        "pytest -q tests/test_local.py::test_removed",
        "python -m pytest -p removed.plugin",
        "python -m app --removed",
        "python -m removed",
        "node removed.cjs",
        "pytest --missing",
    ]:
        with expected_error(ValueError):
            entries.commands(tmp_path, {"app.py", "tests/test_local.py"}, cmd)
    with expected_error(ValueError, match="名前付き"):
        entries.definition("- old")
    source = (ROOT / TASKS).read_text()
    (tmp_path / "packages").symlink_to(ROOT / "packages")
    files = entries.tracked(ROOT)
    (tmp_path / TASKS).write_text(source)
    assert entries.tasks(tmp_path, files) == entries.tasks(ROOT, files)
    for before, after in (
        ("  serve:", "  previous:"),
        ("task: lint", "task: undefined\n      - task: lint"),
        ("task: lint", "task: verify\n      - task: lint"),
        ("task: lint", "task: setup"),
        ("uv sync --locked --all-groups", "uv sync"),
        ("ruff format --check .", "ruff format ."),
        ("python -m packages.tools.build_frontend", "python -m packages.tools.verify"),
        ("--write", "--check"),
        ("--check']", "--missing']"),
        ("uv run --locked --all-groups python -m packages.tools.testing.local_portal", "echo old"),
    ):
        (tmp_path / TASKS).write_text(source.replace(before, after))
        with expected_error(ValueError):
            entries.tasks(tmp_path, files)


def test_procedure_secrecy(tmp_path, expected_error, monkeypatch):
    """環境変数と秘密情報は名前だけを列挙し、認証値の直書きや配備先の変更を拒否する。"""
    secret = "private" + "-fixture"
    ref = "$" + "{{ secrets.DEPLOY_TOKEN }}"
    values = entries.bindings(ref, {"MESSAGE": secret, "API_TOKEN": ref})
    assert values == {"env": ["API_TOKEN", "MESSAGE"], "secrets": ["DEPLOY_TOKEN"], "vars": []}
    assert secret not in json.dumps(values)
    for source, env in [
        ("", {"API_TOKEN": secret}),
        ("export TOKEN=" + secret, {}),
        ("", {"PRIVATE_KEY": secret}),
        ("", {"BAD KEY": secret}),
    ]:
        with expected_error(ValueError):
            entries.bindings(source, env)
    path = tmp_path / DEPLOY
    path.parent.mkdir(parents=True)
    config = """on:
  push:
    branches: [main]
jobs:
  deploy:
    environment: main
    env:
      AWS_REGION: ${{ vars.AWS_REGION }}
      AWS_DEPLOY_ROLE_ARN: ${{ vars.AWS_DEPLOY_ROLE_ARN }}
    steps:
      - run: echo ok
"""
    path.write_text(config)
    assert entries.workflows(tmp_path, {DEPLOY})[DEPLOY]["events"] == ["push"]
    for old, new in (("deploy:", "bad key:"), ("push:", "unsupported:"), ("[main]", "[develop]")):
        path.write_text(config.replace(old, new))
        with expected_error(ValueError):
            entries.workflows(tmp_path, {DEPLOY})
    path.write_text(config.replace("vars.AWS_REGION", "vars.OTHER"))
    monkeypatch.setattr(entries, "tracked", lambda root: {DEPLOY})
    monkeypatch.setattr(entries, "tasks", lambda root, files: {})
    with expected_error(ValueError, match="配備条件"):
        entries.inventory(tmp_path)


def test_local_portal_isolation(monkeypatch, expected_error):
    """ローカル起動で合成用サーバーに認証値と外部の保存先を渡さず、終了時に一時データを消去する。"""
    sessions = []
    server = MagicMock()
    server.wait.side_effect = [0, KeyboardInterrupt(), 1]
    server.__enter__.return_value = server

    def simulate(command, env, start_new_session):
        assert command == [sys.executable, "-m", "tests.e2e.server"] and start_new_session
        assert set(env) == {"HOME", "PATH", "WIKI_DB", "WIKI_OBJECTS", "AWS_EC2_METADATA_DISABLED"}
        assert env["AWS_EC2_METADATA_DISABLED"] == "true" and env["PATH"] == os.defpath
        folder = Path(env["HOME"])
        assert folder.is_dir() and Path(env["WIKI_DB"]).parent == Path(env["WIKI_OBJECTS"]).parent == folder
        Path(env["WIKI_DB"]).write_text("fixture")
        sessions.append(folder)
        return server

    monkeypatch.setenv("DSQL_HOST", "unavailable.invalid")
    monkeypatch.setenv("WIKI_DB", "external.sqlite")
    monkeypatch.setattr(local_portal.subprocess, "Popen", simulate)
    local_portal.run()
    with monkeypatch.context() as cli:
        cli.setattr(signal, "signal", MagicMock())
        runpy.run_path(local_portal.__file__, run_name="__main__")
        assert signal.signal.call_args.args == (signal.SIGTERM, signal.default_int_handler)
    assert server.terminate.call_count == 1
    with expected_error(subprocess.CalledProcessError):
        local_portal.run()
    assert len(set(sessions)) == 3 and all(not root.exists() for root in sessions)

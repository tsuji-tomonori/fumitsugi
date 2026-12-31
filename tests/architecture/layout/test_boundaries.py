import json
import os
import subprocess
import sys
import tarfile
from pathlib import Path
from types import SimpleNamespace

import pytest

from packages.backend.src import api, native_evidence
from packages.backend.src.apis import profiles
from packages.backend.src.core import citations
from packages.tools.ci import history_impact, python_policy

BEFORE = "6dcd071c38cc80036306e4e521e541584585632b"


def replay(checkout, folder, graph, native):
    folder.mkdir()
    env = {k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT") if k in os.environ}
    env.update(
        WIKI_DB=str(folder / "data.sqlite"),
        WIKI_OBJECTS=str(folder / "objects"),
        AWS_EC2_METADATA_DISABLED="true",
        FUMITSUGI_APPROVAL_GRAPH_ENABLED=str(int(graph)),
        FUMITSUGI_NATIVE_SPREADSHEETS=str(int(native)),
    )
    completed = subprocess.run(
        [sys.executable, "-I", str(Path(__file__).with_name("http_replay.py").resolve()), str(folder)],
        cwd=checkout,
        env=env,
        text=True,
        capture_output=True,
        timeout=120,
    )
    if completed.returncode:
        raise ValueError("構成変更の前後の実行に失敗。" + completed.stderr[-800:])
    return json.loads(completed.stdout.splitlines()[-1])


@pytest.mark.parametrize(("graph", "native"), [(False, False), (False, True), (True, False), (True, True)])
def test_layout_http(tmp_path, monkeypatch, expected_error, graph, native):
    """並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。"""
    archive = tmp_path / "previous.tar"
    subprocess.run(["git", "archive", "-o", str(archive), BEFORE, "packages", "deploy"], check=True)
    previous = tmp_path / "before"
    with tarfile.open(archive) as files:
        files.extractall(previous, filter="data")
    old = replay(previous, tmp_path / "old-db", graph, native)
    new = replay(Path.cwd(), tmp_path / "new-db", graph, native)
    from copy import deepcopy

    assert new["schema"] == api.app.openapi()
    baseline = deepcopy(new["schema"])
    addition = "/api/documents/{key}/office"
    assert set(baseline["paths"].pop(addition)) == {"post"}
    schemas = baseline["components"]["schemas"]
    for name in ("OfficeCommand", "OfficeBinding", "OfficeSource", "OfficeChange", "OfficeResult"):
        assert schemas.pop(name)["title"] == name
    binding = schemas["Revision"]["properties"].pop("office")
    assert binding == {"anyOf": [{"$ref": "#/components/schemas/OfficeBinding"}, {"type": "null"}]}
    project = schemas["DocumentVersion"]["properties"].pop("edit_project")
    assert project == {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Edit Project"}
    display = schemas["Identity"]["properties"].pop("display_name")
    assert display == {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Display Name"}
    assert baseline == old["schema"]
    assert len(new["operations"]) == 59
    operation = "POST " + addition
    assert [name for name in new["operations"] if name != operation] == old["operations"]
    assert new["denied"] == old["denied"] | {operation: [401, {"detail": "ログインが必要です。"}]}
    assert {status for status, _ in new["denied"].values()} == {401}
    assert new["roles"] == old["roles"]
    assert new["roles"]["before"] == [200, 200]
    for name in ("lead", "author", "stranger"):
        me = new["roles"][name]["me"]
        assert me.get("approval_graph_enabled") is (True if graph else None)
        assert me.get("native_spreadsheets") is (True if native else None)
    for name in ("lead", "author"):
        row = new["roles"][name]
        assert row["me"]["subject"] == name
        assert row["document"] == row["attachment"] == row["directory"] == 200
        assert row["published"] and row["number"] == 2 and row["title"] == "手順1"
        assert row["sections"] == [{"heading": "見出し", "text": "本文1"}]
        assert row["bytes"] == b"abc".hex()
    stranger = new["roles"]["stranger"]
    assert stranger["document"] == stranger["attachment"] == 404
    assert stranger["sections"] is None and not stranger["published"]
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw: subprocess.CompletedProcess([], 1, "", "import error"))
    with expected_error(ValueError, match="import error"):
        replay(previous, tmp_path / "broken-db", graph, native)


def test_layout_routes(expected_error, monkeypatch):
    """全HTTP登録を実入口・依存・履歴と突合し、未追跡の登録や受付内のファイル同期操作を見逃さない。"""
    routes = {
        method + " " + route.path_format: route.endpoint.__module__ + "." + route.endpoint.__name__
        for route in api.app.routes
        for method in route.methods
    }
    found = {}
    for file in sorted(Path("packages/backend/src/apis").glob("*.py")):
        code = file.read_text()
        symbols, _, operations, _, _ = history_impact.scan(file.as_posix(), code)
        assert operations and not set(found).intersection(operations)
        assert set(operations.values()) <= symbols.keys()
        found.update(operations)
    assert found == routes
    assert len({fn.rsplit(".", 1)[0] for fn in found.values()}) == 10
    name = "packages/backend/src/apis/sample.py"
    source = 'def read():\n    return "ok"\n\ndef register(app):\n    app.add_api_route("/api/x",read,methods=["GET"])\n'
    key = "packages.backend.src.apis.sample.read"
    assert history_impact.scan(name, source)[2] == {"GET /api/x": key}
    for bad in (
        "pass",
        "app.add_api_route('/api/x')",
        "app.add_api_route('/api/x',read)",
        "app.add_api_route('/api/x',read,methods=['BAD'])",
    ):
        assert history_impact.scan(name, source.split("    app.add_api_route")[0] + "    " + bad)[2] == {}
    assert list(python_policy.inspect_source(name, source)) == []
    assert list(python_policy.inspect_source(name, source.replace('"ok"', 'open("file")'))) == [
        (2, "同期ファイル操作")
    ]
    monkeypatch.setattr(profiles, "jwt_claims", lambda request: {})
    monkeypatch.setattr(profiles.directory, "verified_contact", lambda *a: None)
    with expected_error(RuntimeError, match="再照合"):
        profiles.my_profile(None, SimpleNamespace(headers={}), True, SimpleNamespace(refresh=None))


def test_indexed_citations(monkeypatch):
    """検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。"""
    doc = {"id": "doc", "published": "r"}
    rev = {"id": "r", "document": "doc"}
    text = {"text": "公開された本文", "heading": "見出し"}
    hit = {"document": "doc", "revision": "r", "section": 1, **text, "_indexed_text": True}
    rows = {("doc", "doc"): doc, ("rev", "r"): rev}
    calls = []
    db = SimpleNamespace(get=lambda kind, key: rows.get((kind, key)), prefetch=lambda kind, ids: list(ids))
    w = SimpleNamespace(db=db, objects=object(), refresh=None, visible=lambda record: record is doc)

    def available(objects, revision):
        calls.append((objects, revision))
        return {"sections": [text]}, None

    monkeypatch.setattr(native_evidence, "available", available)
    mixed = [
        hit,
        hit | {"text": "誤った本文"},
        hit | {"heading": "別の節"},
        hit | {"section": 2},
        hit | {"section": 0},
    ]
    assert list(citations.verified_index_hits(w, mixed)) == [hit]
    assert calls == [(w.objects, rev)]
    assert citations.current_hits(w, mixed) == [hit]
    assert citations.current_hits(w, [hit | {"revision": "old"}]) == []
    assert citations.current_hits(w, [hit | {"_native_stamp": ("x", "old")}]) == []
    monkeypatch.setattr(native_evidence, "available", lambda *_: (None, None))
    assert citations.current_hits(w, [hit]) == []
    monkeypatch.setattr(native_evidence, "available", available)
    w.refresh = lambda: rev.update(status="掲載停止")
    assert citations.current_hits(w, [hit]) == []
    w.refresh = None
    assert citations.current_hits(w, [hit]) == []
    rev.pop("status")
    w.visible = lambda record: False
    assert citations.current_hits(w, [hit]) == []
    assert len(calls) == 4


def web_sources(web):
    import ast

    names = {path[:-3].replace("/", ".") for path in web}
    entries = {m.rsplit(".", 1)[-1]: m for m in names}
    external = sys.stdlib_module_names | {"puepy", "pyodide", "js", "editor_contract"}
    for key, source in web.items():
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.ImportFrom):
                dependencies = [node.module or ""]
            elif isinstance(node, ast.Import):
                dependencies = [alias.name for alias in node.names]
            else:
                continue
            for module in dependencies:
                if module.startswith("packages.model.src") or module == "packages.frontend.src.web_app.editor":
                    continue
                if module and module not in names and module.split(".")[0] not in external:
                    message = "旧配置" if module in entries else "配布漏れ"
                    raise ValueError(f"{message} {key} {module}")


def test_layout_browser(tmp_path, expected_error):
    """実配布先と同じ階層で全画面の読込みを照合し、旧配置・不足・逆依存・循環・非公開名への越境を拒否する。"""
    from packages.tools.build_frontend import SOURCE, copy_python_sources, python_sources
    from packages.tools.ci.reachability import analyze
    from tests.architecture.test_dependencies import violations

    files = python_sources()
    mapping = copy_python_sources(tmp_path)
    distributed = {p.relative_to(tmp_path).as_posix(): p.read_bytes() for p in tmp_path.rglob("*.py")}
    assert {k: source.read_bytes() for k, source in files.items()} == distributed
    assert mapping == {"/" + name: "./" + name for name in files if name != "app.py"}
    sources = {p.relative_to(SOURCE).as_posix(): p.read_text() for p in SOURCE.rglob("*.py")}
    assert set(sources) <= distributed.keys()
    assert {n.split("/")[0] for n in sources if "/" in n} == {
        "actions",
        "apis",
        "pages",
        "components",
        "routing",
        "runtime",
    }
    assert all(
        "/" in name or name in {"app.py", "editor.py", "rich_editor.py"} or name.startswith("native_")
        for name in sources
    )
    assert "from apis.session import" in sources["app.py"]
    web = {k: v.decode() for k, v in distributed.items()}
    web_sources(web)
    for name in (
        "pages/reader",
        "apis/session",
        "routing/navigation",
        "runtime/reader_state",
        "components/ui",
        "actions/reader_ai",
    ):
        reference = name.replace("/", ".")
        stale = web["app.py"].replace(
            "from " + reference + " import", "from " + reference.split(".")[-1] + " import"
        )
        assert stale != web["app.py"]
        with expected_error(ValueError, match="旧配置"):
            web_sources(web | {"app.py": stale})
        with expected_error(ValueError, match="配布漏れ"):
            web_sources({k: v for k, v in web.items() if k != name + ".py"})
    for file, code in (
        ("frontend/src/web_app/pages/view.py", "from packages.database.src.store import transaction"),
        ("agent/src/search.py", "from packages.database.src.store import transaction"),
        ("backend/src/core/rows.py", "from packages.database.src.store import _set"),
        ("backend/src/core/rows.py", "import packages.database.src._driver"),
    ):
        assert list(violations(Path("packages") / file, code, set()))
    graph = {
        str(SOURCE / "app.py"): "from pages.view import show\nshow()",
        str(SOURCE / "pages/view.py"): "def show(): return '文書'",
    }
    assert not any(analyze(graph, {"app"}))
    graph[str(SOURCE / "pages/view.py")] += "\nimport app"
    assert ("pages.view", "app") in analyze(graph, {"app"})[1]

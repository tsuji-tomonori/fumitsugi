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
    assert new["schema"] == old["schema"] == api.app.openapi()
    assert len(new["operations"]) == 58
    assert new["operations"] == old["operations"]
    assert new["denied"] == old["denied"]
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

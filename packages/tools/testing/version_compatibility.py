"""異なるGit版のHTTPアプリを同じ隔離DBに順番に接続して切り戻しを実測する。"""

import argparse
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

DRIVER = Path(__file__).resolve()
STAGES = (
    ("new", "create"),
    ("old", "approve"),
    ("new", "read"),
    ("new", "revise"),
    ("old", "read"),
    ("old", "approve"),
    ("old", "read"),
    ("old", "revise"),
    ("new", "approve"),
    ("new", "read"),
)


def stage_id(index, version, action):
    return f"version-{index:02}-{version}-{action}"


def actor_step(folder, action):
    sys.path.insert(0, str(Path.cwd()))
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal

    state_path = folder / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    actor = "lead" if action == "approve" else "author"
    app.dependency_overrides[principal] = lambda: (actor, False, False)
    with TestClient(app) as client:
        if action == "create":
            group = client.post(
                "/api/groups", json={"kind": "プロジェクト", "name": "相互運用", "leaders": ["author", "lead"]}
            )
            group.raise_for_status()
            doc = client.post("/api/documents", json={"project": group.json()["id"], "steps": ["project_leader"]})
            doc.raise_for_status()
            state.update(
                path="/api/documents/" + doc.json()["id"],
                sequence=doc.json()["sequence"],
                revisions=[],
                numbers=[],
            )
        path = state["path"]
        if action in ("create", "revise"):
            n = len(state["revisions"]) + 1
            result = client.post(
                path + "/revisions",
                json={
                    "expected": state["sequence"],
                    "title": f"手順{n}",
                    "sections": [{"heading": "見出し", "text": f"本文{n}"}],
                    "attachments": [{"name": "手順.txt", "data": "YWJj"}],
                },
            )
            result.raise_for_status()
            state.update(draft=result.json()["draft"], sequence=result.json()["sequence"])
            draft = client.get(path + "?workspace=true").json()
            state["draft_number"] = draft["number"]
            assert not state["numbers"] or state["draft_number"] > state["numbers"][-1]
        if action == "approve":
            result = client.post(
                path + "/votes", json={"expected": state["sequence"], "revision": state["draft"], "accept": True}
            )
            result.raise_for_status()
            assert result.json()["published"] == state["draft"]
            state["revisions"].append(state["draft"])
            state["numbers"].append(state["draft_number"])
            state["sequence"] = result.json()["sequence"]
        if action == "read":
            result = client.get(path)
            result.raise_for_status()
            n = len(state["revisions"])
            assert (
                result.json()["number"] == state["numbers"][-1] and result.json()["id"] == state["revisions"][-1]
            )
            assert result.json()["sections"][0]["text"] == f"本文{n}"
            assert client.get(path + "/attachments/手順.txt").content == b"abc"
            from packages.database.src import store

            reader_type = getattr(store, "Objects", None)
            if reader_type is None:
                from packages.database.src.objects import Objects

                reader_type = Objects

            with store.transaction() as db:
                for number, revision in enumerate(state["revisions"], 1):
                    assert db.get("rev", revision)["number"] == state["numbers"][number - 1]
                    assert reader_type().read(revision)["sections"][0]["text"] == f"本文{number}"
    state_path.write_text(json.dumps(state))


def replay(old, new, folder, coverage_dir=None):
    isolated = {key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT") if key in os.environ}
    isolated.update(
        WIKI_DB=str(folder / "db.sqlite"), WIKI_OBJECTS=str(folder / "objects"), AWS_EC2_METADATA_DISABLED="true"
    )
    for index, (version, action) in enumerate(STAGES, 1):
        checkout = new if version == "new" else old
        command = [sys.executable]
        # 旧版の業務コードには計測を混ぜず、同じ版の検査器だけを子プロセスごとに測る。
        if coverage_dir is not None:
            context = stage_id(index, version, action)
            command.extend(
                [
                    "-m",
                    "coverage",
                    "run",
                    "--branch",
                    f"--rcfile={coverage_dir / 'coverage.ini'}",
                    f"--include={DRIVER}",
                    f"--data-file={coverage_dir / context}",
                    f"--context={context}",
                ]
            )
        command.extend([str(DRIVER), "--step", action, "--folder", str(folder)])
        subprocess.run(
            command, cwd=checkout, env={**isolated, "PYTHONPATH": str(checkout)}, check=True, timeout=30
        )
    return json.loads((folder / "state.json").read_text())


def compare(base, coverage_dir=None):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        archive = folder / "old.tar"
        old = folder / "old"
        old.mkdir()
        subprocess.run(["git", "archive", "--format=tar", "-o", str(archive), base, "packages"], check=True)
        with tarfile.open(archive) as files:
            files.extractall(old, filter="data")
        state = replay(old, Path.cwd(), folder, coverage_dir)
    return {
        "previous": base,
        "current": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "revisions": len(state["revisions"]),
        "sequence": state["sequence"],
        "attachment": "verified",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", choices=["create", "read", "revise", "approve"])
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--base")
    parser.add_argument("--coverage-dir", type=Path)
    args = parser.parse_args()
    if args.step:
        actor_step(args.folder, args.step)
    else:
        result = compare(args.base, args.coverage_dir)
        Path("build").mkdir(exist_ok=True)
        Path("build/rollback-compatibility.json").write_text(json.dumps(result, sort_keys=True))
        print(json.dumps(result, ensure_ascii=False))

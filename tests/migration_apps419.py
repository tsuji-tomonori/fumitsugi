"""共同読取床と検証版に同じ文書・添付・旧画面の要求を渡す。"""

import json
import os
import subprocess
import sys
from pathlib import Path


def run_app(folder, action):
    sys.path.insert(0, str(Path.cwd()))
    from fastapi.testclient import TestClient

    from packages.backend.src import api
    from packages.database.src import store
    from packages.infra import approval_graph_floor as reader
    from packages.tools.testing.version_compatibility import actor_step

    for module in (api, store, reader):
        Path(module.__file__).resolve().relative_to(Path.cwd())
    if action == "new":
        actor_step(folder, "create")
        actor_step(folder, "approve")
        return
    if action == "append":
        actor_step(folder, "revise")
        actor_step(folder, "approve")
        return
    actor_step(folder, "read")
    state = json.loads((folder / "state.json").read_text())
    path = state["path"]
    api.app.dependency_overrides[api.principal] = lambda: ("lead", False, False)
    with TestClient(api.app) as client:
        replay = client.post(
            path + "/votes", json={"expected": state["sequence"] - 1, "revision": state["draft"], "accept": True}
        )
        api.app.dependency_overrides[api.principal] = lambda: ("stranger", False, False)
        denied = client.get(path)
        private = client.get(path + "/attachments/手順.txt")
    return dict(
        replay=replay.status_code,
        denied=denied.status_code,
        attachment=private.status_code,
        graph=reader.GRAPH_FORMAT,
        native=reader.NATIVE_READER_FORMAT,
        contract=reader.reader_contract(Path.cwd()),
    )


def execute(checkout, folder, action):
    env = {key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT") if key in os.environ}
    env.update(
        WIKI_DB=str(folder / "db.sqlite"),
        WIKI_OBJECTS=str(folder / "objects"),
        AWS_EC2_METADATA_DISABLED="true",
        FUMITSUGI_APPROVAL_GRAPH_ENABLED="0",
        FUMITSUGI_NATIVE_SPREADSHEET_ENABLED="0",
    )
    result = subprocess.run(
        [sys.executable, "-I", str(Path(__file__).resolve()), str(folder), action],
        cwd=checkout,
        env=env,
        text=True,
        capture_output=True,
        timeout=60,
    )
    if result.returncode:
        raise ValueError("隔離HTTPアプリの再生に失敗しました。" + result.stderr[-1200:])
    return json.loads(result.stdout.splitlines()[-1])


if __name__ == "__main__":
    print(json.dumps(run_app(Path(sys.argv[1]), sys.argv[2])))

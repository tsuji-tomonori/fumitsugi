"""配置変更の前後で同一の操作を空のDBに対して行う。"""

import json
import re
import sys
from pathlib import Path


def actor(role):
    return lambda: (role, False, False)


def replay(folder):
    sys.path.insert(0, str(Path.cwd()))
    from fastapi.testclient import TestClient

    from packages.backend.src import api
    from packages.database.src import store
    from packages.tools.testing.version_compatibility import actor_step

    for module in (api, store):
        Path(module.__file__).resolve().relative_to(Path.cwd())
    api.app.dependency_overrides.clear()
    denied = {}
    with TestClient(api.app) as client:
        for route in api.app.routes:
            for method in sorted(route.methods):
                path = re.sub(r"\{[^}]+\}", "a" * 32, route.path_format)
                response = client.request(method, path)
                denied[method + " " + route.path_format] = [response.status_code, response.json()]
    for step in ("create", "approve", "read"):
        actor_step(folder, step)
    state = json.loads((folder / "state.json").read_text())
    path = state["path"]
    with store.transaction() as db:
        doc = db.get("doc", path.rsplit("/", 1)[1])
    api.app.dependency_overrides[api.principal] = lambda: ("stranger", False, False)
    with TestClient(api.app) as client:
        shared = [client.get(path).status_code, client.get(path + "/attachments/手順.txt").status_code]
        api.app.dependency_overrides[api.principal] = lambda: ("author", False, False)
        updated = client.put(
            path + "/settings",
            json={
                "project": doc["project"],
                "steps": doc["steps"],
                "viewers": [doc["project"]],
                "expected": doc["sequence"],
            },
        )
        updated.raise_for_status()
    roles = {"before": shared}
    for role in ("author", "lead", "stranger"):
        api.app.dependency_overrides[api.principal] = actor(role)
        with TestClient(api.app) as client:
            document = client.get(path)
            attachment = client.get(path + "/attachments/手順.txt")
            result = client.get("/api/me")
            content = document.json()
            roles[role] = dict(
                me=result.json(),
                directory=result.status_code,
                document=document.status_code,
                attachment=attachment.status_code,
                bytes=attachment.content.hex(),
                title=content.get("title"),
                sections=content.get("sections"),
                reason=content.get("detail"),
                number=content.get("number"),
                published=content.get("id") == state["revisions"][-1],
            )
    return dict(operations=list(denied), denied=denied, schema=api.app.openapi(), roles=roles)


if __name__ == "__main__":
    print(json.dumps(replay(Path(sys.argv[1])), sort_keys=True, ensure_ascii=False))

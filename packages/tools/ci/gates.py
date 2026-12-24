"""検査の選定、受入IDと公開操作の照合、マージ判定。"""

import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from packages.tools.ci import formal_scope
from packages.tools.ci.objectives import CATALOG, catalog, trace
from packages.tools.ci.requirements import acceptance
from packages.tools.ci.suite_layout import PACKAGES, SUITES
from packages.tools.design_docs import package_dependencies

GATES = {
    "G1": ("references",),
    "G2": ("architecture",),
    "G3": ("quint", "lean", "replay"),
    "G4": ("quality", "acceptance", "distribution", "scale"),
    "G5": ("reports",),
}

LAYOUT = {
    "agent": ("src",),
    "backend": ("src",),
    "database": ("src",),
    "frontend": ("src", "public"),
    "infra": ("app.py", "approval_graph_floor.py"),
    "model": ("src", "encoder"),
    "tools": ("ci", "testing", "vendor"),
}


def placement(paths):
    for path in paths:
        parts = Path(path).parts
        if len(parts) < 3 or parts[0] != "packages":
            continue
        name, entry = parts[1:3]
        if name == "tools" and len(parts) == 3 and entry.endswith(".py"):
            continue
        if entry not in LAYOUT.get(name, ()):
            raise ValueError(f"パッケージ配置: {path}")


def selection(paths):
    kinds = set()
    changed_packages = set()
    for path in paths:
        parts = Path(path).parts
        if len(parts) > 1 and parts[0] == "packages" and parts[1] in PACKAGES:
            changed_packages.add(parts[1])
        elif path in SUITES:
            changed_packages.update(SUITES[path][1])
        else:
            changed_packages.update(PACKAGES)
        if path.startswith(("packages/infra/", "deploy/", ".github/workflows/")):
            kinds.add("配備・CI")
        elif Path(path).name in {"uv.lock", "pyproject.toml"}:
            kinds.add("依存")
        elif path.endswith(".md"):
            kinds.add("文書")
        elif path.startswith(("packages/", "tests/")):
            kinds.add("実装・要件")
        else:
            kinds.add("影響不明")
    edges = package_dependencies()
    while downstream := {owner for owner, target in edges if target in changed_packages} - changed_packages:
        changed_packages.update(downstream)
    impacted = sorted(name for name, (_, owners) in SUITES.items() if changed_packages.intersection(owners))
    return {
        "changes": sorted(kinds),
        "impacted_suites": impacted,
        "full_suites": sorted(SUITES),
        "required": list(GATES),
        "reason": "影響先を明示し、全要件の受入証跡を同じ版で再取得する",
    }


def passed(required, results):
    if set(results) != set(required):
        raise ValueError(f"必須ジョブの構成が不一致: {sorted(set(required) ^ set(results))}")
    for name, job in results.items():
        if job["result"] != "success":
            raise ValueError(f"{name}: {job['result']}")


def public_operations(routes):
    return {f"{method} {route.path_format}" for route in routes for method in route.methods}


def validate_registry(records, operations, previous=None):
    registered = [op for r in records.values() for op in r["operations"]]
    if set(registered) != operations or len(registered) != len(operations):
        raise ValueError(f"公開操作の要件対応: {sorted(set(registered) ^ operations)}")
    for key, record in records.items():
        for cid, test in record["conditions"].items():
            if test is None:
                retirement = record.get("retired", {}).get(cid, {})
                if not retirement.get("reason") or not retirement.get("alternative"):
                    raise ValueError(f"条件廃止の理由・代替確認がありません: {cid}")
        if any(not re.fullmatch(re.escape(key) + r"-[0-9]{3}", cid) for cid in record["conditions"]):
            raise ValueError(f"条件ID: {key}")
    for key, record in (previous or {}).items():
        current = records.get(key, {}).get("conditions", {})
        for cid, name in record["conditions"].items():
            if cid not in current or current[cid] not in (name, None):
                raise ValueError(f"条件IDの削除・再利用: {cid}")


def reason_changed(old, new, body):
    if old != new and not re.search(r"^受入変更理由[：:][ \t]*\S[^\n]+$", body, re.M):
        raise ValueError("PR本文に「受入変更理由：」と変更内容の根拠を記載してください。")


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


def references():
    from packages.backend.src.api import app

    paths = sorted(Path("tests").rglob("test_*.py"))
    current = {}
    for path in paths:
        current.update(acceptance(path.read_text(), str(path)))
    out = Path("build/evidence")
    out.mkdir(parents=True, exist_ok=True)
    trace(out, current, verify=True)
    base = os.getenv("PR_BASE")
    previous = None
    old = {}
    if base:
        from packages.tools.ci.reachability import check

        check(base, git)
        originals = git("ls-tree", "-r", "--name-only", base, "--", "tests").splitlines()
        for path in originals:
            if Path(path).match("test_*.py"):
                old.update(acceptance(git("show", f"{base}:{path}"), path))
        if git("ls-tree", base, "--", str(CATALOG.relative_to(Path.cwd()))):
            from packages.tools.ci.registry import read_catalog

            previous = read_catalog(git("show", f"{base}:{CATALOG.relative_to(Path.cwd())}"))
        elif git("ls-tree", base, "--", "packages/tools/ci/conditions.json"):
            previous = json.loads(git("show", f"{base}:packages/tools/ci/conditions.json"))
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        reason_changed((old, previous), (current, catalog()), event["pull_request"]["body"] or "")
    validate_registry(catalog(), public_operations(app.routes), previous)
    paths = git("diff", "--name-only", f"{base}...HEAD").splitlines() if base else ["*"]
    formal_scope.verify(catalog(), current, old, set(paths), lambda path: git("show", f"{base}:{path}"))
    print(json.dumps(selection(paths), ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("gate")
    gate = parser.parse_args().gate
    if gate == "references":
        references()
    else:
        passed(GATES[gate] if gate in GATES else GATES.keys(), json.loads(os.environ["RESULTS"]))

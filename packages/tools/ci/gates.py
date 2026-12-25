"""検査の選定、受入IDと公開操作の照合、マージ判定。"""

import argparse
import ast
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
    "G4": (
        "quality",
        "acceptance",
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
        "scale",
    ),
    "G5": (
        "reports",
        "native-pyodide-unit",
        "native-coverage-a",
        "native-coverage-b",
        "native-coverage-c",
        "native-coverage",
    ),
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


def dependency_reason_changed(body, changed_tests):
    """機能変更で検査の静的依存が変わった場合も、変更理由をPRに求める。"""
    if changed_tests and any(
        re.fullmatch(r"要件への影響[：:][ \t]*機能(?:追加|変更)[ \t]*", line) for line in body.splitlines()
    ):
        reason_changed((), tuple(sorted(changed_tests)), body)


def validate_impact_declaration(body, records, tests, previous=None, previous_tests=None, changed_tests=()):
    """PR本文の機能変更・影響なし宣言と、登録された要件・検査先を照合する。"""
    declarations = []
    for line in body.splitlines():
        if match := re.fullmatch(r"要件への影響[：:][ \t]*(.*)", line):
            if match.group(1).strip() not in {"機能追加", "機能変更"}:
                raise ValueError("要件への影響は機能追加または機能変更を指定してください。")
            declarations.append((match.group(1).strip(), ""))
        elif match := re.fullmatch(r"要件への影響なし[：:][ \t]*(.*)", line):
            why = match.group(1).strip()
            if not why or why in {"なし", "不明", "影響なし", "-", "N/A"}:
                raise ValueError("要件への影響なしの具体的な根拠が必要です。")
            declarations.append(("影響なし", why))
    if len(declarations) != 1:
        raise ValueError("PR本文の要件への影響宣言は一つだけ必要です。")
    classification, why = declarations[0]
    operations = {op for record in records.values() for op in record.get("operations", [])}
    old_operations = {op for record in (previous or {}).values() for op in record.get("operations", [])}
    if classification == "影響なし":
        if previous is not None and operations != old_operations:
            raise ValueError("公開操作の追加・廃止・変更を影響なしと記載できません。")
        if previous is not None:

            def business(registry):
                return {
                    key: {name: value for name, value in record.items() if name not in {"conditions", "retired"}}
                    for key, record in registry.items()
                }

            if business(records) != business(previous):
                raise ValueError("要件の目的・前提などの変更を影響なしと記載できません。")
        if re.search(r"^要件対応[：:]", body, re.M):
            raise ValueError("影響なしの宣言と要件対応を混在できません。")
        return {"classification": classification, "reason": why, "links": {}}
    current_points = {node.rpartition("::")[-1]: node for node in tests}
    registered = {
        cid: current_points.get(name)
        for record in records.values()
        for cid, name in record["conditions"].items()
        if name is not None
    }
    links = {}
    for line in body.splitlines():
        if match := re.fullmatch(
            r"要件対応[：:][ \t]*([A-Z]+-[0-9]{3})[ \t]+(tests/[^\s]+::test_\w+)[ \t]*", line
        ):
            cid, node = match.groups()
            if cid in links or registered.get(cid) != node:
                raise ValueError(f"PR本文の要件対応と登録された検査先が不一致: {cid}")
            links[cid] = node
        elif line.startswith(("要件対応：", "要件対応:")):
            raise ValueError("要件対応は固定条件IDと対応するテストノードを指定してください。")
    if not links:
        raise ValueError("機能追加・変更には要件対応と検査先が必要です。")
    old_ids = {cid for record in (previous or {}).values() for cid in record["conditions"]}
    if previous is not None:
        required = set(registered) - old_ids
        if classification == "機能追加" and not required:
            raise ValueError("機能追加には新しい受入IDが必要です。")
        if previous_tests is not None:
            previous_points = {node.rpartition("::")[-1]: node for node in previous_tests}
            for record in previous.values():
                for cid, name in record["conditions"].items():
                    if cid not in registered or name is None:
                        continue
                    old_node, new_node = previous_points.get(name), registered[cid]
                    if old_node != new_node or previous_tests.get(old_node) != tests.get(new_node):
                        required.add(cid)
        required.update(cid for cid, node in registered.items() if node in changed_tests)
        if missing := required - links.keys():
            raise ValueError(f"新規・変更受入IDの要件対応が不足: {sorted(missing)}")
    return {"classification": classification, "reason": why, "links": links}


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


def acceptance_bodies(source, path):
    return {
        f"{path}::{node.name}": ast.dump(node, include_attributes=False)
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }


def references():
    from packages.backend.src.api import app

    paths = sorted(Path("tests").rglob("test_*.py"))
    current, current_bodies = {}, {}
    for path in paths:
        source = path.read_text()
        current.update(acceptance(source, str(path)))
        current_bodies.update(acceptance_bodies(source, str(path)))
    out = Path("build/evidence")
    out.mkdir(parents=True, exist_ok=True)
    trace(out, current, verify=True)
    base = os.getenv("PR_BASE")
    previous = None
    old, old_bodies = {}, {}
    from packages.tools.ci.reachability import check

    producer = attempt = None
    if os.getenv("VERIFIED_COMMIT"):
        from packages.tools.ci.provenance import identity

        producer = identity()
        attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    check(base, git, out / "reachability.json", producer=producer, attempt=attempt)
    if base:
        from packages.tools.ci.history import dependency_changed_tests

        originals = git("ls-tree", "-r", "--name-only", base, "--", "tests").splitlines()
        old_sources = {}
        for path in originals:
            if path.endswith(".py"):
                source = git("show", f"{base}:{path}")
                old_sources[path] = source
                if Path(path).match("test_*.py"):
                    old.update(acceptance(source, path))
                    old_bodies.update(acceptance_bodies(source, path))
        if git("ls-tree", base, "--", str(CATALOG.relative_to(Path.cwd()))):
            from packages.tools.ci.registry import read_catalog

            previous = read_catalog(git("show", f"{base}:{CATALOG.relative_to(Path.cwd())}"))
        elif git("ls-tree", base, "--", "packages/tools/ci/conditions.json"):
            previous = json.loads(git("show", f"{base}:packages/tools/ci/conditions.json"))
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        body = event["pull_request"]["body"] or ""
        reason_changed((old, previous), (current, catalog()), body)
        modified = {node for node, syntax in current_bodies.items() if old_bodies.get(node) != syntax}
        current_sources = {str(path): path.read_text() for path in Path("tests").rglob("*.py")}
        dependency_changes = dependency_changed_tests(old_sources, current_sources)
        dependency_reason_changed(body, dependency_changes)
        modified |= dependency_changes
        validate_impact_declaration(body, catalog(), current, previous, old, modified)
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

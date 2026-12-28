"""検査の選定、受入IDと公開操作の照合、マージ判定。"""

import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from packages.tools.ci import formal_scope
from packages.tools.ci.objectives import CATALOG, catalog, trace
from packages.tools.ci.requirements import acceptance
from packages.tools.ci.suite_layout import PACKAGES, SUITES, in_tests, input_files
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
        if in_tests(path) and Path(path).match("test_*.py"):
            continue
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
            r"要件対応[：:][ \t]*([A-Z]+-[0-9]{3})[ \t]+((?:tests|packages/[a-z_]+/tests)/[^\s]+::test_\w+)[ \t]*",
            line,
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


def validate_direct_impact(body, declaration, review):
    """既存の宣言検査に加え、明示呼出候補を漏れなく扱う。"""
    required = review["required"]
    if declaration["classification"] != "影響なし":
        if missing := {cid for cid, node in required.items() if declaration["links"].get(cid) != node}:
            raise ValueError(f"製品の明示呼出に対応する受入IDが不足: {sorted(missing)}")
        if re.search(r"^影響候補維持理由[：:]", body, re.M):
            raise ValueError("機能変更と影響候補維持理由を混在できません。")
        return
    reasons = {}
    for line in body.splitlines():
        if not line.startswith(("影響候補維持理由：", "影響候補維持理由:")):
            continue
        match = re.fullmatch(
            r"影響候補維持理由[：:][ \t]*([A-Z]+-[0-9]{3})[ \t]+((?:tests|packages/[a-z_]+/tests)/[^\s]+::test_\w+)[ \t]+(\S.*)",
            line,
        )
        if not match:
            raise ValueError("影響候補維持理由に固定ID・登録検査先・具体的根拠が必要です。")
        cid, node, why = match.groups()
        if cid in reasons or required.get(cid) != node or why.strip() in {"なし", "不明", "影響なし", "-", "N/A"}:
            raise ValueError(f"影響候補維持理由と製品の明示呼出候補が不一致: {cid}")
        reasons[cid] = why
    if missing := required.keys() - reasons.keys():
        raise ValueError(f"製品の明示呼出候補の維持理由が不足: {sorted(missing)}")


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


def acceptance_bodies(source, path):
    return {
        f"{path}::{node.name}": ast.dump(node, include_attributes=False)
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }


def impact_base(base, producer):
    source = git("rev-parse", "HEAD").strip()
    if producer is not None and (
        producer.get("sha") != source or subprocess.run(["git", "diff", "--quiet", "HEAD"], check=False).returncode
    ):
        raise ValueError("PR影響証跡の検査対象に未確定変更があります。")
    if producer is not None and (producer["event"] == "pull_request") != bool(base):
        raise ValueError("PR影響証跡の基準と実行種別が不一致です。")
    if producer is not None and producer["event"] not in {"pull_request", "push", "schedule"}:
        raise ValueError("PR影響証跡の実行種別が不正です。")
    # push/scheduleではPR本文を推測せず、統合コミット自身の第一親との差だけを記録する。
    comparison = git("rev-parse", "--verify", base or "HEAD^1").strip()
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("PR影響証跡には完全なGit履歴が必要です。")
    return source, comparison


def impact_body(source, comparison):
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    pull = event["pull_request"]
    if pull["head"]["sha"] != source or pull["base"]["sha"] != comparison:
        raise ValueError("PR影響証跡の本文と比較版が不一致です。")
    body = "" if pull["body"] is None else pull["body"]
    if not isinstance(body, str):
        raise ValueError("PR影響証跡の本文が不正です。")
    return body


def references(out=Path("build/evidence")):
    from packages.backend.src.api import app

    paths = input_files("test_*.py")
    current, current_bodies = {}, {}
    for path in paths:
        source = path.read_text()
        current.update(acceptance(source, str(path)))
        current_bodies.update(acceptance_bodies(source, str(path)))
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
    from packages.tools.ci.history_impact import pr_impact

    source_sha, comparison = impact_base(base, producer)
    review = pr_impact(comparison, source_sha)
    record = review | {"producer": producer, "attempt": attempt, "declaration": {"status": "未検証"}}
    (out / "pr-impact.json").write_text(impact_bytes(record), encoding="utf-8")
    if base:
        from packages.tools.ci.history import dependency_changed_tests

        originals = git(
            "ls-tree", "-r", "--name-only", base, "--", "tests", "packages", "conftest.py"
        ).splitlines()
        old_sources = {}
        for path in originals:
            if path.endswith(".py") and in_tests(path):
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
        body = impact_body(source_sha, comparison)
        reason_changed((old, previous), (current, catalog()), body)
        modified = {node for node, syntax in current_bodies.items() if old_bodies.get(node) != syntax}
        current_sources = {str(path): path.read_text() for path in input_files()}
        dependency_changes = dependency_changed_tests(old_sources, current_sources)
        dependency_reason_changed(body, dependency_changes)
        modified |= dependency_changes
        declaration = validate_impact_declaration(body, catalog(), current, previous, old, modified)
        dependency_reason_changed(body, review["required"])
        validate_direct_impact(body, declaration, review)
        record["declaration"] = {
            "status": "照合済み",
            "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
            "classification": declaration["classification"],
            "links": declaration["links"],
        }
    else:
        record["declaration"] = {
            "status": "PR本文適用外",
            "body_sha256": None,
            "classification": None,
            "links": {},
        }
    validate_registry(catalog(), public_operations(app.routes), previous)
    from packages.tools.ci import obligation_scope

    lock = str(obligation_scope.LOCK)
    if git("ls-tree", comparison, "--", lock):
        original = json.loads(git("show", f"{comparison}:{lock}"), object_pairs_hook=obligation_scope.unique)
        obligation_scope.compare(
            original,
            obligation_scope.load(obligation_scope.LOCK),
            record["declaration"]["links"] if base else None,
        )
    paths = git("diff", "--name-only", f"{base}...HEAD").splitlines() if base else ["*"]
    formal_scope.verify(catalog(), current, old, set(paths), lambda path: git("show", f"{base}:{path}"))
    # 全G1検査が成功して初めて最終receiptにする。途中診断は公開前再照合で採用されない。
    (out / "pr-impact.json").write_text(impact_bytes(record), encoding="utf-8")
    print(
        json.dumps(
            {
                "source": source_sha,
                "base": comparison,
                "producer": producer,
                "attempt": attempt,
                "changed_paths": len(review["paths"]),
                "static_changes": len(review["full"]["changes"]),
                "static_conditions": len(review["full"]["links"]),
                "untraced": len(review["full"]["untraced"]),
                "unparsed": len(review["full"]["unparsed"]),
                "required": len(review["required"]),
                "declaration": record["declaration"]["status"],
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    print(json.dumps(selection(paths), ensure_ascii=False))


def impact_bytes(record):
    return json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"


def verify_impact_saved(path, attempt):
    """到達性成果物を混ぜず、同じGitとイベントからG1・候補全量を独立再計算する。"""
    if (
        path.name != "pr-impact.json"
        or path.is_symlink()
        or path.parent.is_symlink()
        or not path.is_file()
        or {item.name for item in path.parent.iterdir()} != {path.name}
        or not os.getenv("VERIFIED_COMMIT")
        or type(attempt) is not int
        or attempt < 1
        or int(os.environ["GITHUB_RUN_ATTEMPT"]) != attempt
    ):
        raise ValueError("PR影響証跡の欠落・余剰・試行が不一致です。")
    stored = path.read_bytes()
    with tempfile.TemporaryDirectory() as directory:
        # 出力先は独立。既に照合したreachability.jsonを上書きしない。
        out = Path(directory)
        references(out)
        expected = (out / "pr-impact.json").read_bytes()
    if stored != expected:
        raise ValueError("PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("gate")
    parser.add_argument("report", nargs="?", type=Path)
    parser.add_argument("--check-attempt", type=int)
    arguments = parser.parse_args()
    gate = arguments.gate
    if gate == "references":
        references()
    elif gate == "impact-readback":
        if arguments.report is None or arguments.check_attempt is None:
            parser.error("impact-readback requires report and --check-attempt")
        verify_impact_saved(arguments.report, arguments.check_attempt)
    else:
        passed(GATES[gate] if gate in GATES else GATES.keys(), json.loads(os.environ["RESULTS"]))

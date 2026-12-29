"""変更・依存・直前の実測で検査順を決め、同じ版の全件を必ず測り直す。"""

import json
import os
import re
import subprocess
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from pathlib import Path

from packages.tools.ci.development import COMPARISON, POLICIES
from packages.tools.ci.gates import git, selection
from packages.tools.ci.obligation_scope import LOCK, digest, unique
from packages.tools.ci.provenance import identity
from packages.tools.ci.suite_layout import SUITES

ARCH = "tests/architecture/"
SUITE = sorted(name for name in SUITES if name.startswith(ARCH))
GUIDES = {"README.md", "AGENTS.md", ".github/pull_request_template.md"}
DOCS = {
    ARCH + "test_development.py",
    ARCH + "test_design_docs.py",
    ARCH + "test_verification.py",
    ARCH + "test_quality_gates.py",
}
REGISTRIES = {
    LOCK.as_posix(): {ARCH + "test_obligations.py", ARCH + "test_quality_gates.py"},
    **{path: DOCS | {ARCH + "test_python_policy.py"} for path in (*POLICIES, COMPARISON)},
}
RULE = "verification-architecture-2"
SCOPE = "過去の観測は分割順序だけに使用。異なるSHA・同一tree・再試行とも判定、計測値、配備資材は流用しない。"


def api(path):
    return subprocess.check_output(
        ["gh", "api", path, "-H", "Accept: application/vnd.github.raw+json"],
        timeout=40,
        stderr=subprocess.PIPE,
    )


def read(data):
    return json.loads(data, object_pairs_hook=unique)


def latest(rows, sha, repo, event, now):
    run = max(rows, key=lambda row: int(row["id"]))
    elapsed = now - datetime.fromisoformat(run["created_at"])
    if (
        run["head_sha"] != sha
        or run["event"] != event
        or run["repository"]["full_name"] != repo
        or run["path"] != ".github/workflows/check.yml"
        or run["status"] != "completed"
        or run["conclusion"] != "success"
        or not 0 <= elapsed.total_seconds() <= timedelta(days=30).total_seconds()
        or type(run["run_attempt"]) is not int
        or run["run_attempt"] < 1
        or type(run["id"]) is not int
        or run["id"] < 1
    ):
        raise ValueError("最新の同版検査が未確定・不一致・失効しています。")
    return run


def baseline(repo, base, now):
    prefix = f"repos/{repo}"
    ref = read(api(prefix + "/git/ref/heads/evidence"))["object"]["sha"]
    if not re.fullmatch("[0-9a-f]{40}", ref):
        raise ValueError("固定証跡の参照が不正です。")
    url = prefix + "/actions/workflows/check.yml/runs?event=push&branch=main&head_sha=" + base
    run = latest(read(api(url))["workflow_runs"], base, repo, "push", now)
    source = {"repository": repo, "sha": base, "event": "push", "run": str(run["id"]), "pr": ""}
    folder = f"{prefix}/contents/commits/{base}/"
    manifest = read(api(folder + "verification.json?ref=" + ref))
    data = {}
    for name in ("obligations.json", "test-plan.json", "producers.json"):
        blob = api(folder + name + "?ref=" + ref)
        if sha256(blob).hexdigest() != manifest["files"][name]:
            raise ValueError("直前の固定証跡と実測原本が一致しません。")
        data[name] = read(blob)
    measurements, nodes, producers = data.values()
    observed = measurements["observations"]
    if (
        manifest["source"] != source
        or producers["source"] != source
        or measurements["source"] != source
        or producers["attempt"] != run["run_attempt"]
        or measurements["attempt"] != run["run_attempt"]
        or int(producers["jobs"]["acceptance"]["attempt"]) != run["run_attempt"]
        or not observed
        or sorted(observed) != sorted(nodes)
    ):
        raise ValueError("比較版の生成元・試行・実測分母が一致しません。")
    return observed, dict(
        revision=ref, source=source, attempt=run["run_attempt"], sha256=manifest["files"]["obligations.json"]
    )


def split(paths, observed):
    paths = set(paths)
    docs = paths & GUIDES
    priority = set(DOCS) if docs else set()
    records = paths.intersection(REGISTRIES)
    for path in records:
        priority.update(REGISTRIES[path])
    unknown = paths - docs - records - set(SUITES)
    modules = {p for p in unknown if p.startswith("packages/") and p.endswith(".py")}
    if not paths or unknown - modules or not observed:
        return {"full": SUITE}, [], "比較不能・依存変更・影響不明"
    direct = set()
    hits = set()
    for node, row in observed.items():
        for name, line in row["calls"]:
            if name in modules and type(line) is int and line > 0:
                hits.add(name)
                direct.add(node.partition("::")[0])
    if hits != modules:
        return {"full": SUITE}, [], "変更した実装の観測不足"
    if code := sorted(paths - docs - records):
        priority.update(selection(code)["impacted_suites"])
    priority.update(direct)
    priority.update(paths)
    first = sorted(priority.intersection(SUITE))
    rest = sorted(set(SUITE) - priority)
    parts = {"impact": first, "other": rest} if first and rest else {"full": SUITE}
    return parts, sorted(direct), "比較版の観測と依存"


def prepare(source, base):
    full = {
        "parts": {"full": SUITE},
        "observed": list[str](),
        "paths": list[str](),
        "reason": "独立全件",
        "baseline": None,
    }
    if source["event"] == "schedule" or not base or not re.fullmatch("[0-9a-f]{40}", base) or base == "0" * 40:
        return full
    try:
        paths = sorted(
            git("diff", "--no-renames", "--name-only", "-z", base, source["sha"]).strip("\0").split("\0")
        )
        rows, proof = baseline(source["repository"], base, datetime.now(UTC))
        parts, direct, reason = split(paths, rows)
        return dict(parts=parts, observed=direct, paths=paths, reason=reason, baseline=proof)
    except KeyError, TypeError, ValueError, AttributeError, OSError, subprocess.SubprocessError:
        return full | {"reason": "比較元を確認できないため全件"}


def binding(source, attempt):
    return dict(
        source=source,
        attempt=attempt,
        tree=git("rev-parse", "HEAD^{tree}").strip(),
        policy=RULE,
        inputs=digest(
            {
                key: sha256(Path(key).read_bytes()).hexdigest()
                for key in (
                    "pyproject.toml",
                    "uv.lock",
                    ".github/workflows/check.yml",
                    ".github/workflows/review.yml",
                    "packages/tools/ci/difference.py",
                    "packages/tools/ci/architecture_matrix.py",
                    "packages/tools/ci/review_check.py",
                    "packages/tools/ci/gates.py",
                    "packages/tools/ci/suite_layout.py",
                    "conftest.py",
                )
            }
        ),
        scope=SCOPE,
    )


def require(plan, expected):
    if any(plan.get(k) != v for k, v in expected.items()) or not plan["reason"]:
        raise ValueError("検査計画の版、実行、入力、方針が異なります。")
    parts = plan["parts"]
    if (
        set(parts) not in ({"full"}, {"impact", "other"})
        or not all(parts.values())
        or sorted(name for group in parts.values() for name in group) != SUITE
    ):
        raise ValueError("検査計画に不足、重複、未登録があります。")
    if (expected["source"]["event"] == "schedule" or not plan["baseline"]) and parts != {"full": SUITE}:
        raise ValueError("独立全件の計画が必要です。")


def main():
    source = identity()
    expected = binding(source, int(os.environ["GITHUB_RUN_ATTEMPT"]))
    plan = expected | prepare(source, os.getenv("BASE"))
    require(plan, expected)
    file = Path("build/difference.json")
    file.parent.mkdir(exist_ok=True)
    file.write_text(json.dumps(plan, ensure_ascii=False, sort_keys=True) + "\n")
    matrix = {"part": sorted(plan["parts"])}
    # download-artifact は1件だけのときに成果物名のディレクトリを作らない。
    parts_path = "architecture-parts"
    if "full" in plan["parts"]:
        parts_path += f"/architecture-{plan['attempt']}-full"
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        print("parts_path=" + parts_path, file=output)
        print("matrix=" + json.dumps(matrix), file=output)
        print("plan=" + digest(plan), file=output)
    print(plan["reason"], matrix, SCOPE)


if __name__ == "__main__":
    main()

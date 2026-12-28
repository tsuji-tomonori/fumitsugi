"""実行に成功したジョブの成果物だけを試行ごとに特定する。"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path


def producer_output(key, job, attempt):
    """同じ実行の有効な試行で作った成果物IDとハッシュだけを認める。"""
    out = job["outputs"]
    if job["result"] != "success" or not 0 < int(out["attempt"]) <= attempt or int(out["artifact"]) <= 0:
        raise ValueError(f"生成元の失敗または別試行: {key}")
    if not re.fullmatch("(?:sha256:)?[a-f0-9]{64}", out["digest"]):
        raise ValueError(f"成果物のハッシュ不正: {key}")
    return out


def producers(jobs, attempt):
    if set(jobs) != {"acceptance", "distribution", "scale"}:
        raise ValueError("生成元が不足しています。")
    data = {key: producer_output(key, job, attempt) for key, job in jobs.items()}
    if len({v["artifact"] for v in data.values()}) != len(data):
        raise ValueError("生成元が重複しています。")
    return data


def report_sources(
    jobs,
    attempt,
    *,
    require_native=False,
    require_native_pure=False,
    require_native_parts=False,
    require_pr_impact=False,
    require_tutorial=False,
    require_static=False,
):
    """既存の配布証跡と独立計測を紐付け、以前の公開済み生成元台帳との互換性を保つ。"""
    if not {"architecture", "replay"} <= jobs.keys():
        raise ValueError("独立計測の生成元が不足しています。")
    if "references" not in jobs:
        raise ValueError("到達性の生成元が不足しています。")
    if require_native and "native-coverage" not in jobs:
        raise ValueError("表計算計測の生成元が不足しています。")
    if require_native_pure and "native-pyodide-unit" not in jobs:
        raise ValueError("Wasm純処理の生成元が不足しています。")
    parts = {"native-coverage-a", "native-coverage-b", "native-coverage-c"}
    split = bool(parts & jobs.keys()) or require_native_parts
    if split and (parts | {"native-coverage"}) - jobs.keys():
        raise ValueError("表計算分割計測の生成元が不足しています。")
    core = producers(
        {
            key: job
            for key, job in jobs.items()
            if key
            not in {
                "architecture",
                "replay",
                "references",
                "native-coverage",
                "native-pyodide-unit",
                "tutorial",
                "quality",
            }
            | parts
        },
        attempt,
    )
    coverage = producer_output("architecture", jobs["architecture"], attempt)
    cli = producer_output("replay", jobs["replay"], attempt)
    references = jobs["references"]
    output = references["outputs"]
    reachability = producer_output(
        "references",
        references | {"outputs": {key: output[key] for key in ("artifact", "digest", "attempt")}},
        attempt,
    )
    optional = (
        {"native_coverage": producer_output("native-coverage", jobs["native-coverage"], attempt)}
        if "native-coverage" in jobs
        else {}
    )
    if require_tutorial and "tutorial" not in jobs:
        raise ValueError("操作動画の生成元が不足しています。")
    if "tutorial" in jobs:
        tutorial = producer_output("tutorial", jobs["tutorial"], attempt)
        if int(tutorial["attempt"]) != attempt:
            raise ValueError("操作動画の過去試行を採用できません。")
        optional["tutorial"] = tutorial
    if require_static and "quality" not in jobs:
        raise ValueError("静的解析の生成元が不足しています。")
    if "quality" in jobs:
        analysis = producer_output("quality", jobs["quality"], attempt)
        if int(analysis["attempt"]) != attempt:
            raise ValueError("静的解析の過去試行を採用できません。")
        optional["static_analysis"] = analysis
    if require_pr_impact or {"impact_artifact", "impact_digest"} & output.keys():
        if not {"impact_artifact", "impact_digest"} <= output.keys():
            raise ValueError("PR影響証跡の生成元が不足しています。")
        impact = producer_output(
            "pr-impact",
            references
            | {
                "outputs": {
                    "artifact": output["impact_artifact"],
                    "digest": output["impact_digest"],
                    "attempt": output["attempt"],
                }
            },
            attempt,
        )
        if int(impact["attempt"]) != attempt:
            raise ValueError("PR影響証跡の過去試行を採用できません。")
        if impact["digest"].removeprefix("sha256:") == reachability["digest"].removeprefix("sha256:"):
            raise ValueError("PR影響証跡と到達性のハッシュが重複しています。")
        optional["pr_impact"] = impact
    if "native-pyodide-unit" in jobs:
        pure = producer_output("native-pyodide-unit", jobs["native-pyodide-unit"], attempt)
        if int(pure["attempt"]) != attempt:
            raise ValueError("Wasm純処理の過去試行を採用できません。")
        optional["native_pure_unit"] = pure
    part_outputs = {}
    if split:
        for name in sorted(parts):
            out = producer_output(name, jobs[name], attempt)
            if int(out["attempt"]) != attempt:
                raise ValueError("表計算分割計測の過去試行を採用できません。")
            part_outputs[name.removeprefix("native-coverage-")] = out
        if int(optional["native_coverage"]["attempt"]) != attempt:
            raise ValueError("表計算結合の過去試行を採用できません。")
        digests = {
            out["digest"].removeprefix("sha256:") for out in (*part_outputs.values(), optional["native_coverage"])
        }
        if len(digests) != len(part_outputs) + 1:
            raise ValueError("表計算分割・結合の成果物ハッシュが重複しています。")
    all_outputs = [*core.values(), coverage, cli, reachability, *optional.values(), *part_outputs.values()]
    if part_outputs:
        optional["native_coverage_parts"] = part_outputs
    if len({int(job["artifact"]) for job in all_outputs}) != len(all_outputs):
        raise ValueError("独立計測の生成元が重複しています。")
    return {
        "jobs": core,
        "provenance_coverage": coverage,
        "tools_cli_coverage": cli,
        "reachability": reachability,
        **optional,
    }


def select(jobs, artifacts, name, sha, run):
    owner = "reports" if name == "verification" else name
    matches = [j for j in jobs if j["name"] == owner]
    if len(matches) != 1 or matches[0]["conclusion"] != "success" or matches[0]["head_sha"] != sha:
        raise ValueError("生成ジョブを特定できません。")
    attempt = matches[0]["run_attempt"]
    files = [a for a in artifacts if a["name"] == f"{name}-{attempt}"]
    if not files and name == "verification" and not any(a["name"].startswith("verification-") for a in artifacts):
        files = [a for a in artifacts if a["name"] == "verification"]
    if len(files) != 1 or files[0]["expired"]:
        raise ValueError("成果物が欠落、重複または失効しています。")
    file = files[0]
    origin = file["workflow_run"]
    if (
        origin["head_sha"] != sha
        or str(origin["id"]) != str(run)
        or not re.fullmatch("sha256:[a-f0-9]{64}", file["digest"])
    ):
        raise ValueError("成果物の実行元が一致しません。")
    return file["id"]


def archived(data, name, artifact):
    jobs = {key: {"result": "success", "outputs": out} for key, out in data["jobs"].items()}
    expected = producers(jobs, data["attempt"])[name]
    if (
        str(artifact["id"]) != expected["artifact"]
        or artifact["digest"].removeprefix("sha256:") != expected["digest"].removeprefix("sha256:")
        or artifact["name"] != f"{name}-{expected['attempt']}"
    ):
        raise ValueError("集約した配布物と一致しません。")
    return artifact["id"]


def lookup(name):
    run = os.environ["SOURCE_RUN"]
    repo = os.environ["GITHUB_REPOSITORY"]
    if not run.isdecimal():
        raise ValueError("実行番号が不正です。")

    def pages(kind, query):
        url = f"repos/{repo}/actions/runs/{run}/{kind}?per_page=100{query}"
        data = json.loads(subprocess.check_output(["gh", "api", "--paginate", "--slurp", url]))
        return [item for page in data for item in page[kind]]

    jobs = pages("jobs", "&filter=latest")
    artifacts = pages("artifacts", "")
    sha = os.environ["TARGET_SHA"]
    result = select(jobs, artifacts, name, sha, run)
    if name == "distribution":
        path = f"repos/{repo}/contents/commits/{sha}/producers.json?ref=evidence"
        data = json.loads(
            subprocess.check_output(["gh", "api", "-H", "Accept: application/vnd.github.raw+json", path])
        )
        if data["source"] != dict(repository=repo, sha=sha, run=run, pr="", event="push"):
            raise ValueError("別の検証結果です。")
        [artifact] = [a for a in artifacts if a["id"] == result]
        return archived(data, name, artifact)
    return result


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print(f"artifact={lookup(sys.argv[1])}")
    else:
        from packages.tools.ci.provenance import identity

        attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
        data = report_sources(
            json.loads(os.environ["PRODUCERS"]),
            attempt,
            require_native=os.getenv("NATIVE_PRODUCER_REQUIRED") == "1",
            require_native_pure=os.getenv("NATIVE_PURE_PRODUCER_REQUIRED") == "1",
            require_native_parts=os.getenv("NATIVE_PART_PRODUCERS_REQUIRED") == "1",
            require_pr_impact=os.getenv("PR_IMPACT_PRODUCER_REQUIRED") == "1",
            require_tutorial=os.getenv("TUTORIAL_PRODUCER_REQUIRED") == "1",
            require_static=os.getenv("STATIC_PRODUCER_REQUIRED") == "1",
        )
        report = {"source": identity(), "attempt": attempt, **data}
        Path("build/evidence/producers.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
